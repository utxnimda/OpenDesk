"""UE operations whose executable, target and argument boundaries are fixed by the worker."""

import ipaddress
import os
import re
from pathlib import Path


CONFIGS = {"Development", "Test", "Shipping", "DebugGame"}
EXTRA_FLAGS = {"-nosplash", "-nosound", "-novsync", "-nosteam", "-dx11", "-dx12",
               "-d3d11", "-d3d12", "-vulkan", "-nullrhi", "-unattended", "-stdout",
               "-fullstdoutlogoutput", "-noscreenmessages", "-nomovieplayer", "-skipmovies"}
_FIELDS = {"map", "address", "port", "windowed", "width", "height", "log", "extra", "configuration"}


def normalize_preset(options: dict) -> dict:
    if not isinstance(options, dict) or set(options) - _FIELDS:
        raise ValueError("预设包含不支持的字段。")
    result = {}
    for field, value in options.items():
        if field in {"port", "width", "height"}:
            limit = 65535 if field == "port" else 16384
            if type(value) is not int or not 1 <= value <= limit:
                raise ValueError(f"{field} 需要是 1–{limit} 的整数。")
        elif field in {"log", "windowed"}:
            if type(value) is not bool:
                raise ValueError("窗口与日志开关需要布尔值。")
        elif field == "configuration":
            if not isinstance(value, str) or value not in CONFIGS:
                raise ValueError("不支持的构建配置。")
        elif field == "map":
            if not isinstance(value, str) or len(value) > 240 or not re.fullmatch(r"(?:/[\w]+)+|[\w]+", value):
                raise ValueError("地图应填写地图名或 /Game/Maps/地图名。")
        elif field == "address":
            if not isinstance(value, str) or len(value) > 253:
                raise ValueError("连接地址无效。")
            try:
                addr = ipaddress.ip_address(value.strip("[]"))
                value = f"[{addr}]" if addr.version == 6 else str(addr)
            except ValueError:
                if not all(re.fullmatch(r"[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?", label)
                           for label in value.split(".")):
                    raise ValueError("连接地址应为 IP 或主机名，端口请单独填写。") from None
        elif field == "extra":
            if not isinstance(value, list) or len(value) > 20:
                raise ValueError("附加参数最多 20 项，每行一项。")
            if any(not isinstance(arg, str) or arg.lower() not in EXTRA_FLAGS for arg in value):
                raise ValueError("支持的额外参数：" + "、".join(sorted(EXTRA_FLAGS)))
            value = list(dict.fromkeys(value))
        result[field] = value
    if result.get("map") and result.get("address"):
        raise ValueError("地图和连接地址均为 UE 的启动 URL，请选择其中一项。")
    return result


def _file(path: Path, base: Path) -> Path:
    resolved = path.resolve()
    if not resolved.is_relative_to(base.resolve()) or not resolved.is_file():
        raise ValueError(f"缺少必要文件或文件超出目录：{path}")
    return resolved


def _echo(project):
    descriptor = Path(project["path"])
    return (descriptor.stem == "SEFVGame" and
            (descriptor.parent / "Plugins/SEFVFamily/SEFVEngine").is_dir() and
            (descriptor.parent / "Script").is_dir())


def build_configurations(project, kind):
    if kind == "editor":
        return ["Development", "DebugGame"]
    if _echo(project):
        return ["Test"] if kind == "server" else ["Development", "DebugGame", "Test"]
    return ["Development", "DebugGame", "Test", "Shipping"]


def launch_command(project: dict, target: dict, options: dict) -> tuple[Path, list[str], Path]:
    if target["platform"] != "Win64" or not target["runnable"]:
        raise ValueError("当前系统不能直接运行这个目标。")
    engine = Path(project["engineRoot"])
    root = Path(target["root"])
    editor = target["kind"] == "editor"
    entry = Path(target["executable"])
    if not entry.is_absolute() or entry.suffix.lower() != ".exe":
        raise ValueError("启动入口必须是已检测到的 Windows 可执行文件。")
    exe = _file(entry, engine if editor else root)
    if editor and exe != (engine / "Binaries/Win64/UnrealEditor.exe").resolve():
        raise ValueError("Editor 启动入口不匹配。")
    if not editor:
        name = re.escape(target["targetName"])
        if exe.parent == (root / project["name"] / "Binaries/Win64").resolve():
            generic = "UnrealServer" if target["kind"] == "server" else "Unreal(?:Game|Client)"
            name = f"(?:{name}|{generic})"
        if not re.fullmatch(name + r"(?:-Win64-(?:Development|DebugGame|Test|Shipping|Debug))?\.exe",
                            exe.name, re.I):
            raise ValueError("包体启动入口与已登记目标不匹配。")
    args = []
    if editor:
        descriptor = Path(project["path"])
        if not descriptor.is_absolute() or not descriptor.is_file() or descriptor.suffix.lower() != ".uproject":
            raise ValueError("工程文件已移动或删除。")
        args.append(str(descriptor))
        if _echo(project):
            args.append("-WithPluginTags=EnableAll")
        if options.get("configuration", target.get("configuration")) == "DebugGame":
            args.append("-debug")
    if options.get("address"):
        if target["kind"] == "server":
            raise ValueError("连接地址适用于客户端或 Editor。")
        if editor:
            args.append("-game")
        args.append(options["address"] + (f":{options['port']}" if "port" in options else ""))
    elif options.get("map"):
        args.append(options["map"])
    if "port" in options and "address" not in options:
        args.append(f"-port={options['port']}")
    for field, flag in (("windowed", "-windowed"), ("log", "-log")):
        if options.get(field):
            args.append(flag)
    for field, flag in (("width", "-ResX"), ("height", "-ResY")):
        if field in options:
            args.append(f"{flag}={options[field]}")
    args.extend(options.get("extra", []))
    return exe, args, exe.parent if editor else root


def build_recipe(project: dict, target: dict, options: dict, archive: Path):
    project_file = Path(project["path"])
    engine = Path(project["engineRoot"])
    if not project_file.is_file() or not engine.is_absolute() or not engine.is_dir():
        raise ValueError("请先指定有效的 UE 工程与引擎。")
    role, platform = target["kind"], target["platform"]
    if role not in {"editor", "client", "server"} or platform not in {"Win64", "Linux"}:
        raise ValueError("当前配方不支持目标平台或类型。")
    config = options.get("configuration") or target.get("configuration")
    allowed = build_configurations(project, role)
    if not config or config == "Unknown":
        config = allowed[0]
    if config not in allowed:
        raise ValueError(f"此工程的 {role} 构建支持：{'、'.join(allowed)}。请选择支持的配置。")
    name = target.get("targetName") or project["buildTargets"][role]
    if not re.fullmatch(r"\w+", name, re.ASCII):
        raise ValueError("工程缺少可构建的 Target。")
    rules = project.get("targetRules", {})
    if role == "editor":
        if config not in {"Development", "DebugGame"} or platform != "Win64":
            raise ValueError("本机 Editor 支持 Win64 Development 或 DebugGame。")
        tool = "UnrealBuildTool"
        editor_name = name if rules.get("Editor") else "UnrealEditor"
        args = [editor_name, "Win64", config, f"-Project={project_file}", "-WaitMutex"]
    else:
        tool = "AutomationTool"
        args = [f"-ScriptsForProject={project_file}", "BuildCookRun", "-nop4", "-utf8output",
                "-NoCompile", "-build", "-cook", "-stage", "-archive", "-package", "-unattended",
                f"-project={project_file}", f"-platform={platform}", f"-archivedirectory={archive}",
                f"-stagingdirectory={archive.parent / 'stage'}"]
        if rules.get("Game") or rules.get("Client") or role == "server":
            args.append(f"-target={name}")
        if role == "server":
            args.extend(["-server", "-noclient", f"-serverplatform={platform}", f"-serverconfig={config}"])
        else:
            args.append(f"-clientconfig={config}")
            if name in rules.get("Client", []):
                args.append("-client")
    env = dict(os.environ)
    echo = _echo(project) and role != "editor"
    post = None
    if echo and config == "Test" and platform == "Win64":
        cmd_editor = _file(engine / "Binaries/Win64/UnrealEditor-Cmd.exe", engine)
        args += ["-nopak", "-nocompileeditor", f"-unrealexe={cmd_editor}", "-buildmachine", "-NoCodeSign"]
        if role == "client":
            args += ["-prereqs", "-map=/Game/Levels/Develop/DebugDS/Startup_Dev"]
            env.setdefault("BK_DIST_UE4_MAX_JOBS", "16")
        else:
            script = _file(project_file.parent / "Script/stage_ds_mapdata.py", project_file.parent)
            python = _file(engine / "Binaries/ThirdParty/Python3/Win64/python.exe", engine)
            post = [str(python), str(script), "--dest", str(archive)]
    elif echo and role == "client" and config in {"Development", "DebugGame"} and platform == "Win64":
        editor_name = "UnrealEditor-Cmd.exe" if config == "Development" else "UnrealEditor-Win64-DebugGame-Cmd.exe"
        cmd_editor = _file(engine / "Binaries/Win64" / editor_name, engine)
        args += ["-nocompileeditor", f"-unrealexe={cmd_editor}", "-prereqs", "-manifests", "-buildmachine", "-NoCodeSign"]
    elif echo:
        raise ValueError("此工程的 Win64 客户端支持 Development、DebugGame、Test，Win64 服务端支持 Test。"
                         "当前目标或配置没有已核对的项目配方。")
    elif role != "editor":
        args.append("-pak")

    # Use the same managed tools as Build.bat/RunUAT.bat without passing paths through cmd.exe.
    folder = engine / "Binaries/DotNET" / tool
    dll = _file(folder / (tool + ".dll"), engine)
    runtimes = engine / "Binaries/ThirdParty/DotNet"
    versions = []
    if runtimes.is_dir():
        for child in runtimes.iterdir():
            if re.fullmatch(r"\d+(?:\.\d+)*", child.name) and (child / "win-x64/dotnet.exe").is_file():
                versions.append((tuple(map(int, child.name.split("."))), child / "win-x64/dotnet.exe"))
    if versions:
        dotnet = _file(max(versions)[1], engine)
        env.update(DOTNET_ROOT=str(dotnet.parent), DOTNET_MULTILEVEL_LOOKUP="0", DOTNET_ROLL_FORWARD="LatestMajor",
                   PATH=str(dotnet.parent) + os.pathsep + env.get("PATH", ""))
        cmd = [str(dotnet), str(dll), *args]
    else:
        cmd = [str(_file(folder / (tool + ".exe"), engine)), *args]
    return cmd, folder, env, post, config


def pre_steps(project, target, config, build_cmd):
    if not (_echo(project) and target["kind"] == "client" and config in {"Development", "DebugGame"}):
        return []
    engine = Path(project["engineRoot"])
    descriptor = Path(project["path"])
    graph = _file(descriptor.parent / "Plugins/SEFVFamily/SEFVEngine/Tools/devops_scripts/SEFVBuildEditorAndTools.xml",
                  descriptor.parent)
    editor = next(arg.split("=", 1)[1] for arg in build_cmd if arg.startswith("-unrealexe="))
    runner = build_cmd[:build_cmd.index(f"-ScriptsForProject={descriptor}")]
    graph_cmd = [*runner, "BuildGraph", f"-Script={graph}", "-Target=Default Agent",
                 "-set:EditorTarget=SEFVGameEditor", f"-set:UProjectPath={descriptor}", "-unattended"]
    commandlets = [(label, [editor, str(descriptor), "-run=" + name, "-unattended", "-utf8output",
                             "-WithPluginTags=EnableAll", "-log"])
                   for label, name in (("正在导出 Action 依赖。", "ActionEditor.ActionEditor"),
                                       ("正在导出代码引用。", "SEFVEditor.CodeRefCollection"))]
    sdk = [*runner, f"-ScriptsForProject={descriptor}", "Turnkey", "-command=VerifySdk",
           "-platform=Win64", f"-project={descriptor}", "-unattended"]
    return [("正在构建工程 Editor 与工具。", graph_cmd), *commandlets, ("正在验证现有 Win64 SDK。", sdk)]
