# OpenDesk

**本地开发版 0.27.0** 新增可选游戏风格「星图远征」。在「设置 → 风格与配色」选择并保存，即可使用带探测器和轨道星图的工作台。需要深色效果时可点「使用建议配色」搭配石墨夜。既有工作台风格和独立作品管理器 0.3.4 可继续使用。

在「设置 → 通用 AI」配置 Cursor ACP、Codex ACP 或兼容 API。虚拟伙伴 0.12.1 可使用通用连接，读取你指定的 B 站视频简介，并带着这条来源聊天。AI 工作台 0.6.1 提供独立聊天入口。在「功能管理 → 导入 .ndpkg」分别导入所需的页签，选择「使用此版本」并启用。最近公开的宿主为 0.24.0。[伙伴使用说明](docs/virtual-partner.md) · [通用 AI](docs/shared-ai.md) · [已发布下载](docs/downloads.md)

OpenDesk 是独立的本地桌面工作台，应用标识为 `net.nimda.opendesk`，使用 OpenDesk 名称、构建产物和独立数据目录。本仓库从经过检查的源码快照建立全新 Git 历史，不导入旧提交、标签或生成产物。既有版本历史和验证记录保留原始名称、路径及历史含义，不能代替当前 OpenDesk 的构建与运行验证。







[![Check](https://github.com/utxnimda/OpenDesk/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/utxnimda/OpenDesk/actions/workflows/check.yml)

面向 Windows 的本地桌面工具台，用于挂载和开发独立功能。基于 **Tauri 2 + Vue 3 / TypeScript + Python worker**，通用框架管理窗口、设置和后台通信，业务模块各自负责界面与逻辑。

**当前正式宿主 [v0.24.0](https://github.com/utxnimda/OpenDesk/releases/tag/v0.24.0)**（2026-12-03） · [下载索引](docs/downloads.md) · [更新记录](CHANGELOG.md) · [页签包](docs/module-packages.md) · [版本维护](docs/versioning.md) · [发布手册](docs/releasing.md)

## 正式页签与本地开发测试

**程序索引 0.4.2** 可以在 OpenDesk 里查找和启动 Windows 应用。下载页签包，在「功能管理」导入 `program-index-0.4.2.ndpkg`，选择「使用此版本」并启用。打开「程序索引」后点击「扫描程序」或「刷新索引」。可以按应用名、版本号、快捷方式名或路径搜索，也可按分类和来源筛选。[下载程序索引 0.4.2](https://github.com/utxnimda/OpenDesk/releases/tag/modules/program-index/v0.4.2)

默认以网格展示应用，也可以切换到「紧凑列表」或「分栏」。选择一个应用，在同一个面板先选「版本 / 安装位置」，再选「启动入口」，点「启动」即可按选定入口请求 Windows 打开程序。不同位置安装的相同版本可用完整路径区分；选择快捷方式会保留它自己的参数和起始目录。启动时会再次核对已识别的版本；如果应用已在原位置升级，页面会提示刷新并重新选择。扫描会用程序文件中的产品、发行方、可执行文件标识等信息识别同一应用，也支持通过目录或文件名中的明确版本号识别并排安装。识别依据不足的程序继续单列。

默认扫描 Windows 应用列表、开始菜单、桌面、App Paths、登记的安装位置和常用安装、便携软件目录。在「扫描范围」还可添加指定目录或全部本机固定磁盘，保存后刷新。目录扫描发现 `.exe`、`.com` 和可启动的 `.lnk`，跳过可识别的源码工程、工作区、依赖和构建缓存、重解析点及无权读取的位置。程序图标取自 Windows Shell 并在本地缓存，卸载程序自动单独分类。可为选中的安装位置自定义分类。索引、图标和分类保存在页签本地数据目录，沿用 `dataSchema: 1`。从旧版升级后可直接浏览已有条目，首次刷新会补齐版本和入口并合并同一应用。使用 `npm run build:module -- program-index` 构建独立包。

本地开发页签 **UE 启动器 0.1.0** 可按 P4 工作区或手动添加的 `.uproject` 启动 Editor、客户端或服务端，保存参数预设，并排队或并行构建 Win64 包。用 `npm run build:module -- ue-launcher` 构建后在「功能管理」导入。本页签独立打包，详细操作和适用范围见 [UE 启动器](plugins/ue-launcher/README.md)。

OpenDesk 0.23.0 支持包内独立应用入口。在 DSH 0.5.2 顶栏点击「独立运行」可打开顶层窗口，退出 OpenDesk 后仍可继续使用。两个入口复用会话、插件和模型配置，通过数据锁交接写入权限。关闭独立窗口后可返回页签。[DSH 说明](docs/deepseek-harness.md)

OpenDesk 支持「数据简报」风格，位于「设置 → 风格与配色」，采用暖灰纸面、黑色标签、橙色强调与细线表格。页签按共享外观契约选择支持的布局。

OpenDesk 0.20.1 为主视图页签提供可选的桌宠头像接口，虚拟伙伴可从已登记角色的动作中选择一帧作头像。[页签包契约](docs/module-packages.md)

页签前端是独立构建的 HTML/JS/CSS，后台是每包自己的 worker 和依赖。切换版本同时更换对应前后端，不重编译宿主；其他页签的运行实例保持独立。禁用保留所选版本和数据。首版数据 schema 必须精确兼容，不执行自动迁移、回退或删除数据。

正式版 **0.17.0** 延续 0.16.0 的 [本地 Web 应用接入](docs/module-web-apps.md)，并支持工程内统一管理状态、外部结构插件的统一构建。作品管理器 **0.3.1** 已纳入本仓库源码，保留原应用界面、嵌入与完整弹出窗口；真实数据在 Git 忽略的独立 SVN 工作副本中。宿主在停用、切换版本和退出前等待已开始的操作结束，旧 `hostApi: 1` 继续兼容。App 与作品管理器均已从干净源码构建并公开发布，10 个远端附件已逐项下载核对；实际验证和限制见[验证记录](docs/verification.md)。

## 作品管理器与统一工程

原 Nimda 的当前代码位于 [`plugins/media-manager`](plugins/media-manager/README.md)，稳定模块 ID 继续使用 `nimda-workspace`，避免改名丢失旧设置。代码、测试、空配置模板和发布元数据由 OpenDesk Git 管理；SVN 数据在 OpenDesc 下按插件分目录，作品管理器使用 OpenDesc/media-manager；`workspaces/media-manager` 的真实资料与配置由独立 SVN 工作副本管理，凭据、日志和缓存不提交。

统一工程入口是实际检出的 OpenDesk 根目录，本机快捷方式按该路径创建，不把某台机器的盘符作为公开约定。双击根目录 `OpenDesk.lnk` 启动工具台，`plugins/media-manager/作品管理器.lnk` 启动独立窗口；两者连接同一个工作区，单实例锁避免同时写入。宿主放在 `run/OpenDesk`，其 `opendesk.portable.json` 指向 `../../runtime`；导入的插件运行包、版本选择和设置集中到 `runtime`。公开产物仍输出到 `dist`，不能含此本机标记、运行状态或私人资料。WebView2 缓存沿用系统目录。目录与迁移边界见[统一工程说明](docs/media-manager.md)。

```powershell
# 在 OpenDesk 根目录构建独立插件；依赖初始化见插件 README
npm run build:module -- media-manager
# 原应用的独立启动入口，默认连接工程下的 SVN 工作区
& ./plugins/media-manager/scripts/run-desktop.ps1
```

模块测试台的本地测试包由 `npm run build:module-fixtures` 生成，不属于公开下载清单：

| 包 | 用途 |
|---|---|
| `dist/module-fixtures/test-lab-1.0.7.ndpkg` | 测试台当前源码 baseline，由 smoke 在独立测试根显式导入 |
| `dist/module-fixtures/test-lab-1.1.0.ndpkg` | 导入后将测试台从 1.0.7 切到 1.1.0，再切回；对照前端版本与后台 echo |
| `dist/module-fixtures/test-lab-2.0.0-incompatible.ndpkg` | host API 不兼容，应保留原件并拒绝，不影响当前测试台 |
| `dist/module-fixtures/test-extra-1.0.0.ndpkg` | 导入全新页签，再选择版本并启用 |
| `dist/module-fixtures/test-lab-1.2.0-ui-failure.ndpkg` | 合法纯前端包故意不发送SDK hello；应超时、记录错误并恢复此前可用版本 |

上述五个包仅用于本机开发验证，不上传为 App 附件或独立 Release。`test-lab` 源码属于本仓库开发测试代码，可随源码保留；这不表示其产物有公开分发资格。正常用户升级不会卸载或覆盖先前自行导入的测试台及其他包，仍保留个人版本选择。

应用内的「版本与更新」保留宿主和功能历史，可按功能筛选更新；历史记录不代表该功能目前仍可安装。

## 功能与版本

宿主/core 版本历史由 [config/version.json](config/version.json) 维护。下表保留历史能力分类；可安装页签的实际版本以其不可变包清单与本机选择为准，不能从子功能版本推断当前运行的包。

| 稳定功能 ID | 功能 | 当前功能版本 | 最近更新所属应用版本 |
|---|---|---|---|
| `core.workbench` | 九种界面风格、独立配色与外观保存，新增「星图远征」 | 0.11.0 | 0.27.0 |
| `core.shared-ai` | 共享 API 与本地 ACP 连接、凭据和流式文本推理 | 0.1.0 | 0.25.0 |
| `core.versioning` | 版本与更新追踪 | 0.1.1 | 0.2.1 |
| `core.module-packages` | 独立页签、Web 应用、模块第二视图、经授权的只读工具调用与桌宠头像帧 | 0.12.0 | 0.24.0 |
| `core.personalization` | 已移除：背景图片、材质与氛围调节；保留历史 ID | 0.2.0 | 0.9.0 |
| `core.companion` | 双模式宠物、共享菜单面板、受控独立菜单窗口与即时角色选择 | 0.6.0 | 0.15.0 |

宿主与页签分别追溯 Git。拟发布页签使用 `modules/<模块ID>/v<版本>` 标签；当前本地构建包含未提交修改时，会明确记录 dirty 状态。构建脚本不自动创建标签、提交、推送或发布包；版本库操作遵循当次用户授权。


## 界面风格与配色

设置包括风格与配色、宠物陪伴、通用 AI 和窗口行为等类别。「风格与配色」提供九种界面风格。`uiStyle` 与配色 `theme` 独立保存，可以给同一款风格搭配不同配色。「使用建议配色」是独立操作。默认使用简洁布局与跟随系统配色，宠物关闭。旧 schema 1 设置可继续读取，旧 `background` / `effects` 仅兼容忽略，不恢复背景或氛围。

| 界面风格 | 布局方向 |
|---|---|
| 简洁 `simple` | 保留原有侧栏、欢迎区和清楚的内容分区 |
| Codex `codex` | 参考专注工作区的留白、轻量侧栏与低边界列表 |
| Cursor `cursor` | 参考 Cursor IDE 的活动栏、工作区标签和紧凑状态栏 |
| 现代 Web `web` | 悬浮侧栏、功能卡片和宽阔内容画布 |
| 二次元 `anime` | 顶部导航、柔彩静态装饰和圆润面板 |
| 深海透明 `glass` | 深蓝黑半透明、青色细边、低圆角紧凑分区与顶部标签栏，建议搭配深色 |
| 薄荷奶油 `mint` | 浅粉与薄荷静态柔色渐变、深青文字、大圆角卡片、中心内容列与轻导航，建议搭配浅色 |
| 数据简报 `report` | 横向导航、暖灰纸面和细线表格，建议搭配暖砂岩 |
| 星图远征 `expedition` | 以探测器和轨道航线构成游戏导航台，建议搭配石墨夜 |

风格只改变呈现方式；工具入口、模块名称、所选版本与环境状态都来自实际数据，不增加 AI 对话、任务队列或代码编辑能力。桌面设置中选择风格或配色会即时预览，点击「保存设置」后只持久化配色、风格和关闭到托盘偏好；离开设置页会恢复尚未保存的外观预览。角色选择独立即时生效，宠物菜单变更不会被尚未保存的外观草稿覆盖。浏览器仅支持当前会话预览，不读取或写入桌面配置，刷新后不保留预览。

「风格与配色 → 配色」继续提供浅色、深色、跟随系统及以下配色，通过微缩界面卡片比较：

| 外观 | 配色方向 |
|---|---|
| 樱花浅色 `sakura` | 以近白面板和克制的粉色底衬区分层级，低饱和莓粉用于选中与主要操作 |
| 海盐蓝 `ocean` | 清浅蓝灰背景与蓝色强调，适合日常工具工作区 |
| 松石绿 `forest` | 柔和绿灰背景与青绿色强调，保持长时间阅读的平静感 |
| 暖砂岩 `sand` | 暖米灰背景与棕金色强调，减少冷白界面的生硬感 |
| 石墨夜 `graphite` | 中性深灰层级与清晰强调色，提供低亮度的深色方案 |

樱花配色最初参考 [NimdaClaw sakura](https://github.com/utxnimda/NimdaClaw/blob/76f4599d176502caaa1b9189c354e8c3e207f0ef/apps/framework/frontend/styles/app.css#L570-L639)，此版按 OpenDesk 的页面层级与控件进一步调整。

具体复审结论、颜色职责和扩展规则见 [外观与配色](docs/appearance.md)。

薄荷奶油保留其他配色选择，深色和石墨夜沿用各自的语义颜色；浅色最接近参考方向。风格选择器随可用宽度自动换列。薄荷奶油的柔色背景由静态 CSS 绘制；星图远征的探测器插图随宿主提供，可离线显示。

打开功能后，模块外层固定占据主内容区的剩余空间，宿主不再叠加重复的卡片边框与模块标题；内容滚动由 iframe 内的页面负责。宿主不读取或测量 iframe 的业务 DOM 来调整高度，模块保留自己的布局与滚动责任。

## 宠物陪伴与旧设置兼容

已有两只用户视频角色的默认素材保持不变：阿宝（`traveler-01`）保留完整站立—跑步—站立节奏，使用 768×768、97 帧、24 FPS、约 4.041667 秒的 APNG；阿沐（`amu-01`）的骑行循环使用全身视频 (3) 的连续源帧 51–130（含两端），80 帧、24 FPS、约 3.333333 秒。两只各自的 `loop.png` 与 `still.png` 不因追加动作而替换。

处理仅使用原视频完整帧的透明化、固定画布和格式转换，没有 AI 重画、插帧或变速。阿沐短循环是当前可逆的默认装配选择，不宣称数学上无缝；完整 145 帧、24 FPS、约 6.041667 秒的动作另存于本机 `dist/companion-assets/amu-01/full-cycle.png`，不作为运行时重复资源打包。近景视频 (2) 已弃用，仅全身视频 (3) 用于阿沐。来源、摘要与本地制作范围见 [阿宝来源](apps/features/companion/assets/traveler-01/SOURCES.md)、[阿沐来源](apps/features/companion/assets/amu-01/SOURCES.md) 及 [宠物资源说明](docs/companion-assets.md)。原视频不进入 Git、源码包或安装器。既有两只默认素材曾按用户 2026-10-22 请求随 0.12.0 交付；用户随后于 2026-10-23 要求提交当前代码及相关资源，新思考动作的处理后素材纳入审阅后的提交；同日用户进一步授权执行本次发布流程，远端推送与发布结果分别记录。原素材与新动作均不附加未提供的第三方许可证，历史发布状态见下载索引。

设置中的「宠物陪伴」只保留角色卡与「不启用宠物」；桌面点击后立即保存，再次点击当前角色可召回已收起的宠物。显示位置、动作、大小、置顶和播放由宠物自己的右键菜单调整；托盘「显示宠物」也可召回。浏览器中的角色选择和菜单只预览应用内模式，不写入桌面设置，也不提供桌面悬浮或系统托盘。

右键菜单提供暂停/继续动画、桌面悬浮/应用内陪伴、实际已有素材的动作模式、96/128/160/200/256 px 大小、桌面模式的始终置顶、暂时收起和打开 OpenDesk。0.15.0 使用统一 Vue 菜单面板：角色头像、分组、分段位置选择、动作与大小按钮、置顶开关及底部操作。桌面通过 App 拥有的独立透明 `companion-menu` 窗口承载面板，基准 320×480 并受屏幕可用区域约束，避免被小型宠物窗口裁切；应用内使用同一面板，浏览器仅作本地预览。失焦或 Escape 关闭菜单，代次校验拒绝已经失效菜单的迟到写入。0.14.0 使用系统原生菜单的结果保留为历史，不代表当前面板已经验收。

选择动作模式后持续循环，阿沐思考模式在视频 `ended` 后重新播放；主点击触发的思考仍只播放一次，结束后返回当前所选模式。`animated` 是唯一持久化播放开关，旧设置缺少 `actionMode` 时按 `idle` 读取。菜单权限限定为读取宠物上下文、受控单字段偏好更新、隐藏宠物、打开主界面和关闭自身，不授予任意 shell、业务调用或完整设置写入。

通用组件通过组合层注入角色，仍支持应用内拖动和同进程透明桌面窗口；应用内位置只在当前会话保留，退出 App 时桌面窗口一并退出。暂时收起不关闭 App 或停用角色，主窗口收起到托盘后桌面宠物可继续显示。空目录或模型不存在时保留显示守卫，不自动选择替代角色。透明窗口仍有矩形命中区域，不承诺按角色像素穿透。

当前已移除「背景与氛围」整项，包括图片导入、背景显示、粒子及氛围调节。旧配置中的 `personalization.background` / `effects` 仅兼容忽略；以前导入的图片保留在原目录，当前版本不读取也不删除。`--import-wallpaper` 明确拒绝，不再提供导入入口。0.8.0 的旧能力与验证仍保留为历史记录。

阿沐的“托腮思考”（`thinking`）来自用户视频 (4)。0.13.0 保留整幅房间的实现已按反馈修正：0.13.1 保留阿沐、显示器、键盘及桌椅等真实前景，将墙面、天花板和物体间房间空隙透明化；保持原半身构图，不补身体。

正式运行时资源为 14,061,447 字节的 alpha VP9 `thinking.webm`，768×768、145 帧、24 FPS；源时长为 145/24 秒，WebM 容器显示 6.042 秒。透明 APNG 母版单独导出，不进入运行时。前景颜色来自原视频采样，首帧生成 alpha 仅作轮廓辅助参考，不重画角色；VP9/YUV420 颜色转换可能产生色差，不能称为 RGBA 逐像素无损。

视频在加载就绪后播放，以 `ended` 判断结束，重触发从头播放；暂停、隐藏、减少动效及模型切换清理当前播放。0.15.0 调整风格与菜单呈现，已有素材及摘要不变。0.13.1 的正式 WebM 曾在可见 Chrome 黑/白/棋盘底检查透明、完整播放和重播，并完成 Tauri/NSIS 构建、原生核心 smoke 与保留既有偏好的正常启动；这些历史结果不代替 0.15.0 的完整验收，也不证明当前菜单窗口或新动作的原生视觉已经检查。本轮 0.15.0 正式构建完成 302 项自动化测试（255 项工程测试 + 47 项 Rust 测试）、核心/模块/两只宠物的原生 smoke，并已发布且下载核对全部 10 个远端附件。CI、原生人工交互及安装/卸载等证据边界分别见 [验证记录](docs/verification.md)，不以发布成功代替未执行的检查。

## 桌面基础

- 九种界面风格、独立配色设置、真实功能入口与宿主运行诊断。
- 既有静态风格保留并新增薄荷奶油；两只宠物素材不变，独立菜单面板已随 0.15.0 发布。
- 显式模块声明、校验、导航和页面懒加载；框架不导入具体业务模块。
- Rust 宿主统一设置读写；格式带版本，暂存后替换，损坏/未来格式不被默认设置覆盖。
- Python worker 按需启动；stdio v1 握手、有限方法路由、超时、错误与退出。
- Windows Job Object 仅管理宿主拥有的 worker。正常业务校验失败不会销毁健康进程。
- 单实例唤起、托盘、关闭时隐藏到托盘（可配置）、Ctrl+Shift+Space 唤起（冲突会写日志）。
- 开发示例默认关闭，并从生产前端构建排除。
- 本地日志只记录诊断字段；没有遥测、后台 AI 请求或自动联网安装插件。

主界面空白区域不显示浏览器默认右键菜单；输入框、可编辑区域和选中文字仍保留标准菜单。宠物显示自己的菜单，模块 iframe 的内部菜单保持各模块原有行为；此规则不影响系统或其他应用。

这些是实现范围；类型检查、构建、桌面运行与安装测试分别记录在 [验证记录](docs/verification.md)。第三方插件市场、持久任务引擎、本地 HTTP API 和自动更新不在当前实现范围。

## 从源码启动

目标平台为 **Windows x64**。需要 Node 22.12+、Python 3.11+、Rust 工具链、Visual Studio C++ / Windows SDK 和 WebView2 Runtime。

Rust 版本由 `rust-toolchain.toml` 固定。若本项目存在 `.tools/cargo/bin`，启动脚本只对当前子进程启用对应工具链，不修改全局 PATH；没有该目录时使用正常安装的 Cargo。

```powershell
git clone https://github.com/utxnimda/OpenDesk.git
cd OpenDesk
npm ci
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r packaging/requirements-build.txt
$env:OPENDESK_PYTHON = (Resolve-Path .\.venv\Scripts\python.exe).Path
npm run build:worker
npm run build:modules
npm run dev
```

上面的环境变量只影响当前终端。也可在忽略入库的 `.local/dev.json` 中保存本机 Python 路径；以下仅为路径示例：

```json
{
  "python": "C:\\Dev\\OpenDesk\\.venv\\Scripts\\python.exe"
}
```

通用 Python worker 仅使用标准库；共享图像处理工具使用锁定的 Pillow。依赖见 [requirements-runtime.txt](packaging/requirements-runtime.txt)，构建依赖文件包含它。

实际机器路径只保存在本机配置。诊断工具可检查工具链：

```powershell
npm run doctor
```

## 启动与检查

从项目根执行；也可双击 `scripts/run.cmd`：

```powershell
npm run dev
```

| 命令 | 用途 |
|---|---|
| `npm run dev:web` | 127.0.0.1:1420 浏览器预览，明确不提供桌面能力 |
| `npm run build:modules` | 仅按分发清单构建 App 随附页签与默认清单，当前为空随附清单 |
| `npm run build:module-fixtures` | 构建本地测试台 baseline 及四个变体，均不公开分发 |
| `npm run build:module -- program-index` | 按当前 manifest 独立构建程序索引页签 |
| `npm run release:stage -- app` | 校验干净提交与构建清单，本地整理 App 发布附件 |
| `npm run release:stage -- module program-index` | 本地整理程序索引的独立版本发布附件 |
| `npm run check` | 宿主与内置页签的版本、类型、公开插件集成边界及自动化测试 |
| `npm run test:media-manager` | 使用独立锁定环境运行作品管理器及其 OpenDesk 适配器回归 |
| `npm run check:all` | 串行执行 `check` 与作品管理器完整回归；需先准备两套 Python 环境 |
| `npm run version:check` | 检查版本历史、各构建版本与生成的 CHANGELOG 一致 |
| `npm run version:prepare -- --file .local/next-release.json` | 校验并加入一次更新草稿，同步派生文件 |
| `npm run version:sync` | 从版本清单同步构建版本并生成 CHANGELOG |
| `npm run version:tags` | 打印当前应用及本次变更功能的 Git 标签，不创建或推送标签 |
| `npm run desktop:check` | Rust 静态编译检查 |
| `npm run desktop:test` | Rust 测试 |
| `npm run build` | 前端、worker、Tauri、NSIS和便携目录，并记录 `dist/app-build.json` 构建清单 |

发布包的真实桌面链路检查可运行 `.\scripts\smoke.ps1`。它使用独立的框架测试数据目录，从其他工作目录启动 EXE，验证 WebView、IPC、设置读写与打包 worker 启停，并在完成后退出。

模块导入与版本切换检查使用 `.\scripts\module-smoke.ps1`，默认读取 `dist/OpenDesk/OpenDesk.exe` 与 `dist/module-fixtures`；可显式指定 `-Executable` / `-Fixtures`。先运行 `npm run build:module-fixtures` 准备五个本地测试包。smoke 在独立数据根按 fixture 索引导入测试台 baseline，再进行版本切换，不要求正式 App 随附测试台。报告、退出码及无遗留测试 worker 分别核对；超时只停止本次测试宿主。源码入口存在不代表已经验证通过。

正常使用时从资源管理器双击便携目录中的 `OpenDesk.exe`。`--enable-companion` 可保存启用桌面宠物模式，使用前需从托盘退出已有实例；该参数只使用已经装配的角色，不导入或生成资源。单实例回调只唤起旧窗口，不处理第二次启动参数，即使显式设置 `OPENDESK_DATA_DIR`，普通启动也不会绕过单实例。已移除的 `--import-wallpaper` 参数会被拒绝。

开发排障时，Codex 等 MSIX 打包宿主派生的进程可能受到文件系统重定向影响，导致模块实际路径与受校验路径不同。普通使用按资源管理器双击启动；若只在开发宿主内出现路径校验失败，应核对启动环境和规范化路径，保留模块 canonical 路径校验，不以放宽校验作为启动修复。

三种检查模式 `--smoke-test`、`--module-smoke`、`--companion-smoke` 必须显式提供绝对路径的 `OPENDESK_DATA_DIR`，才会跳过单实例并允许与用户实例并存。调用方应选择不同于正常用户数据的独立测试目录；仅要求绝对路径不等于自动识别和隔离所有数据。变量缺失、空值、相对路径，或重复/混用 smoke 模式时，启动阶段以退出码 2 拒绝，不回退到默认用户目录。现有核心和模块 smoke 脚本会自行创建并传入绝对测试目录。

`--companion-smoke` 使用独立测试根，检查设置往返、所选角色图片就绪与窗口显示/隐藏/重新显示，写入 `companion-smoke-result.json` 后退出。无资源或所选模型不存在时不能以其他形象冒充验证通过。smoke 只约束框架数据根与实例启动，WebView2 缓存仍可能共用默认应用缓存目录，不代表完整浏览器隔离。本次实际结果见验证记录，不用历史运行代替当前证据。

首次运行 Rust 检查前需要 `npm run build:worker` 和 `npm run build:modules`，因为桌面构建描述引用 worker 与自带包资源。首次取得仓库应使用已有 Cargo.lock；不要在正常检查时主动更新锁文件。

生产包为 `dist/OpenDesk/OpenDesk.exe`，必须连同同目录的 `opendesk-worker.exe`、`_internal` 和 `bundled-modules` 使用。便携 ZIP 应完整解压后启动。当前源码安装器为 `apps/framework/desktop/src-tauri/target/release/bundle/nsis/OpenDesk_0.27.0_x64-setup.exe`。正式安装器及便携 ZIP 见[下载索引](docs/downloads.md)。此前 0.20.1 App 及当时两个更新页签的历史记录保留。生成安装器本身不代表已安装或已签名；Git 推送不会自动上传 Release 附件。

便携目录重建时若存在不属于本次产物清单的文件或目录，构建会在复制前拒绝，避免旧依赖或个人文件混入新包。请将旧输出移走后重新生成，或先检查并手工清理；脚本不自动删除未知内容。

## App 与独立页签交付

App 与独立页签分别构建和发布。历史交付与验证保留在[下载索引](docs/downloads.md)和[验证记录](docs/verification.md)；后续发布只使用当前分发白名单。

后续发布仍先审阅并提交准备内容，再从干净提交构建并暂存：

```powershell
npm run build
npm run build:module -- program-index
npm run release:stage -- app
npm run release:stage -- module program-index
```

`release:stage` 只整理本地附件，要求干净源码、真实构建收据和一致摘要，不自动提交、打标签或上传。

上传时只使用各暂存目录中审核通过的明确文件清单。不得递归上传整个 `dist`、本机 imports/installed、测试 fixture、缓存或其他分支产物。新增/更新的正式页签按自己的 ID/版本独立构建、暂存与发布下载；本机安装或导入行为不产生发布授权，也不自动加入分发清单。

## 配置与运行数据

数据根优先级为绝对路径环境变量 `OPENDESK_DATA_DIR`、EXE 旁 `opendesk.portable.json` 的相对 `dataDirectory`、默认 Tauri `app_data_dir`。标记格式为 `{"schemaVersion":1,"dataDirectory":"../../runtime"}`；无效配置拒绝启动，诊断页显示实际路径。应用不会自动扫描、迁移或清理旧数据；本次迁移是用户明确授权的一次性操作。

该覆盖值控制本框架当前使用的设置、导入模块、诊断日志和 smoke 结果的数据根；调用方仍需选择独立测试目录。旧壁纸文件不再读取或删除。WebView2 缓存仍使用 Tauri 默认 `app_local_data_dir`，不宣称完全隔离所有运行缓存。

- `config/framework/settings.json`：真实设置，唯一写入方为 Rust。
- 旧 `wallpapers/`：历史图片保留在原位，当前应用不读取、不删除、不打包。
- `logs/framework.jsonl`：当前诊断日志；超过约 2 MiB 时保留一份 previous 文件。
- `smoke-result.json`：仅使用 `--smoke-test` 时生成的桌面链路结果。

源码中的 `config/framework/defaults.json` 是共享默认模板；前端只用它建立初始草稿。读取真实设置失败时禁止保存默认草稿。

请勿将私人资料、日志、凭据或本机配置加入 Git。`.local/` 用于本机验证数据和更新草稿；`.venv/`、构建产物与运行数据也不应提交。

## 目录

```text
apps/framework/frontend/           Vue 外壳、公开契约与组合入口
apps/framework/desktop/src-tauri/  Rust 宿主与 capabilities
apps/framework/worker/             Python 协议及运行时
apps/composition/frontend/        宿主 Vite 入口、主界面/宠物窗口选择与资源装配
apps/composition/worker/           应用 worker 装配入口
apps/features/                    其他内置模块
apps/features/_examples/          仅开发环境的扩展示例
config/framework/                 可分发默认模板
config/version.json               应用与功能版本的权威历史
tests/                            契约和行为测试
scripts/                          开发、检查、打包编排
packaging/                        打包依赖锁定
docs/                             工程规范、架构和验证
```

新增普通页面集中在模块目录内完成。只有增加新的宿主能力或 worker 命令时，才修改相应公开契约与执行边界。具体流程见添加模块文档。

## 开发约定

开始修改前阅读 [AGENTS.md](AGENTS.md)、[工程基本原则](docs/principles.md) 和 [架构与边界](docs/architecture.md)。新增模块按 [扩展流程](docs/adding-a-module.md) 接入；新增或更新功能按 [版本维护](docs/versioning.md) 记录。版本脚本不会自动提交或推送 Git，版本库操作遵循当次明确授权。

后续功能交付按以下顺序进行：

1. 完成实现与验证，在 `.local/next-release.json` 记录实际变更；新增功能登记稳定 ID，已有功能沿用原 ID，只升级本次改变的功能。
2. 执行 `npm run version:prepare -- --file .local/next-release.json`，同步应用版本、功能历史和 CHANGELOG。
3. 更新 README 的功能说明、版本表及受影响的使用文档，执行 `npm run check` 和本次改动所需的构建或桌面验证。
4. 获得当次 Git 授权后提交源码与文档；用 `npm run version:tags` 查看应创建的标签，推送后检查 [GitHub Actions](https://github.com/utxnimda/OpenDesk/actions/workflows/check.yml) 结果。

仅补充文档、没有功能行为变化时，使用 `docs:` 提交，保留现有应用和功能版本，不重复创建版本标签。CI 分为源码检查、Rust 宿主检查和作品管理器回归：覆盖版本、类型、公开插件集成边界、自动化测试、前端构建、Rust 编译/测试及作品管理器的 Python/JavaScript 测试；原生 smoke、安装和人工交互验收仍另见验证记录。

作品管理器按本次授权迁入，旧 Nimda Git 历史不合并，私人数据不随源码发布。具体已执行检查和未验证项目见 [验证记录](docs/verification.md)，不要用一次编译成功代替桌面或安装验收。

## 虚拟伙伴独立页签

虚拟伙伴 0.8.2 可自定义人格、通过 API 聊天，并在多个话题之间保留本地记忆。搭配 OpenDesk 0.20.1 可以使用桌宠头像。「记忆簿 → 外出经历」保留读过的 B 站视频、出处和草稿。可以带回来评原文让伙伴拟回复，再自行到 B 站发表。B 站自动评论和收件箱自动回复已暂缓。页签可用 `npm run build:module -- virtual-partner` 单独构建。[使用说明](docs/virtual-partner.md)

0.12.1 在「外出」支持 BV 号或 B 站视频链接。从外出见闻或记忆簿点「聊聊这条」即可带上来源回到当前话题。模型可用伙伴专用 API、DeepSeek Harness 或宿主通用 AI，各种方式共用伙伴的人格和记忆。[通用 AI](docs/shared-ai.md) · [DSH 运行时配置](docs/virtual-partner.md#deepseek-harness-推理) · [开发手册](docs/virtual-partner-development.md)


## DeepSeek Harness 独立页签

`deepseek-harness` 是独立的 `hostApi: 2` Web App 页签（当前版本 [0.5.2](https://github.com/utxnimda/OpenDesk/releases/tag/modules%2Fdeepseek-harness%2Fv0.5.2)），通过包内监督 worker、本地 HTTP/WebSocket 反向代理、本地源码构建与 `dev:web` 热开发工作流、零配置自动注入的 OpenDesk 跨页签 MCP 桥接与路由 Skill 完整承载原生 `dsh web`（Cordis 插件、MCP、Subagents、Plan 与定时任务）。默认隔离 `DSH_HOME` 于模块数据目录，并支持连接外部独立运行的 `dsh web` 实例。可用 `npm run test:dsh` 检查、`npm run build:module -- deepseek-harness`（或 `dsh`）单独构建。详见 [DeepSeek Harness 页签说明](docs/deepseek-harness.md) 与 [DSH × OpenDesk 页签操控链路统一规划](docs/dsh-opendesk-automation-plan.md)。
