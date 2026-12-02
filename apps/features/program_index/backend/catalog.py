"""Local SQLite catalog. Each refresh publishes one complete snapshot."""

from __future__ import annotations

import json
import re
import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path

from opendesk_worker.protocol import ProtocolError

from . import discovery


_RULES = {
    "开发工具": r"visual studio|vscode|pycharm|intellij|jetbrains|android studio|cmake|git bash|git gui|python|node\.js|windows terminal|powershell|开发工具",
    "网页浏览": r"google chrome|chrome\.exe|msedge|microsoft edge|firefox|brave browser|vivaldi|浏览器",
    "办公学习": r"microsoft (office|word|excel|powerpoint|onenote|outlook)|winword|excel\.exe|powerpnt|libreoffice|wps office|obsidian|notion|办公",
    "影音图像": r"photoshop|illustrator|premiere|lightroom|audacity|blender|inkscape|gimp|vlc|potplayer|davinci resolve|obs studio|spotify|网易云音乐|播放器|剪辑",
    "社交通讯": r"wechat|weixin|微信|腾讯qq|qq\.exe|dingtalk|钉钉|飞书|feishu|telegram|discord|slack|microsoft teams|zoom\.exe",
    "游戏娱乐": r"steamapps|steam\.exe|epic games|battle\.net|xbox|\\games\\|游戏",
    "系统工具": r"\\windows\\(system32|syswow64)\\|windows tools|windows security|control panel|任务管理器|控制面板|系统工具|windows 工具",
}
_PATTERNS = [(name, re.compile(pattern, re.IGNORECASE)) for name, pattern in _RULES.items()]
_DEFAULT_CATEGORY = "未分类"


def automatic_category(name: str, target: str) -> str:
    # Prefer the program's own name before matching its installation folder.
    for field in (name, target):
        for category, pattern in _PATTERNS:
            if pattern.search(field):
                return category
    return _DEFAULT_CATEGORY


class Catalog:
    def __init__(self, directory: Path):
        directory.mkdir(parents=True, exist_ok=True)
        self.path = directory / "catalog.sqlite3"
        with closing(self.connect()) as db, db:
            db.execute("BEGIN IMMEDIATE")
            version = db.execute("PRAGMA user_version").fetchone()[0]
            if version == 0 and not db.execute("SELECT 1 FROM sqlite_master LIMIT 1").fetchone():
                db.execute("CREATE TABLE snapshot (revision INTEGER, updated_at TEXT, item_count INTEGER NOT NULL, warnings TEXT NOT NULL)")
                db.execute("INSERT INTO snapshot VALUES (0, NULL, 0, '[]')")
                db.execute("CREATE TABLE roots (position INTEGER PRIMARY KEY, path TEXT NOT NULL)")
                db.execute("CREATE TABLE overrides (id TEXT PRIMARY KEY, category TEXT NOT NULL)")
                db.execute("""CREATE TABLE programs (
                    id TEXT PRIMARY KEY, name TEXT NOT NULL, target TEXT NOT NULL, sources TEXT NOT NULL,
                    auto_category TEXT NOT NULL, category TEXT NOT NULL, search_text TEXT NOT NULL
                )""")
                db.execute("CREATE INDEX program_categories ON programs(category)")
                db.execute("CREATE INDEX program_names ON programs(search_text, id)")
                db.execute("PRAGMA user_version = 1")
            elif version != 1:
                raise ProtocolError("INDEX_SCHEMA", "索引格式不兼容，请使用兼容的程序索引版本。")
            else:
                self._metadata(db)
            db.commit()
            db.execute("PRAGMA journal_mode = WAL")

    def connect(self):
        db = sqlite3.connect(self.path, timeout=0.8)
        db.row_factory = sqlite3.Row
        # Keep staging, sort data and SQLite statement journals off the system
        # temp directory. The persistent catalog and WAL stay in the module data root.
        db.execute("PRAGMA temp_store = MEMORY")
        return db

    @staticmethod
    def _metadata(db):
        rows = db.execute("SELECT revision, updated_at, item_count, warnings FROM snapshot").fetchall()
        if len(rows) != 1:
            raise ProtocolError("INDEX_STORAGE", "索引状态损坏，请检查或恢复本地数据。")
        return rows[0]

    def summary(self):
        with closing(self.connect()) as db:
            db.execute("BEGIN")
            row = self._metadata(db)
            roots = [r[0] for r in db.execute("SELECT path FROM roots ORDER BY position")]
            warnings = json.loads(row["warnings"])
            if not isinstance(warnings, list) or not all(isinstance(item, str) for item in warnings):
                raise ValueError("Invalid stored warnings")
            return row["revision"], {
                "count": row["item_count"], "updatedAt": row["updated_at"], "warnings": warnings, "roots": roots,
            }

    def set_roots(self, roots):
        with closing(self.connect()) as db, db:
            db.execute("BEGIN IMMEDIATE")
            db.execute("DELETE FROM roots")
            db.executemany("INSERT INTO roots VALUES (?, ?)", enumerate(roots))
            db.execute("UPDATE snapshot SET revision = revision + 1")

    def replace(self, revision, entries, warnings, cancel, publish):
        def check_cancel():
            if cancel.is_set():
                raise discovery.ScanCancelled()

        def incoming():
            for entry in entries:
                check_cancel()
                name, target = entry["name"], entry["target"]
                yield (entry["id"], name, target, json.dumps(entry["sources"]),
                       automatic_category(name, target), (name + "\n" + target).casefold())

        with closing(self.connect()) as db, db:
            # Prepare in a private staging table. Other readers and category editors
            # continue using the previous snapshot while paths are classified.
            db.execute("CREATE TEMP TABLE incoming (id, name, target, sources, auto_category, search_text)")
            db.executemany("INSERT INTO incoming VALUES (?, ?, ?, ?, ?, ?)", incoming())
            db.commit()
            check_cancel()
            db.execute("BEGIN IMMEDIATE")
            if self._metadata(db)["revision"] != revision:
                raise ProtocolError("INDEX_CHANGED", "其他窗口已更新扫描目录或索引，请重新扫描。")
            db.set_progress_handler(lambda: int(cancel.is_set()), 5000)
            try:
                db.execute("DELETE FROM programs")
                db.execute("""INSERT INTO programs
                    SELECT i.id, name, target, sources, auto_category, coalesce(o.category, auto_category), search_text
                    FROM incoming i LEFT JOIN overrides o ON o.id = i.id""")
                db.execute("UPDATE snapshot SET revision = revision + 1, updated_at = ?, item_count = ?, warnings = ?",
                           (datetime.now(timezone.utc).isoformat(), len(entries), json.dumps(warnings, ensure_ascii=False)))
            except sqlite3.OperationalError:
                check_cancel()
                raise
            finally:
                db.set_progress_handler(None, 0)
            publish(db)

    def query(self, search, category, source, offset, limit):
        filters = []
        arguments = []
        for term in search.casefold().split():
            filters.append("instr(search_text, ?) > 0")
            arguments.append(term)
        if category:
            filters.append("category = ?")
            arguments.append(category)
        if source:
            filters.append("instr(sources, ?) > 0")
            arguments.append(json.dumps(source))
        where = (" WHERE " + " AND ".join(filters)) if filters else ""
        with closing(self.connect()) as db:
            db.execute("BEGIN")
            counts = dict.fromkeys((*_RULES, _DEFAULT_CATEGORY), 0)
            counts.update(db.execute("SELECT category, count(*) FROM programs GROUP BY category"))
            total = db.execute("SELECT count(*) FROM programs" + where, arguments).fetchone()[0]
            rows = db.execute("""SELECT id, name, target, sources, category,
                EXISTS(SELECT 1 FROM overrides o WHERE o.id = programs.id) AS manual
                FROM programs""" + where + " ORDER BY search_text, id LIMIT ? OFFSET ?", [*arguments, limit, offset])
            items = [dict(row) | {"sources": json.loads(row["sources"]), "manual": bool(row["manual"])} for row in rows]
        return {"items": items, "total": total,
                "categories": [{"name": name, "count": count} for name, count in counts.items()]}

    def categorize(self, entry_id, category):
        with closing(self.connect()) as db, db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT auto_category FROM programs WHERE id = ?", (entry_id,)).fetchone()
            if row is None:
                raise ProtocolError("PROGRAM_MISSING", "此程序已不在索引中，请刷新列表。")
            if category is None:
                db.execute("DELETE FROM overrides WHERE id = ?", (entry_id,))
            else:
                if not db.execute("SELECT 1 FROM overrides WHERE category = ? LIMIT 1", (category,)).fetchone():
                    if db.execute("SELECT count(DISTINCT category) FROM overrides").fetchone()[0] >= 512:
                        raise ProtocolError("CATEGORY_LIMIT", "手动类别已达 512 个，请复用现有类别。")
                db.execute("INSERT INTO overrides VALUES (?, ?) ON CONFLICT(id) DO UPDATE SET category = excluded.category",
                           (entry_id, category))
            effective = category or row[0]
            db.execute("UPDATE programs SET category = ? WHERE id = ?", (effective, entry_id))
        return {"category": effective, "manual": category is not None}
