"""Read Windows launch entries without starting or modifying their targets."""
from __future__ import annotations

import ctypes
import hashlib
import json
import ntpath
import os
from pathlib import Path, PureWindowsPath
import stat
import subprocess
import threading
import time
from collections import Counter
from collections.abc import Callable, Iterator


class ScanCancelled(Exception):
    pass


_LABELS = {
    "start-menu": "开始菜单", "desktop": "桌面", "registered-app": "Windows 应用列表",
    "app-path": "App Paths 注册表", "directory": "自选目录",
}
_SHORTCUT_TARGETS = {".exe", ".com", ".cmd", ".bat", ".msc", ".cpl", ".appref-ms"}


def _check(cancel: threading.Event) -> None:
    if cancel.is_set():
        raise ScanCancelled()


def _drive_roots(types: set[int]) -> list[str]:
    if os.name != "nt":
        return []
    kernel = ctypes.windll.kernel32
    mask = kernel.GetLogicalDrives()
    if not mask:
        raise OSError("无法读取本机磁盘列表。")
    roots = [f"{chr(65 + index)}:\\" for index in range(26) if mask & (1 << index)]
    return [root for root in roots if kernel.GetDriveTypeW(root) in types]


def list_fixed_drives() -> list[str]:
    return _drive_roots({3})


def _local_path(value: str, drives: set[str]) -> Path | None:
    # Reject UNC, device names and alternate data streams before any filesystem I/O.
    path = PureWindowsPath(value)
    if (not path.is_absolute() or path.anchor.casefold() not in drives or "\x00" in value
            or any(":" in part or PureWindowsPath(part).is_reserved() for part in path.parts[1:])):
        return None
    return Path(ntpath.normpath(str(path)))


def _is_reparse(info: os.stat_result) -> bool:
    return bool(getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT)


def _check_tree_path(path: Path) -> os.stat_result:
    # Check ancestors in order; inspecting a child first could follow a junction to a share.
    for parent in reversed(path.parents):
        if _is_reparse(parent.lstat()):
            raise ValueError("目录或文件经过重解析点。")
    info = path.lstat()
    if _is_reparse(info):
        raise ValueError("目录或文件是重解析点。")
    return info


def validate_root(value: str) -> str:
    if not isinstance(value, str) or not value.strip() or "\x00" in value:
        raise ValueError("请输入本机固定盘或可移动盘上的绝对目录。")
    path = _local_path(value.strip(), {drive.casefold() for drive in _drive_roots({2, 3})})
    if path is None:
        raise ValueError("请输入本机固定盘或可移动盘上的绝对目录。")
    try:
        info = _check_tree_path(path)
    except (OSError, ValueError) as error:
        raise ValueError("目录无法访问或经过重解析点，请选择可读取的本地目录。") from error
    if not stat.S_ISDIR(info.st_mode):
        raise ValueError("扫描位置必须是目录。")
    return str(path)


def _walk(root: Path, extensions: set[str], cancel: threading.Event,
          report: Callable[[str], None]) -> Iterator[Path]:
    pending = [root]
    while pending:
        _check(cancel)
        current = pending.pop()
        try:
            with os.scandir(current) as children:
                for child in children:
                    _check(cancel)
                    try:
                        info = child.stat(follow_symlinks=False)
                        if _is_reparse(info) or stat.S_ISLNK(info.st_mode):
                            report("已跳过重解析点")
                        elif stat.S_ISDIR(info.st_mode):
                            pending.append(Path(child.path))
                        elif stat.S_ISREG(info.st_mode) and ntpath.splitext(child.name)[1].lower() in extensions:
                            yield Path(child.path)
                    except OSError:
                        report("项目无法读取，请检查访问权限")
        except OSError:
            report("目录无法读取，请检查访问权限")


class _Catalog:
    def __init__(self) -> None:
        self.entries: dict[str, dict] = {}

    def add(self, name: str, target: str, source: str, arguments: str = "", *, app_id: bool = False) -> str:
        # Arguments distinguish profiles/launch modes; keep only their identity hash.
        identity = ("app:" if app_id else "file:") + ntpath.normcase(target) + "\0" + arguments
        key = hashlib.sha256(identity.encode("utf-8", errors="surrogatepass")).hexdigest()
        entry = self.entries.setdefault(key, {"id": key, "name": name, "target": target, "sources": []})
        if source not in entry["sources"]:
            entry["sources"].append(source)
        return key


# Fixed Shell metadata query. Paths travel as JSON on stdin, never as PowerShell code.
# WScript reads the shortcut without calling Run, Save or Resolve.
_SHELL_QUERY = r"""
$ErrorActionPreference = 'Stop'
[Console]::InputEncoding = New-Object System.Text.UTF8Encoding($false)
[Console]::OutputEncoding = New-Object System.Text.UTF8Encoding($false)
$paths = ConvertFrom-Json -InputObject ([Console]::In.ReadToEnd())
$shell = New-Object -ComObject Shell.Application
$links = New-Object 'Collections.Generic.List[object]'
$apps = New-Object 'Collections.Generic.List[object]'
$appErrors = 0
try {
    $folder = $shell.NameSpace('shell:AppsFolder')
    if ($null -eq $folder) { throw 'AppsFolder unavailable' }
    foreach ($item in $folder.Items()) {
        try {
            $apps.Add(@([string]$item.Name, [string]$item.Path,
                [string]$item.ExtendedProperty('System.Link.TargetParsingPath'),
                [string]$item.ExtendedProperty('System.Link.Arguments')))
        } catch { $appErrors++ }
    }
} catch { $appErrors++ }
$wsh = New-Object -ComObject WScript.Shell
foreach ($path in $paths) {
    try {
        $link = $wsh.CreateShortcut($path)
        $appId = ''
        $folder = $shell.NameSpace([IO.Path]::GetDirectoryName($path))
        if ($null -ne $folder) {
            $item = $folder.ParseName([IO.Path]::GetFileName($path))
            if ($null -ne $item) { $appId = [string]$item.ExtendedProperty('System.AppUserModel.ID') }
        }
        $links.Add(@([string]$link.TargetPath, [string]$link.Arguments, $appId))
    } catch { $links.Add($null) }
}
[Console]::Write((ConvertTo-Json -Depth 4 -Compress -InputObject @{
    links=$links; apps=$apps; appErrors=$appErrors
}))
"""


def _shell_metadata(paths: list[str], cancel: threading.Event) -> dict:
    # Resolve the system copy, independent of PATH and the current directory.
    directory = ctypes.create_unicode_buffer(32768)
    if not ctypes.windll.kernel32.GetSystemDirectoryW(directory, len(directory)):
        raise OSError("无法定位系统 Windows PowerShell。")
    powershell = Path(directory.value) / "WindowsPowerShell/v1.0/powershell.exe"
    with subprocess.Popen([str(powershell), "-NoLogo", "-NoProfile", "-NonInteractive", "-STA",
                           "-Command", _SHELL_QUERY], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL, creationflags=subprocess.CREATE_NO_WINDOW) as child:
        payload = json.dumps(paths).encode("utf-8")
        deadline = time.monotonic() + max(90, len(paths) // 5)
        try:
            while True:
                _check(cancel)
                if time.monotonic() >= deadline:
                    raise TimeoutError("Windows Shell 查询超时。")
                try:
                    output, _ = child.communicate(input=payload, timeout=0.25)
                    break
                except subprocess.TimeoutExpired:
                    payload = None  # communicate() retains input/output across timed waits.
        finally:
            if child.poll() is None:
                child.kill()
                child.communicate()
        if child.returncode:
            raise OSError("系统应用和快捷方式查询失败。")
    data = json.loads(output.decode("utf-8"))
    if not isinstance(data, dict) or len(data["links"]) != len(paths):
        raise ValueError("Windows Shell 返回的条目数量不一致。")
    return data


def _shell_folders() -> Iterator[tuple[str, str | None]]:
    # CSIDL_PROGRAMS, COMMON_PROGRAMS, DESKTOPDIRECTORY and COMMON_DESKTOPDIRECTORY.
    # DONT_VERIFY honors redirected folders without probing them before our local-drive check.
    for source, csidl in (("start-menu", 2), ("start-menu", 23), ("desktop", 16), ("desktop", 25)):
        buffer = ctypes.create_unicode_buffer(260)
        result = ctypes.windll.shell32.SHGetFolderPathW(None, csidl | 0x4000, None, 0, buffer)
        yield source, buffer.value if result == 0 else None


def _registry_paths(cancel: threading.Event, report: Callable[[str], None]) -> Iterator[str]:
    import winreg
    base = r"Software\Microsoft\Windows\CurrentVersion\App Paths"
    for hive in (winreg.HKEY_CURRENT_USER, winreg.HKEY_LOCAL_MACHINE):
        for view in (winreg.KEY_WOW64_64KEY, winreg.KEY_WOW64_32KEY):
            try:
                with winreg.OpenKey(hive, base, access=winreg.KEY_READ | view) as parent:
                    count = winreg.QueryInfoKey(parent)[0]
                    for index in range(count):
                        _check(cancel)
                        try:
                            key = winreg.EnumKey(parent, index)
                            with winreg.OpenKey(parent, key) as entry:
                                value, kind = winreg.QueryValueEx(entry, None)
                                if kind in (winreg.REG_SZ, winreg.REG_EXPAND_SZ) and value:
                                    yield winreg.ExpandEnvironmentStrings(value).strip().strip('"')
                        except FileNotFoundError:
                            continue  # Key without a default launch target.
                        except OSError:
                            report("注册项无法读取，请检查访问权限")
            except FileNotFoundError:
                continue  # A registry view with no App Paths is valid.
            except OSError:
                report("注册表视图无法读取，请检查访问权限")


def scan(roots: list[str], cancel: threading.Event, progress: Callable[[str, int], None]
         ) -> tuple[list[dict], list[str]]:
    _check(cancel)
    if os.name != "nt":
        raise RuntimeError("程序扫描需要 Windows。")
    drives = {drive.casefold() for drive in _drive_roots({2, 3})}
    warnings: Counter[tuple[str, str]] = Counter()
    catalog = _Catalog()

    def report(source: str, reason: str, count: int = 1) -> None:
        if count:
            warnings[source, reason] += count

    def usable_file(raw: str, extensions: set[str]) -> Path | None:
        if ntpath.splitext(raw)[1].lower() not in extensions:
            return None
        path = _local_path(raw, drives)
        if path is None:
            return None
        try:
            if stat.S_ISREG(_check_tree_path(path).st_mode):
                return path
        except (OSError, ValueError):
            pass  # Stale shortcuts and absent registered targets are not launchable.
        return None

    shortcuts: dict[str, set[str]] = {}
    for source, folder in _shell_folders():
        progress(source, len(catalog.entries))
        if not folder:
            report(source, "系统未返回目录位置")
            continue
        root = _local_path(folder, drives)
        if root is None:
            report(source, "已跳过非本机磁盘的目录")
            continue
        try:
            _check_tree_path(root)
        except FileNotFoundError:
            continue
        except (OSError, ValueError):
            report(source, "目录无法读取或经过重解析点")
            continue
        for path in _walk(root, {".exe", ".com", ".lnk"}, cancel, lambda reason: report(source, reason)):
            if path.suffix.lower() != ".lnk":
                catalog.add(path.stem, str(path), source)
            else:
                shortcuts.setdefault(str(path), set()).add(source)

    progress("registered-app", len(catalog.entries))
    try:
        shell = _shell_metadata(list(shortcuts), cancel)
    except (OSError, ValueError):
        report("registered-app", "无法读取系统应用，请检查 Windows Shell 后重试")
        for sources in shortcuts.values():
            for source in sources:
                report(source, "快捷方式读取失败")
        shell = {"links": [], "apps": [], "appErrors": 0}
    report("registered-app", "系统应用读取失败", shell["appErrors"])

    link_ids: dict[str, set[str]] = {}
    shortcut_keys: dict[str, str] = {}
    for (path, sources), row in zip(shortcuts.items(), shell["links"]):
        _check(cancel)
        if row is None:
            for source in sources:
                report(source, "快捷方式读取失败")
            continue
        target, arguments, app_id = row
        file = usable_file(target, _SHORTCUT_TARGETS)
        if file is None and not (not target and app_id):
            continue
        for source in sorted(sources):
            key = catalog.add(Path(path).stem, str(file) if file else app_id, source,
                              arguments, app_id=file is None)
            shortcut_keys[ntpath.normcase(path)] = key
            if app_id:
                link_ids.setdefault(app_id.casefold(), set()).add(key)

    for name, app_path, raw_target, arguments in shell["apps"]:
        _check(cancel)
        if not name or not app_path:
            continue
        key = shortcut_keys.get(ntpath.normcase(app_path)) or shortcut_keys.get(ntpath.normcase(raw_target))
        candidates = link_ids.get(app_path.casefold(), set())
        if not key and len(candidates) == 1:
            key = next(iter(candidates))
        if key:
            sources = catalog.entries[key]["sources"]
            if "registered-app" not in sources:
                sources.append("registered-app")
            continue
        file = usable_file(raw_target, _SHORTCUT_TARGETS) or usable_file(app_path, _SHORTCUT_TARGETS)
        if file:
            catalog.add(name, str(file), "registered-app", arguments)
        elif not ntpath.isabs(app_path) and (not raw_target or raw_target.startswith(("::", "shell:"))):
            # AppsFolder also lists ordinary document and URL shortcuts under opaque IDs.
            # Only fall back to an ID for an app without a filesystem launch target.
            catalog.add(name, app_path, "registered-app", app_id=True)

    progress("app-path", len(catalog.entries))
    for value in _registry_paths(cancel, lambda reason: report("app-path", reason)):
        file = usable_file(value, {".exe", ".com"})
        if file:
            catalog.add(file.stem, str(file), "app-path")

    selected: set[Path] = set()
    for raw in roots:
        _check(cancel)
        try:
            selected.add(Path(validate_root(raw)))
        except ValueError:
            report("directory", "目录不可用，请检查扫描位置")
    for root in sorted(selected):
        if any(parent in selected for parent in root.parents):
            continue
        progress("directory", len(catalog.entries))
        for path in _walk(root, {".exe", ".com"}, cancel, lambda reason: report("directory", reason)):
            catalog.add(path.stem, str(path), "directory")
            if len(catalog.entries) % 128 == 0:
                progress("directory", len(catalog.entries))
    _check(cancel)
    messages = [f"{_LABELS[source]}：{reason}（{count} 项）。" for (source, reason), count in sorted(warnings.items())]
    if not catalog.entries and messages:
        raise RuntimeError("扫描未取得程序。 " + " ".join(messages))
    return sorted(catalog.entries.values(), key=lambda item: (item["name"].casefold(), item["id"])), messages
