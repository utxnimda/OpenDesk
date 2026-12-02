"""An outing follow-up belongs to the local partner and its two verified read receipts."""
import re
from unicodedata import category

from .records import StoreError, _checked, _fold, contains_keyword


_LINK = re.compile(r"[a-z][a-z0-9+.-]*://|\b(?:www\.|mailto:|data:|javascript:)", re.I)


def matches_keyword(keyword, video):
    return any(contains_keyword(keyword, video[field]) for field in ("title", "description"))


def validated_followup(value, video):
    if not isinstance(value, dict) or set(value) != {"question", "keyword"}:
        raise StoreError("FOLLOWUP_FORMAT", "后续念头需要一个问题和来源中的关键词。")
    question = _checked(value["question"], 120, "后续问题")
    keyword = _checked(value["keyword"], 32, "跟进关键词")
    for raw in value.values():
        if any(category(ch) in ("Cc", "Cf", "Cs", "Zl", "Zp") for ch in raw) or _LINK.search(_fold(raw)):
            raise StoreError("FOLLOWUP_FORMAT", "后续问题与关键词须为单行文字，不能包含链接。")
    if sum(ch.isalnum() for ch in keyword) < 2 or not matches_keyword(keyword, video):
        raise StoreError("FOLLOWUP_FORMAT", "跟进关键词须取自标题或简介，并包含至少两个字母、汉字或数字。")
    return {"question": question, "keyword": keyword}


class Followups:
    """The owning outing log controls locking and commits changes with the corresponding read."""

    def __init__(self, db):
        self.db = db

    def initialize(self):
        tables = {row[0] for row in self.db.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name GLOB 'partner_followup_v[0-9]*'")}
        if tables - {"partner_followup_v1"}:
            raise StoreError("DATA_SCHEMA", "外出跟进记录版本不兼容，原数据已保留。")
        self.db.execute("""CREATE TABLE IF NOT EXISTS partner_followup_v1 (
            singleton INTEGER PRIMARY KEY CHECK(singleton=1),version INTEGER NOT NULL CHECK(version=1),
            source_id TEXT NOT NULL REFERENCES outing_runs(id) ON DELETE CASCADE,
            question TEXT NOT NULL,keyword TEXT NOT NULL,
            status TEXT NOT NULL CHECK(status IN ('pending','completed','abandoned')),
            result_id TEXT REFERENCES outing_runs(id) ON DELETE CASCADE,
            CHECK((status='completed')=(result_id IS NOT NULL)),CHECK(source_id<>result_id))""")
        columns = [row[1] for row in self.db.execute("PRAGMA table_info(partner_followup_v1)")]
        if (columns != ["singleton", "version", "source_id", "question", "keyword", "status", "result_id"]
                or self.db.execute("SELECT 1 FROM partner_followup_v1 WHERE version!=1 LIMIT 1").fetchone()):
            raise StoreError("DATA_SCHEMA", "外出跟进记录版本不兼容，原数据已保留。")
        # Older packages forget an outing by clearing its bvid and advancing the persona epoch.
        self.db.execute("""CREATE TRIGGER IF NOT EXISTS partner_forget_followup_v1 AFTER UPDATE OF bvid ON outing_runs
            WHEN OLD.bvid IS NOT NULL AND NEW.bvid IS NULL BEGIN
            DELETE FROM partner_followup_v1 WHERE source_id=NEW.id OR result_id=NEW.id;
            END""")

    def current(self):
        row = self.db.execute("""SELECT f.source_id AS sourceId,s.title AS sourceTitle,f.question,f.keyword,f.status,
            f.result_id AS resultId,r.title AS resultTitle FROM partner_followup_v1 f
            JOIN outing_runs s ON s.id=f.source_id AND s.bvid IS NOT NULL
            LEFT JOIN outing_runs r ON r.id=f.result_id AND r.bvid IS NOT NULL
            WHERE f.singleton=1 AND (f.result_id IS NULL OR r.id IS NOT NULL)""").fetchone()
        return dict(row) if row else None

    def propose(self, source_id, proposal):
        if self.db.execute("SELECT 1 FROM partner_followup_v1 WHERE status='pending'").fetchone():
            return
        source = self.db.execute("""SELECT title,description FROM outing_runs WHERE id=? AND bvid IS NOT NULL
            AND status='completed' AND discussion IN ('draft','skipped')""", (source_id,)).fetchone()
        if source is None:
            return
        value = validated_followup(proposal, source)
        self.db.execute("""INSERT INTO partner_followup_v1 VALUES(1,1,?,?,?,'pending',NULL)
            ON CONFLICT(singleton) DO UPDATE SET source_id=excluded.source_id,question=excluded.question,
            keyword=excluded.keyword,status='pending',result_id=NULL""", (source_id, value["question"], value["keyword"]))

    def complete(self, source_id, result_id, video):
        row = self.db.execute("""SELECT keyword FROM partner_followup_v1
            WHERE source_id=? AND source_id<>? AND status='pending'""", (source_id, result_id)).fetchone()
        if row and matches_keyword(row["keyword"], video):
            self.db.execute("UPDATE partner_followup_v1 SET result_id=?,status='completed' WHERE source_id=?",
                            (result_id, source_id))

    def abandon(self, source_id):
        self.db.execute("UPDATE partner_followup_v1 SET status='abandoned' WHERE source_id=? AND status='pending'",
                        (source_id,))
        return self.current()
