import os
from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import patch

from apps.features.program_index.backend import discovery


@unittest.skipUnless(os.name == "nt", "Windows program sources")
class ProgramDiscoveryTests(unittest.TestCase):
    def test_refresh_merges_sources_and_preserves_launch_modes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            exe = root / "tools" / "example.exe"
            exe.parent.mkdir()
            exe.touch()
            (exe.parent / "DOS工具.CoM").touch()
            documents = root / "manual.txt"
            documents.touch()
            menu = root / "menu"
            menu.mkdir()
            for name in ["普通.lnk", "专用模式.lnk", "文档.lnk", "失效.lnk"]:
                (menu / name).touch()
            arguments = "--profile private-example"

            def metadata(paths, _cancel):
                targets = {
                    "普通": [str(exe), "", "Example.Id"],
                    "专用模式": [str(exe), arguments, ""],
                    "文档": [str(documents), "", ""],
                    "失效": [str(root / "gone.exe"), "", ""],
                }
                return {
                    "links": [targets[Path(path).stem] for path in paths],
                    "apps": [
                        ["Example", "Example.Id", str(exe), ""],
                        ["商店应用", "Example.App_123!App", "", ""],
                        ["说明书", "Example.Manual", str(documents), ""],
                    ],
                    "appErrors": 0,
                }

            with (patch.object(discovery, "_shell_folders", return_value=[("desktop", str(menu))]),
                  patch.object(discovery, "_shell_metadata", side_effect=metadata),
                  patch.object(discovery, "_registry_paths", return_value=[str(exe)]),
                  patch.object(discovery, "_walk", wraps=discovery._walk) as walk):
                entries, warnings = discovery.scan([str(exe.parent), str(root)], threading.Event(), lambda *_: None)
                self.assertNotIn(exe.parent, [call.args[0] for call in walk.call_args_list])
                again, _ = discovery.scan([str(root)], threading.Event(), lambda *_: None)

            self.assertEqual(warnings, [])
            self.assertEqual(again, entries)
            by_name = {entry["name"]: entry for entry in entries}
            self.assertEqual(set(by_name), {"普通", "专用模式", "商店应用", "DOS工具"})
            self.assertEqual(set(by_name["普通"]["sources"]), {"desktop", "registered-app", "directory", "app-path"})
            self.assertNotEqual(by_name["普通"]["id"], by_name["专用模式"]["id"])
            self.assertNotIn(arguments, str(entries))

    def test_scan_root_rejects_unc_and_device_paths_before_filesystem_access(self):
        with (patch.object(discovery, "_drive_roots", return_value=["C:\\"]),
              patch.object(discovery, "_check_tree_path") as check):
            for root in (r"\\server\share", r"\\?\C:\tools", r"\\.\C:", "C:relative", r"Z:\tools",
                         r"C:\tools:stream", r"C:\NUL", "C:\\a\x00b"):
                with self.subTest(root=root), self.assertRaises(ValueError):
                    discovery.validate_root(root)
            check.assert_not_called()

    def test_fixed_drive_root_allowed_and_junction_is_not_followed(self):
        import _winapi
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.assertEqual(discovery.validate_root(root.anchor), root.anchor)
            scan_root = root / "apps"
            external = root / "outside"
            scan_root.mkdir()
            external.mkdir()
            (external / "other.exe").touch()
            _winapi.CreateJunction(str(external), str(scan_root / "junction"))
            with self.assertRaises(ValueError):
                discovery.validate_root(str(scan_root / "junction"))
            issues = []
            found = list(discovery._walk(scan_root, {".exe"}, threading.Event(), issues.append))
            self.assertEqual(found, [])
            self.assertTrue(issues)

    def test_cancel_interrupts_walk_and_aborts_result(self):
        with tempfile.TemporaryDirectory() as temp:
            for index in range(3):
                (Path(temp) / f"{index}.exe").touch()
            cancel = threading.Event()
            walk = discovery._walk(Path(temp), {".exe"}, cancel, lambda _: None)
            next(walk)
            cancel.set()
            with self.assertRaises(discovery.ScanCancelled):
                next(walk)
            with self.assertRaises(discovery.ScanCancelled):
                discovery.scan([], cancel, lambda *_: None)

    def test_no_usable_source_preserves_failure(self):
        with (patch.object(discovery, "_shell_folders", return_value=[]),
              patch.object(discovery, "_shell_metadata", side_effect=OSError()),
              patch.object(discovery, "_registry_paths", return_value=[])):
            with self.assertRaisesRegex(RuntimeError, "Windows Shell"):
                discovery.scan([], threading.Event(), lambda *_: None)
