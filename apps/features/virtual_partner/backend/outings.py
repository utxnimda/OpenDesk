"""Partner-owned Bilibili read receipts. Only verified detail responses become experiences."""
from __future__ import annotations

from contextlib import contextmanager
from hashlib import sha256
from heapq import nlargest
import re
import sqlite3

from .followups import Followups
from .records import StoreError, _checked, _fold, _key, _now, _tokens, contains_keyword


_RECENT = re.compile(r"(?:最近|今天|上次|刚才|这几天).{0,12}(?:看|读|逛|外出|浏览|B站|B 站|经历|近况|评论|留言|回复)|(?:外出|逛了|看了|读了|浏览过|评论过|回复过).{0,6}(?:什么|哪些)", re.I)
_DISCUSSION = re.compile(r"评论|留言|回复|讨论|草稿")
_PAST_DISCUSSION = re.compile(r"(?:B\s*站|外出|视频下|拟过|写过|收到过).{0,18}(?:评论|留言|回复|草稿)|(?:评论|留言|回复)(?:过|了).{0,8}(?:谁|什么|哪些)", re.I)
_PAGE_SIZE = 12
_FOLLOWUP_QUERY = re.compile(r"跟进|念头|接着查|继续查|上次想查|还想(?:查|找|看|了解|研究)|为什么想(?:查|找|看)|后来.{0,8}(?:查|找|读)到|想再找")
_TABLES = {
    "outing_meta": "singleton INTEGER PRIMARY KEY CHECK(singleton=1),version INTEGER NOT NULL",
    "outing_interests": "position INTEGER PRIMARY KEY,interest TEXT NOT NULL UNIQUE",
    "outing_runs": """id TEXT PRIMARY KEY,status TEXT NOT NULL
        CHECK(status IN ('running','completed','skipped','failed','interrupted')),message TEXT NOT NULL DEFAULT '',
        bvid TEXT UNIQUE,title TEXT,author TEXT,description TEXT,read_at INTEGER,reason TEXT,
        discussion TEXT CHECK(discussion IN ('pending','draft','skipped','failed')),
        discussion_note TEXT,draft TEXT""",
    "outing_recalled": """turn_id TEXT NOT NULL REFERENCES turns(id),read_id TEXT NOT NULL REFERENCES outing_runs(id),
        PRIMARY KEY(turn_id,read_id)""",
}


class OutingLog:
    def __init__(self, db, lock):
        self.db, self.lock = db, lock
        self._followups = Followups(db)

    def initialize(self):
        tables = {row[0] for row in self.db.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name GLOB 'outing_*'")}
        if not tables:
            for name, columns in _TABLES.items():
                self.db.execute(f"CREATE TABLE {name}({columns})")
            self.db.execute("INSERT INTO outing_meta VALUES(1,1)")
            self.db.execute("CREATE UNIQUE INDEX outing_one_running ON outing_runs(status) WHERE status='running'")
        else:
            if tables != _TABLES.keys():
                raise StoreError("DATA_SCHEMA", "伙伴外出记录的结构不完整，原数据已保留。")
            version = self.db.execute("SELECT version FROM outing_meta WHERE singleton=1").fetchone()
            if not version or version[0] != 1:
                raise StoreError("DATA_SCHEMA", "伙伴外出记录版本不兼容，原数据已保留。")
        # The 0.7 reader ignores this companion table and sees a forgotten run as having no read.
        self.db.execute("""CREATE TABLE IF NOT EXISTS partner_forgotten_reads_v1 (
            read_id TEXT PRIMARY KEY REFERENCES outing_runs(id), bvid TEXT UNIQUE NOT NULL)""")
        self.db.execute("""CREATE TRIGGER IF NOT EXISTS partner_keep_forgotten_reads BEFORE UPDATE OF bvid ON outing_runs
            WHEN EXISTS(SELECT 1 FROM partner_forgotten_reads_v1 WHERE bvid=NEW.bvid)
            BEGIN SELECT RAISE(ABORT, 'forgotten outing'); END""")
        self._initialize_targets()
        self._interrupt_running()
        self._initialize_replies()
        self._followups.initialize()

    def _initialize_targets(self):
        # Separate from the outing_* tables whose exact set is validated by older readers.
        table = "partner_outing_target_v1"
        tables = {row[0] for row in self.db.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name GLOB 'partner_outing_target_v[0-9]*'")}
        if tables - {table}:
            raise StoreError("DATA_SCHEMA", "指定视频请求的记录版本不兼容，原数据已保留。")
        self.db.execute("""CREATE TABLE IF NOT EXISTS partner_outing_target_v1 (
            run_id TEXT PRIMARY KEY REFERENCES outing_runs(id), digest TEXT NOT NULL CHECK(length(digest)=64))""")
        if [row[1] for row in self.db.execute("PRAGMA table_info(partner_outing_target_v1)")] != ["run_id", "digest"]:
            raise StoreError("DATA_SCHEMA", "指定视频请求的记录结构不完整，原数据已保留。")

    def _initialize_replies(self):
        # Separate prefix so the 0.7 outing schema can still be opened after an upgrade.
        self.db.execute("""CREATE TABLE IF NOT EXISTS partner_reply_drafts (
            id TEXT PRIMARY KEY, read_id TEXT NOT NULL REFERENCES outing_runs(id), version INTEGER NOT NULL DEFAULT 1 CHECK(version=1),
            incoming TEXT NOT NULL, draft TEXT NOT NULL DEFAULT '', note TEXT NOT NULL DEFAULT '',
            status TEXT NOT NULL CHECK(status IN ('pending','draft','skipped','failed')))""")
        columns = [row[1] for row in self.db.execute("PRAGMA table_info(partner_reply_drafts)")]
        if (columns != ["id", "read_id", "version", "incoming", "draft", "note", "status"]
                or self.db.execute("SELECT 1 FROM partner_reply_drafts WHERE version!=1 LIMIT 1").fetchone()):
            raise StoreError("DATA_SCHEMA", "外出来评版本不兼容，原数据已保留。")
        self.db.execute("""CREATE UNIQUE INDEX IF NOT EXISTS partner_reply_once ON partner_reply_drafts(read_id,incoming)
            WHERE status!='failed'""")
        self.db.execute("CREATE INDEX IF NOT EXISTS partner_replies_by_read ON partner_reply_drafts(read_id)")
        self.db.execute("""UPDATE partner_reply_drafts SET status='failed',note='上次拟稿中断。'
            WHERE status='pending'""")

    def interrupt(self):
        with self.lock, self.db:
            self._interrupt_running()

    def _interrupt_running(self):
        self.db.execute("""UPDATE outing_runs SET status='completed',message='已读内容保留，讨论中断。',
            discussion='failed',discussion_note='准备讨论时页签关闭，未生成草稿。'
            WHERE status='running' AND bvid IS NOT NULL""")
        self.db.execute("""UPDATE outing_runs SET status='interrupted',message='外出中断，没有取得可保存的内容。'
            WHERE status='running'""")

    def _interests(self):
        return [row[0] for row in self.db.execute("SELECT interest FROM outing_interests ORDER BY position")]

    def save_interests(self, interests):
        if not isinstance(interests, list) or len(interests) > 8:
            raise StoreError("INVALID_PARAMS", "最多可以设置八个外出兴趣。")
        clean = [_checked(value, 32, "兴趣") for value in interests]
        if len({_fold(value) for value in clean}) != len(clean):
            raise StoreError("INVALID_PARAMS", "请合并重复的外出兴趣。")
        with self.lock, self.db:
            self.db.execute("DELETE FROM outing_interests")
            self.db.executemany("INSERT INTO outing_interests VALUES(?,?)", enumerate(clean))
        return {"interests": clean}

    @staticmethod
    def _read(row):
        if row["bvid"] is None:
            return None
        return {"id": row["id"], "bvid": row["bvid"], "url": f'https://www.bilibili.com/video/{row["bvid"]}/',
                "title": row["title"], "author": row["author"], "description": row["description"],
                "readAt": row["read_at"], "reason": row["reason"], "draft": row["draft"],
                "discussion": row["discussion"], "discussionNote": row["discussion_note"]}

    def _run(self, row):
        return {"id": row["id"], "status": row["status"], "message": row["message"], "read": self._read(row)}

    def state(self):
        with self.lock:
            latest = self.db.execute("SELECT * FROM outing_runs ORDER BY rowid DESC LIMIT 1").fetchone()
            reads = self.db.execute("SELECT * FROM outing_runs WHERE bvid IS NOT NULL ORDER BY rowid DESC LIMIT 20")
            result = {"interests": self._interests(), "latest": self._run(latest) if latest else None,
                      "reads": [self._read(row) for row in reads]}
            followup = self._followups.current()
            if followup:
                result["followup"] = followup
            return result

    def followup(self):
        with self.lock:
            return self._followups.current()

    def abandon_followup(self, source_id):
        with self.lock, self.db:
            return self._followups.abandon(_key(source_id))

    def run(self, identity):
        with self.lock:
            row = self.db.execute("SELECT * FROM outing_runs WHERE id=?", (_key(identity),)).fetchone()
            if not row:
                raise StoreError("NOT_FOUND", "找不到这次伙伴外出。")
            return self._run(row)

    def begin(self, identity, bvid=None):
        digest = sha256(bvid.encode('ascii')).hexdigest() if bvid is not None else None
        with self.lock, self.db:
            previous = self.db.execute("""SELECT t.digest FROM outing_runs r LEFT JOIN partner_outing_target_v1 t
                ON t.run_id=r.id WHERE r.id=?""", (_key(identity),)).fetchone()
            if previous:
                if previous[0] != digest:
                    raise StoreError("REQUEST_CONFLICT", "此请求编号已用于另一次外出。")
                return None
            if self.db.execute("SELECT 1 FROM outing_runs WHERE status='running'").fetchone():
                raise StoreError("OUTING_BUSY", "伙伴正在外出，请等待这次外出结束。")
            self.db.execute("INSERT INTO outing_runs(id,status) VALUES(?,'running')", (identity,))
            if bvid is not None:
                self.db.execute("INSERT INTO partner_outing_target_v1 VALUES(?,?)", (identity, digest))
                if self._seen(bvid):
                    self.db.execute("""UPDATE outing_runs SET status='skipped',message='这条视频已处理过，本次跳过。'
                        WHERE id=?""", (identity,))
                    return None
            persona = dict(self.db.execute("SELECT name,personality FROM persona WHERE singleton=1").fetchone())
            return persona, self._interests()

    def _seen(self, bvid):
        return self.db.execute("""SELECT 1 FROM outing_runs WHERE bvid=? UNION ALL
            SELECT 1 FROM partner_forgotten_reads_v1 WHERE bvid=?""", (bvid, bvid)).fetchone() is not None

    def unseen(self, candidates):
        with self.lock:
            return [item for item in candidates if not self._seen(item["bvid"])]

    def is_remembered(self, identity):
        with self.lock:
            return self.db.execute("SELECT 1 FROM outing_runs WHERE id=? AND bvid IS NOT NULL",
                                   (_key(identity),)).fetchone() is not None

    def reply_notes(self, read_id):
        with self.lock:
            rows = self.db.execute("""SELECT id,incoming,draft,status,note FROM partner_reply_drafts
                WHERE read_id=? ORDER BY rowid DESC""", (_key(read_id),))
            return [dict(row) for row in rows]

    @contextmanager
    def reserve_reply(self, read_id, identity, incoming, *, busy):
        """Lock the source through model selection; reserve new work only if selection succeeds."""
        with self.lock:
            read = self.db.execute("SELECT * FROM outing_runs WHERE id=? AND bvid IS NOT NULL", (read_id,)).fetchone()
            if not read:
                raise StoreError("OUTING_MISSING", "这条外出见闻不存在或已忘记。")
            existing = self.db.execute("SELECT read_id,incoming FROM partner_reply_drafts WHERE id=?", (identity,)).fetchone()
            if existing:
                if existing["read_id"] != read_id or existing["incoming"] != incoming:
                    raise StoreError("REQUEST_CONFLICT", "此请求编号已用于另一条评论。")
                yield identity, None
                return
            previous = self.db.execute("""SELECT id FROM partner_reply_drafts
                WHERE read_id=? AND incoming=? AND status!='failed'""", (read_id, incoming)).fetchone()
            if previous:
                yield previous["id"], None
                return
            if busy:
                raise StoreError("REPLY_BUSY", "上一个回复正在拟稿。")
            count = self.db.execute("SELECT count(*) FROM partner_reply_drafts WHERE read_id=?", (read_id,)).fetchone()[0]
            if count >= 10:
                raise StoreError("REPLY_LIMIT", "这一条见闻已保存十条来评。")
            personality = self.db.execute("SELECT personality FROM persona WHERE singleton=1").fetchone()[0]
            yield identity, (personality, self._read(read))
            with self.db:
                self.db.execute("INSERT INTO partner_reply_drafts(id,read_id,incoming,status) VALUES(?,?,?,'pending')",
                                (identity, read_id, incoming))

    def finish_reply(self, identity, status, note, draft=""):
        try:
            with self.lock, self.db:
                self.db.execute("""UPDATE partner_reply_drafts SET draft=?,status=?,note=?
                    WHERE id=? AND status='pending'""", (draft, status, note, identity))
        except (sqlite3.Error, OSError) as exc:
            raise StoreError("REPLY_STORAGE", "回复草稿未能保存。请检查本地存储并重新打开页签。") from exc

    def memories(self, before_id=None, read_id=None):
        """Page the original receipts, including those already stored by version 0.7."""
        with self.lock:
            sql = "SELECT * FROM outing_runs WHERE bvid IS NOT NULL"
            params = []
            if before_id is not None and read_id is not None:
                raise StoreError("INVALID_PARAMS", "不能同时指定页码和单条经历。")
            if read_id is not None:
                sql += " AND id=?"
                params.append(_key(read_id))
            elif before_id is not None:
                cursor = self.db.execute("SELECT rowid FROM outing_runs WHERE id=?", (_key(before_id),)).fetchone()
                if not cursor:
                    raise StoreError("INVALID_CURSOR", "外出经历的页码无效。")
                sql += " AND rowid<?"
                params.append(cursor[0])
            rows = self.db.execute(sql + " ORDER BY rowid DESC LIMIT ?", (*params, _PAGE_SIZE + 1)).fetchall()
            entries = [{**self._read(row), "replyNotes": self.reply_notes(row["id"])} for row in rows[:_PAGE_SIZE]]
            return {"entries": entries, "nextBeforeId": entries[-1]["id"] if len(rows) > _PAGE_SIZE else None}

    def forget(self, identity):
        with self.lock, self.db:
            row = self.db.execute("SELECT bvid,status FROM outing_runs WHERE id=?", (_key(identity),)).fetchone()
            if not row or not row["bvid"]:
                if self.db.execute("SELECT 1 FROM partner_forgotten_reads_v1 WHERE read_id=?", (identity,)).fetchone():
                    return
                raise StoreError("NOT_FOUND", "找不到这条外出经历。")
            if row["status"] == "running":
                raise StoreError("OUTING_BUSY", "请等这次外出结束后再忘记。")
            self.db.execute("INSERT INTO partner_forgotten_reads_v1 VALUES(?,?)", (identity, row["bvid"]))
            self.db.execute("""UPDATE outing_runs SET bvid=NULL,title=NULL,author=NULL,description=NULL,reason=NULL,
                read_at=NULL,discussion=NULL,discussion_note=NULL,draft=NULL,message='已忘记这次外出。' WHERE id=?""",
                            (identity,))
            self.db.execute("DELETE FROM outing_recalled WHERE read_id=?", (identity,))
            self.db.execute("DELETE FROM partner_reply_drafts WHERE read_id=?", (identity,))
            # Historical chat stays readable, but earlier replies cannot echo forgotten details into future prompts.
            self.db.execute("UPDATE persona SET epoch=epoch+1 WHERE singleton=1")

    def record_read(self, identity, video, reason, *, followup_source=None):
        with self.lock, self.db:
            updated = self.db.execute("""UPDATE outing_runs SET bvid=?,title=?,author=?,description=?,reason=?,read_at=?,
                discussion='pending',discussion_note='',draft='' WHERE id=? AND status='running' AND bvid IS NULL""",
                            (video["bvid"], video["title"], video["author"], video["description"], reason, _now(), identity))
            if updated.rowcount and followup_source is not None:
                self._followups.complete(followup_source, identity, video)

    def finish(self, identity, status, message, discussion=None, draft="", *, followup=None):
        try:
            with self.lock, self.db:
                updated = self.db.execute("""UPDATE outing_runs SET status=?,message=?,discussion=?,
                    discussion_note=?,draft=? WHERE id=? AND status='running'""",
                                (status, message, discussion, message if discussion else None, draft, identity))
                if updated.rowcount and followup is not None:
                    self._followups.propose(identity, followup)
        except (sqlite3.Error, OSError) as exc:
            raise StoreError("OUTING_STORAGE", "外出结果未能完整保存，请检查本地数据目录并重新打开页签。") from exc

    def recall(self, turn):
        recent = _RECENT.search(turn["question"])
        discussion = _DISCUSSION.search(turn["question"])
        past_discussion = _PAST_DISCUSSION.search(turn["question"])
        tokens = {k: v for k, v in _tokens(turn["question"]).items() if v >= 3}
        followup = self.followup()
        if followup and not (_FOLLOWUP_QUERY.search(turn["question"])
                             or contains_keyword(followup["keyword"], turn["question"])):
            followup = None

        def score(text):
            return sum(tokens[word] for word in tokens.keys() & _tokens(text).keys())

        def candidates():
            for row in self.db.execute("SELECT * FROM outing_runs WHERE bvid IS NOT NULL ORDER BY rowid DESC"):
                base_score = score(" ".join((row["title"], row["author"], row["description"], row["draft"] or "")))
                notes = self.reply_notes(row["id"])
                matching = [(score(note["incoming"] + " " + (note["draft"] or "")), note) for note in notes]
                matching.sort(key=lambda entry: entry[0], reverse=True)
                note_score = matching[0][0] if matching else 0
                has_discussion = bool(row["draft"] or notes)
                is_source = followup is not None and row["id"] == followup["sourceId"]
                is_result = followup is not None and row["id"] == followup["resultId"]
                is_selected = row["id"] == turn["outing_read_id"]
                if is_selected or is_source or is_result or base_score or note_score or (recent or past_discussion) and (has_discussion or not discussion):
                    relevant = [note for weight, note in matching if weight or discussion][:2]
                    read = {**self._read(row), "replyNotes": relevant}
                    if is_selected:
                        read["selected"] = True
                    if is_source:
                        read["followup"] = followup
                    priority = (is_selected, is_source, is_result, base_score + note_score, bool(discussion and has_discussion))
                    yield priority, read

        selected = [entry for _, entry in nlargest(2, candidates(), key=lambda pair: pair[0])]
        self.db.execute("DELETE FROM outing_recalled WHERE turn_id=?", (turn["id"],))
        self.db.executemany("INSERT INTO outing_recalled VALUES(?,?)", [(turn["id"], row["id"]) for row in selected])
        return selected

    def references(self, identity):
        return [dict(row) for row in self.db.execute("""SELECT r.id,r.title FROM outing_recalled c
            JOIN outing_runs r ON r.id=c.read_id WHERE c.turn_id=? ORDER BY c.rowid""", (identity,))]
