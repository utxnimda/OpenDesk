import sqlite3
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from apps.features.virtual_partner.backend.followups import matches_keyword, validated_followup
from apps.features.virtual_partner.backend.store import PartnerStore, StoreError


class FollowupStoreTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.store = PartnerStore(self.root)
        self.addCleanup(lambda: self.store.close())
        self.idea = {"question": "下一次想了解水印的制作过程。", "keyword": "水印"}

    @property
    def log(self):
        return self.store.outings

    def read(self, identity, title, *, follow=None, propose=None):
        self.log.begin(identity)
        self.log.record_read(identity, {"bvid": "BV" + identity, "title": title, "author": "作者",
                                        "description": "来源正文"}, "读到公开资料。", followup_source=follow)
        self.log.finish(identity, "completed", "已读。", "skipped", followup=propose)

    def reopen(self):
        self.store.close()
        self.store = PartnerStore(self.root)

    def test_only_new_verified_matching_detail_completes_the_receipt(self):
        self.read("source", "水印教程", propose=self.idea)
        self.reopen()
        self.assertEqual(self.log.state()["followup"], {**self.idea, "sourceId": "source", "sourceTitle": "水印教程",
                         "status": "pending", "resultId": None, "resultTitle": None})
        self.read("mismatch", "实际详情已变", follow="source", propose={"question": "另一件事", "keyword": "详情"})
        self.assertEqual(self.log.followup()["sourceId"], "source")
        self.assertEqual(self.log.followup()["status"], "pending")
        self.assertEqual(self.log.run("mismatch")["read"]["title"], "实际详情已变")
        self.log.record_read("mismatch", {"bvid": "BVfiction", "title": "水印", "author": "", "description": ""},
                             "重复回执", followup_source="source")
        self.read("unrelated", "水印", follow="stale-source")
        self.assertEqual(self.log.followup()["status"], "pending")
        self.read("result", "水印与纸纹", follow="source")
        self.reopen()
        result = self.log.followup()
        self.assertEqual((result["status"], result["resultId"], result["resultTitle"]), ("completed", "result", "水印与纸纹"))
        self.assertNotIn(self.idea["question"], str(self.log.run("result")))
        self.assertEqual(self.log.abandon_followup("source"), result)

    def test_abandon_and_late_completion_cannot_change_a_newer_idea(self):
        self.read("first", "水印教程", propose=self.idea)
        self.assertEqual(self.log.abandon_followup("first")["status"], "abandoned")
        self.read("second", "水印新线索", propose=self.idea)
        second = self.log.followup()
        self.assertEqual(self.log.abandon_followup("first"), second)
        self.read("late", "水印回答", follow="first")
        self.assertEqual(self.log.followup(), second)
        self.log.forget("second")
        self.read("after-forget", "水印与旧资料", follow="second")
        self.assertIsNone(self.log.followup())
        self.assertEqual(self.log.run("after-forget")["read"]["title"], "水印与旧资料")

    def test_interruption_after_verified_result_preserves_the_link(self):
        self.log.begin("no-detail")
        self.log.finish("no-detail", "skipped", "没有读到详情。", followup=self.idea)
        self.assertIsNone(self.log.followup())
        self.read("source", "水印教程", propose=self.idea)
        self.log.begin("found")
        self.log.record_read("found", {"bvid": "BVfound", "title": "造纸过程", "description": "实际读到水印做法",
                                      "author": "作者"}, "读到公开资料。", followup_source="source")
        self.reopen()
        self.assertEqual(self.log.followup()["resultId"], "found")
        self.assertEqual(self.log.run("found")["read"]["discussion"], "failed")
        self.assertEqual(self.log.followup()["status"], "completed")

    def test_old_writers_forgetting_either_receipt_clear_idea_and_chat_echo(self):
        for forgotten in ("source", "result"):
            with self.subTest(forgotten=forgotten):
                source = "source-" + forgotten
                result = "result-" + forgotten
                self.read(source, "水印起源", propose=self.idea)
                self.read(result, "水印新见闻", follow=source)
                topic = self.store.state()["currentTopicId"]
                turn = self.store.begin_turn(topic, "有什么新想法？", "before-" + forgotten)
                self.store.finish_turn(turn["id"], "completed", self.idea["question"])
                self.store.close()
                db = sqlite3.connect(self.root / "partner.sqlite3")
                identity = source if forgotten == "source" else result
                # The 0.8.3 writer knows the legacy tombstone, read receipt and chat epoch only.
                with db:
                    db.execute("""INSERT INTO partner_forgotten_reads_v1 SELECT id,bvid FROM outing_runs
                        WHERE id=?""", (identity,))
                    db.execute("""UPDATE outing_runs SET bvid=NULL,title=NULL,author=NULL,description=NULL,reason=NULL,
                        read_at=NULL,discussion=NULL,discussion_note=NULL,draft=NULL,message='已忘记这次外出。'
                        WHERE id=?""", (identity,))
                    db.execute("DELETE FROM outing_recalled WHERE read_id=?", (identity,))
                    db.execute("DELETE FROM partner_reply_drafts WHERE read_id=?", (identity,))
                    db.execute("UPDATE persona SET epoch=epoch+1 WHERE singleton=1")
                db.close()
                self.store = PartnerStore(self.root)
                self.assertIsNone(self.log.followup())
                self.assertFalse(self.store._db.execute("SELECT 1 FROM partner_followup_v1").fetchone())
                turn = self.store.begin_turn(topic, "再说一句", "after-" + forgotten)
                context = self.store.prompt(turn["id"])
                self.assertNotIn(self.idea["question"], str(context))
                self.store.finish_turn(turn["id"], "completed", "好的。")

    def test_proposal_is_grounded_and_finish_is_atomic(self):
        video = {"bvid": "BVtest", "title": "Ｓｃａｔｔｅｒ 类", "description": "cat 与纸纹", "author": "水印"}
        self.assertTrue(matches_keyword("CAT", video))
        self.assertFalse(matches_keyword("CAT", {**video, "description": ""}))
        self.assertFalse(matches_keyword("水印", video))
        for value in (self.idea, {"question": "继续了解", "keyword": "c"},
                      {"question": "http://test.invalid", "keyword": "cat"},
                      {"question": "多行\n问题", "keyword": "纸纹"}):
            with self.subTest(value=value), self.assertRaises(StoreError):
                validated_followup(value, video)
        self.log.begin("source")
        self.log.record_read("source", video, "读到了标题和简介。")
        with self.assertRaises(StoreError):
            self.log.finish("source", "completed", "已读。", "skipped", followup=self.idea)
        self.assertEqual(self.log.run("source")["status"], "running")
        self.assertIsNone(self.log.followup())
        self.log.finish("source", "completed", "已读。", "skipped", followup={"question": "想再了解纸纹", "keyword": "纸纹"})
        self.assertEqual(self.log.followup()["status"], "pending")

    def test_additive_upgrade_and_unsupported_version_preserve_existing_receipts(self):
        self.read("legacy", "旧版阅读")
        self.store.close()
        db = sqlite3.connect(self.root / "partner.sqlite3")
        with db:
            db.execute("DROP TRIGGER partner_forget_followup_v1")
            db.execute("DROP TABLE partner_followup_v1")
        db.close()
        self.store = PartnerStore(self.root)
        self.assertIsNone(self.log.followup())
        self.assertEqual(self.log.run("legacy")["read"]["title"], "旧版阅读")
        self.log.begin("unfinished")
        self.store.close()
        db = sqlite3.connect(self.root / "partner.sqlite3")
        with db:
            db.execute("CREATE TABLE partner_followup_v2(newer TEXT)")
        with self.assertRaisesRegex(StoreError, "版本不兼容"):
            PartnerStore(self.root)
        self.assertEqual(db.execute("SELECT status FROM outing_runs WHERE id='unfinished'").fetchone()[0], "running")
        with db:
            db.execute("DROP TABLE partner_followup_v2")
        db.close()
        self.store = PartnerStore(self.root)
        self.assertEqual(self.log.run("legacy")["read"]["title"], "旧版阅读")
