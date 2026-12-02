import os
import sqlite3
import tempfile
import threading
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

from apps.features.program_index.backend import discovery
from apps.features.program_index.backend.service import ProgramIndex, register
from opendesk_worker.protocol import ProtocolError, Request
from opendesk_worker.registry import MethodRegistry


def program(char, name, target, sources):
    return {"id": char * 64, "name": name, "target": target, "sources": sources}


class ProgramIndexTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.directory = Path(temp.name)
        self.service = ProgramIndex(self.directory)
        self.addCleanup(self.service.close)
        self.drives = patch.object(discovery, "list_fixed_drives", return_value=[])
        self.drives.start()
        self.addCleanup(self.drives.stop)
        self.chrome = program("a", "Google Chrome", r"C:\Apps\chrome.exe", ["start-menu", "app-path"])
        self.other = program("b", "便携软件", r"D:\测试\Tool.exe", ["directory"])

    def refresh(self, entries, warnings=()):
        with patch.object(discovery, "scan", return_value=(entries, list(warnings))):
            self.service.scan({})
            self.service.thread.join(3)
        self.assertEqual(self.service.state({})["scan"]["status"], "completed")

    def test_filter_paging_and_persistent_category_for_returning_program(self):
        self.refresh([self.chrome, self.other], ["一个来源无法访问"])
        result = self.service.query({"search": "CHROME", "source": "app-path", "category": "网页浏览"})
        self.assertEqual([(row["name"], row["manual"]) for row in result["items"]], [("Google Chrome", False)])
        self.assertEqual(self.service.query({"search": "测试 tool.EXE"})["items"][0]["id"], self.other["id"])
        self.assertEqual(self.service.query({"offset": 1, "limit": 1})["items"][0]["name"], "便携软件")
        self.assertEqual(self.service.query({"source": "desktop"})["total"], 0)
        self.assertEqual(self.service.state({})["warnings"], ["一个来源无法访问"])

        self.service.categorize({"id": self.other["id"], "category": "日常工具"})
        self.refresh([])
        self.refresh([self.other])
        reopened = ProgramIndex(self.directory)
        self.addCleanup(reopened.close)
        self.assertEqual(reopened.query({"category": "日常工具"})["items"][0]["manual"], True)
        reset = reopened.categorize({"id": self.other["id"], "category": None})
        self.assertEqual(reset, {"category": "未分类", "manual": False})
        self.assertNotIn("日常工具", {item["name"] for item in reopened.query({})["categories"]})

    def test_cancel_preserves_snapshot_and_accepts_category_edit_while_scanning(self):
        self.refresh([self.other])
        original = self.service.state({})["updatedAt"]
        entered = threading.Event()
        stop = threading.Event()
        self.addCleanup(stop.set)

        def scan(_roots, cancel, progress):
            progress("directory", 1)
            entered.set()
            stop.wait(3)
            self.assertTrue(cancel.is_set())
            return [self.chrome], []

        with patch.object(discovery, "scan", side_effect=scan) as mock:
            self.service.scan({})
            self.assertTrue(entered.wait(3))
            self.assertEqual(self.service.scan({})["scan"]["stage"], "directory")
            self.assertEqual(mock.call_count, 1)
            self.service.categorize({"id": self.other["id"], "category": "常用"})
            with self.assertRaises(ProtocolError):
                self.service.roots({"roots": []})
            self.assertEqual(self.service.cancel({})["scan"]["status"], "cancelling")
            stop.set()
            self.service.thread.join(3)
        self.assertEqual(self.service.state({})["scan"]["status"], "cancelled")
        self.assertEqual(self.service.state({})["updatedAt"], original)
        self.assertEqual(self.service.query({"category": "常用"})["total"], 1)

    def test_discovery_failure_and_invalid_replacement_leave_previous_snapshot(self):
        self.refresh([self.other])
        with patch.object(discovery, "scan", side_effect=RuntimeError("无法读取程序来源。")):
            self.service.scan({})
            self.service.thread.join(3)
        self.assertEqual(self.service.state({})["scan"]["error"], "无法读取程序来源。")
        with patch.object(discovery, "scan", return_value=([self.chrome, self.chrome], [])):
            self.service.scan({})
            self.service.thread.join(3)
        self.assertEqual(self.service.state({})["scan"]["status"], "failed")
        self.assertEqual(self.service.query({})["items"][0]["name"], self.other["name"])

    def test_two_large_snapshots_work_with_unusable_system_temp(self):
        # Large enough for SQLite's statement journal to spill under FILE temp_store.
        # Windows GetTempPath accepts this name even though the directory is absent.
        missing = str(self.directory / "unavailable-temp")
        with patch.dict(os.environ, TEMP=missing, TMP=missing):
            entries = [
                {"id": f"{i:064x}", "name": f"工具 {i}",
                 "target": "C:\\Programs\\" + ("folder\\" * 30) + f"tool{i}.exe", "sources": ["directory"]}
                for i in range(600)
            ]
            self.refresh(entries)
            self.service.categorize({"id": entries[0]["id"], "category": "常用工具"})
            self.refresh(entries + [self.other])
            self.assertEqual(self.service.state({})["count"], 601)
            self.assertEqual(self.service.query({"category": "常用工具"})["items"][0]["id"], entries[0]["id"])

    def test_roots_and_stale_refresh_from_another_worker(self):
        self.refresh([self.other])
        with patch.object(discovery, "validate_root", side_effect=lambda path: path):
            self.service.roots({"roots": [r"D:\Apps", r"d:\apps"]})
        self.assertEqual(len(ProgramIndex(self.directory).state({})["roots"]), 1)
        def change_roots(_roots, _cancel, _progress):
            ProgramIndex(self.directory).roots({"roots": []})
            return [self.chrome], []
        with patch.object(discovery, "scan", side_effect=change_roots):
            self.service.scan({})
            self.service.thread.join(3)
        self.assertEqual(self.service.state({})["scan"]["status"], "failed")
        self.assertEqual(self.service.query({})["items"][0]["id"], self.other["id"])

    def test_only_declared_methods_and_bounded_inputs(self):
        registry = MethodRegistry()
        register(registry)
        with patch.dict(os.environ, OPENDESK_MODULE_DATA_DIR=str(self.directory)):
            for method, params in [
                ("programs.scan", {"path": "anything"}),
                ("programs.roots", {"roots": "not an array"}),
                ("programs.query", {"limit": True}),
                ("programs.query", {"offset": -1}),
                ("programs.query", {"source": []}),
                ("programs.query", {"category": "a" * 33}),
                ("programs.categorize", {"id": self.other["id"], "category": " "}),
                ("programs.categorize", {"id": "bad-id", "category": None}),
                ("programs.launch", {"path": "test.exe"}),
            ]:
                with self.subTest(method=method, params=params), self.assertRaises(ProtocolError):
                    registry.dispatch(Request("request", method, params))
            self.assertEqual(registry.dispatch(Request("state", "programs.state", {})).value["count"], 0)

    def test_incompatible_data_is_rejected_without_reset(self):
        with closing(sqlite3.connect(self.service.catalog.path)) as db:
            db.execute("PRAGMA user_version = 2")
        with self.assertRaisesRegex(ProtocolError, "格式不兼容"):
            ProgramIndex(self.directory)
        with closing(sqlite3.connect(self.service.catalog.path)) as db:
            self.assertEqual(db.execute("PRAGMA user_version").fetchone()[0], 2)
