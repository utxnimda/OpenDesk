> 2026-10-20 起的 OpenDesk 记录为当前工程实测；2026-10-19 及之前的记录属于源码迁移前历史。旧运行编号、提交和工作区路径仅用于保留原始验证上下文。

# 验证记录

## 2026-12-03 · 程序索引 0.4.2 正式发布

- 标签 `modules/program-index/v0.4.2` 对应干净构建提交 `be328e07e1046a8b69810ffb09652ef2921f8aa3`。从公开 Release 重新下载模块包、模块清单、发布清单和 SHA256SUMS.txt，四个文件的大小和 SHA-256 均与本地一致。模块包共 10,214,257 字节，69 个条目通过完整性校验，内容为模块清单、前端和 worker。包 SHA-256 为 `9aaab855fce37f200f3d41e145b3712797bda60dcfb615f589d48d006e143455`。[正式下载](https://github.com/utxnimda/OpenDesk/releases/tag/modules/program-index/v0.4.2)
- 本地 `npm run check` 通过。隔离 ModuleManager 导入并激活正式包，Edge 实测两个安装版本在同一面板选择。选中旧版本的快捷方式后切换网格、紧凑列表、分栏和修改分类，均保留正确入口。360 像素宽度无水平溢出，浏览器异常数为零。
- 启动 RPC 收到选定安装和快捷方式的 ID。跨安装位置的入口、目标文件消失和同路径版本升级均触发预期错误。有效快捷方式的启动请求在隔离桌面收到 Windows 拒绝访问 `0x80070005`，外部进程启动成功尚未实测。
- GitHub 两次运行均通过程序索引全部 40 项测试（前端 5、worker 35），包含 Windows 短路径下的两个发现用例。构建提交的主分支运行在 DeepSeek Harness 的 HTTP 测试遇到 `WinError 10053`。同一提交的标签运行通过该项，随后复现基线已有的三个 UE 启动器失败。[主分支源码检查](https://github.com/utxnimda/OpenDesk/actions/runs/47105052070/job/144248531554) · [标签源码检查](https://github.com/utxnimda/OpenDesk/actions/runs/47105051780/job/144248530879) · [此前 UE 检查](https://github.com/utxnimda/OpenDesk/actions/runs/46931301739/job/143640376951)

## 2026-12-03 · 程序索引 0.4.0 本地模块包

- 在兼容的 0.3.1 SQLite 索引副本上打开 0.4.0，旧安装位置和启动入口可直接读取。刷新后识别同一软件的不同版本，关闭并重开页签后仍可读取分组。本地 `.ndpkg` 的 SHA-256 为 `a9cc21809c226575031eabd6226e983bce055051880a98745da085c9c2a67430`。
- 隔离 ModuleManager 和 Edge 加载包内页面及冻结 worker。在同一面板选择两个测试版本之一及该版本的快捷方式，核对启动 RPC 收到对应的安装和入口 ID。网格、紧凑列表、分栏、窄屏、修改分类和切换视图后的选择均已验证。`npm run check` 通过。
- 同路径测试程序由 1.2 更新至 2.10 后，旧选择在 Windows 调度前被拒绝并提示刷新。配对错误的安装和入口也被拒绝。有效测试快捷方式的真实启动请求在隔离环境中收到 Windows 桌面拒绝访问 `0x80070005`，尚未取得外部进程启动回执。

## 2026-12-03 · 虚拟伙伴 0.12.0 指定视频与私聊引用

- 本地独立页签包 `virtual-partner-0.12.0.ndpkg` 构建通过，包含 74 个文件，SHA-256 为 `92d89cff810acdc41435bae7fff7580dd1871a947fd1334fa5732ae999e6d7f1`。宿主沿用 0.25.0，`hostApi` 和 `dataSchema` 均为 1。本轮未重新构建 Rust 宿主或安装器，未提交、推送或发布。
- `npm run check` 通过，包括版本、183 份源码的架构检查、TypeScript、195 项前端测试和 104 项伙伴后端测试。伙伴后端使用已安装的 DSH 测试运行时，全部用例通过。另有 1 项 UE 交互桌面用例按原条件跳过。
- 前端测试覆盖按链接提交、保留未保存兴趣、回执丢失后的重试、选择见闻后显式发送、切换话题与忘记当前来源。后端测试覆盖规范化、同请求不同目标冲突、重复和遗忘后的跳过、关闭期间收到迟到的详情、优先引用所选阅读和遗忘失效。
- 在隔离数据目录用 0.11.0 冻结 worker 建库，0.12.0 冻结 worker 在未配置模型时匿名读取指定的公开视频 `BV17x411w7KC`，取得 18 字标题和 201 字简介。带参数链接与同一 BV 号复用原任务，重复阅读跳过。重启后通过宿主通用 AI 连接到回环模型，核对“你怎么看？”这轮的实际请求含指定记录、完整标题和简介，聊天回执能定位同一来源。用 0.11.0 冻结 worker 执行遗忘再重开新版，指定旧来源会报错，同一 BV 不会再次读取，普通私聊的实际请求也没有旧资料。模型共收到两次请求，未调用第三方模型账号。
- 使用独立的 OpenDesk 0.25.0 便携测试副本，按测试随附清单载入实际 0.12.0 包。原生 WebView2 页面提交含查询参数和片段的视频链接，读到真实标题与简介。点击「聊聊这条」只显示来源，输入问题并点发送后，界面显示回环模型的回复。从回答的引用点击「查看这条经历」，记忆簿定位到同一视频的标准地址。本次阅读拟稿和私聊各调用回环模型一次，原生实例正常退出。结果位于 `.local/target-gui-e5237fa421134c21bb693ce4ac7aaab6/gui-result.json`。

## 2026-12-03 · 通用 AI、虚拟伙伴 0.11.0 与 AI 工作台 0.6.0 本地验证

- OpenDesk 0.25.0 保存一份 AI 配置。使用本机回环模型、临时数据目录、一个测试 Key 和两个正式格式的页签包进行联测。宿主和两个页签 worker 从冻结程序启动，分别经 API 和模拟 Cursor ACP 完成四次回复。重启后伙伴角色和工作台对话可各自续用。核对请求标记、ACP 会话 ID 和凭据目录，仅对应页签的上下文进入每个请求，共享目录只有一份 Windows DPAPI 凭据。
- 使用官方 `@agentclientprotocol/codex-acp` 2.13.0 和 Codex 0.172.0 对接回环 Responses 模型。正式共享客户端完成 ACP 握手、创建会话、切换只读模式、接收两段文本并正常结束。本机未安装 Cursor Agent，Cursor 以本地 stdio 模拟器验证。所有推理使用合成数据，未调用线上模型或个人账户。
- `npm run check` 通过，含 183 份源码的架构检查、TypeScript、59 项版本测试、191 项前端测试、34 项 worker 测试、DSH 前端 4 项/Python 31 项、伙伴 97 项及 UE 26 项。另有 1 项 UE 交互桌面测试跳过。Rust 编译检查通过，单元测试 79 项通过、2 项按原测试条件忽略。Windows 无头 Edge 使用模拟宿主 RPC 对共享设置保存、流式显示、停止及历史会话执行 6 项界面断言，全部通过。
- 两个页签包的 manifest、文件清单和摘要均已检查。伙伴 SHA-256 为 `92fd193cb2da1f1e0cca0f4106bdc5d690cd7b53fd5582342efa04d7648959c7`，工作台为 `6dd6be0954df8d069dd38294cfd1885629ca2c41dc98c22625c9826fb4a24899`。构建来自本地工作树，未提交、推送或发布。
- 宿主便携目录及 NSIS 安装器本地构建通过。便携目录的 69 个文件逐项核对 SHA-256。使用真实 EXE 执行 `scripts/smoke.ps1`，确认前端挂载、设置往返、通用 AI 设置 IPC、冻结 worker 重启和退出，未残留测试 worker。报告位于 `.local/smoke/20261203-015119-292/smoke-result.json`。安装器 SHA-256 为 `1fbb98aef4dcfb28f0307e71c31560bd3d17af2b640acb082ae5535a961355b0`，未执行安装或卸载。
- 在独立数据目录内通过桌面「功能管理」导入、选择并启用两个页签。工作台真实页面显示宿主设置的模型 `isolated-ui-model`。在伙伴的模型连接页从「伙伴专用」切换到「跟随 OpenDesk 通用 AI」后，页面显示同一模型。宿主记录了两次安装回执、成功的 `partner.connection.source` 和 `partner.state`，退出时已停止页签 worker。两份界面结果位于 `.local/shared-ai-ui/native-24f5493c67b8422393b8a35e31ca04cf/`。

## 2026-12-03 · OpenDesk 0.24.0 和作品管理器 0.3.3 正式发布

- 两个发布标签均指向干净构建提交 [`4af739d`](https://github.com/utxnimda/OpenDesk/commit/4af739d057c38fe13e9868ec62b46601b9708066)。App 的随附清单为空。作品管理器单独提供 Windows x64 的 `.ndpkg`，包身份为 `nimda-workspace@0.3.3`。
- 远端附件已逐一下载并与审核后的文件核对大小和 SHA-256，[OpenDesk 0.24.0](https://github.com/utxnimda/OpenDesk/releases/tag/v0.24.0) 共 5 个附件，[作品管理器 0.3.3](https://github.com/utxnimda/OpenDesk/releases/tag/modules%2Fnimda-workspace%2Fv0.3.3) 共 4 个附件。
- 本地全量检查、类型及架构检查、作品管理器专项回归通过。正式宿主通过桌面启动、IPC 和 worker 生命周期测试。已下载的便携 ZIP 内 61 个文件逐项比对 SHA-256，作品管理器包内 370 个文件通过 CRC 校验，冻结 worker 的身份、HTTP 鉴权及退出验证通过。未执行全新机器安装／卸载测试。
- [构建提交主线检查](https://github.com/utxnimda/OpenDesk/actions/runs/46919257977)和[App 标签检查](https://github.com/utxnimda/OpenDesk/actions/runs/46923308028)的桌面与作品管理器专项通过，全量检查复现了[此前已有的三项 UE 启动器测试失败](https://github.com/utxnimda/OpenDesk/actions/runs/46867391445)。[作品管理器标签检查](https://github.com/utxnimda/OpenDesk/actions/runs/46923307471)首次专项通过，全量及 Rust 检查遇到本地回环连接和测试进程初始化失败，已重新运行失败作业。

| 下载文件 | SHA-256 |
|---|---|
| `OpenDesk_0.24.0_x64-setup.exe` | `2f47d7bc40ef5936fe38901935764f2dbee73654aabbebff28afeffd5c81aba4` |
| `OpenDesk_0.24.0_windows-x64_portable.zip` | `96b898365f5bf0756309f9bcd3f67bef21bca37357dacc683adf4886312bcbdf` |
| `nimda-workspace-0.3.3.ndpkg` | `d68059d451f87a1d8e33b08fed0e9313cff53cfc62b9cd970498ba0b418722b7` |

## 2026-12-02：停止开发塔防助手与 AI 工作台（本地 0.24.0）

- **已实现**：按本次明确要求删除 `tower-assistant`、`ai-workbench` 的源码、专用测试和专用文档，移除构建注册、检查入口及公开分发资格，默认 App 的 `bundledModules` 为空。作品管理器、虚拟伙伴、DeepSeek Harness、UE 启动器、程序索引和通用页签契约保留。宿主按 `version:prepare` 记录 0.24.0 / `core.module-packages` 0.12.0；版本页明确展示功能历史，旧 ID 和发布事实不等于仍提供功能。
- **本机清理**：用户进一步确认同时删除两功能本地数据。清理已安装版本、导入原件、页签选择、构建缓存、旧独立包、相关旧 App 分发包和塔防分析/统计资料；首轮删除 219 个核实目标、11,268 个文件、18,685,951,778 字节，28 份本地注册/随附清单只移除目标模块。三份混合源码 ZIP 仅剔除退役源码与专用测试，保留条目逐一核对 SHA-256；其他模块及 Git 历史保留。另清理旧 AppData 的 6 个塔防目录及对应记录。AI 工作台没有独立 HOME/系统凭据管理器存储，已核对其已知 AppData 数据根不存在；未操作 Codex/Cursor 自身账号与聊天记录。
- **游戏边界**：当前游戏包已无 OpenDesk 注入条目且入口为 `index.html`，无需恢复旧包。仅清理旧 `.opendesk-capture`、采集归档及已确认的分析输出；现有 `package.nw` 前后 SHA-256 一致。没有停止游戏、覆盖游戏包或删除真实存档；恢复目录中的存档备份保留。
- **源码与自动化**：`npm run check` 一次完整通过：版本 59、前端 186、worker 21、DSH 前端 4 / Python 31、虚拟伙伴 70、UE 26 通过 / 1 跳过，合计 **397 通过、1 跳过**；TypeScript、159 份源码架构边界及 `git diff --check` 通过。Rust 编译测试 **79 通过、2 个既有忽略项**。通用分发与版本测试使用保留模块或中性样例，不再依赖已删源码。
- **构建与桌面**：0.24.0 前端、冻结 worker、Rust release、NSIS 和 61 文件便携目录构建通过，真实随附清单为空。隔离核心 smoke 通过；模块 smoke 显式导入 `test-lab` 与 `test-extra`，验证空初始目录、导入/切版/回退/失败隔离、独立实例 token/PID/响应不变及第二视图，报告通过并无遗留测试 worker。工程快捷方式指向的 `run/OpenDesk` 已替换为该本地构建，61 个文件摘要与构建收据一致；实际窗口只保留作品管理器和停用的测试台，两个退役入口及导入记录消失。
- **推送前合并**：删除提交 `ee22299` 推送时远端新增虚拟伙伴 0.9.1 提交 `572e3b0`，已保留双方变更并解决唯一的构建说明冲突。虚拟伙伴源码与相关测试和远端逐项一致；合并后版本、类型、163 份源码架构检查、188 项前端及 88 项虚拟伙伴测试通过。作品管理器原有 manifest 与 14 份未跟踪文档逐文件 SHA-256 不变，未纳入提交。该独立页签更新未重新打包或安装，本地 App 仍为上文已验证的空随附 0.24.0 构建。
- **未验证与交付边界**：未执行全新机器 NSIS 安装/卸载，未运行无关作品管理器的完整业务回归；未创建新 Release、标签或改写历史附件。构建标记如实为 dirty。证据保存在本机 `.local/retire-modules-20261202/`，核心 smoke 为 `.local/smoke/20261202-202348-218/`，模块 smoke 为 `.local/module-smoke/20261202-202413-645-8452568a/`，Rust 日志为 `.local/retirement-20261202/rust-tests.log`。源码提交和推送状态以本次交付最终记录为准。

## 2026-12-02：本机便携 App 升级至正式 0.23.0

- **实际安装与来源**：从 GitHub `v0.23.0` 正式 Release 下载便携 ZIP，92,600,891 字节，SHA-256 `5b23f1d32864dcb5803865bf0b884b508f63084e9f71e0496ca1b303b44cd99e`。下载附件与 GitHub API 摘要、`SHA256SUMS.txt` 一致；58 个 ZIP 条目通过路径、大小写重复、符号链接及 CRC 检查，随附塔防 0.10.3 包与 App 清单摘要一致。正式 App 构建提交为 `69d6eee00ddb8bab52cc9a169fbc51ef62645341`，与本机当前源码主线 `3de0421` 分别记录。
- **升级与保留**：工程快捷方式对应的 `run/OpenDesk` 从 0.18.0 整体替换为正式 0.23.0，旧程序完整保留于本机 `run/OpenDesk.backup-0.18.0-20261202-1924`。原便携标记继续指向 `runtime`；个人设置、便携标记逐字节不变，全部页签选择保持一致，塔防仍为原 0.11.0 / `6f82c1ec6f724d005734a0e78854d73c1a7c28b8006178042dff98e365c6e6c8`，未被随附的 0.10.3 重置。
- **桌面验证**：正式 EXE 在隔离目录执行 `scripts/smoke.ps1` 通过，验证前端挂载、IPC、设置往返、冻结 worker 启停及重启，无残留测试 worker。随后以原个人数据根正常启动，实际窗口“版本与更新”显示应用和桌面宿主均为 0.23.0；塔防界面加载成功，日志记录 `module.worker_started` 与 `module.ui_ready=tower-assistant@0.11.0`。本次使用便携目录更新，未运行 NSIS 安装/卸载或重新构建 App、页签与 Rust。
- **游戏兼容性仍未通过**：实际选中 0.11.0 的冻结 worker 隔离只读调用和升级后页面均返回“存档数组尺寸声明缺失或不唯一”。当前 Steam `test` 分支、build 27048932 存在 4 处动态 `save.SetSize`，使用 `max(61, Height)`、`max(27, Depth)` 等扩容；现用页签仍要求一处固定 `2501×60×23/25`，因此读取拒绝。此项属于页签对游戏规则的适配问题，宿主启动成功不能视为存档分析通过；未修改游戏、存档或放宽校验。
- **证据与边界**：本机 `.local/app-upgrade-20261202/` 保存下载摘要、配置备份、安装记录、个人状态比对与游戏规则诊断；隔离桌面报告为 `.local/smoke/20261202-192323-999/smoke-result.json`。源码检查结果见下节。本轮未创建提交、推送 Git/SVN、标签或发布，备份和下载产物均留在 Git 忽略目录。

## 2026-12-02：继续同步至最新主线 0.23.0（源码阶段）

- **源码同步**：在上一轮 `0f7f87d` 基础上再次获取最新主线，并仅快进 5 个提交至 `3de0421e5516302839a8d6914724e1c27d9d06fb`；HEAD 与 `origin/main` 一致。同步前为 32 个已跟踪改动和 23 个未跟踪文件建立逐文件摘要及 ZIP 备份；恢复后 55 个原文件无遗漏，除 README 与验证记录因上游改动合并外，其他 53 个文件 SHA-256 完全不变。唯一冲突是验证记录，双方原始历史均已保留；索引和冲突状态已清理，原修改仍为未提交状态。
- **版本状态**：宿主源码 0.23.0、DeepSeek Harness 0.5.2、程序索引 0.1.3、UE 启动器 0.1.0；塔防保留本地 0.11.0 修复，本次上游未改变塔防代码。此轮未重建或替换原 0.11.0 页签包，不能将源码同步视为既有包已包含合并结果。
- **验证结果**：版本、TypeScript 与 198 份源码的架构边界检查通过，`git diff --check` 通过。版本 59 项、主前端 307 项、worker 244 通过/1 跳过、采集 123 项、AI 46+145 项、DSH 前端 4 项、DSH Python 31 项、虚拟伙伴 70 项、UE 26 通过/1 跳过，分项最终合计 **1055 通过、2 跳过**。`npm run check` 首次在 DSH MCP 回环测试发生 Windows 10053，未完整一次通过；未修改源码，在沙箱外定向重跑两个 MCP 测试均通过，并单独执行后续虚拟伙伴、UE 检查通过。两个跳过分别为 Windows 符号链接权限及交互桌面进程交接测试。本机 UE 测试未复现上游文档记录的短路径失败。
- **范围与证据**：本源码同步阶段未执行 Rust 测试、App/页签构建或桌面交互验收，未操作 `run`、`runtime`、游戏与存档；未创建源码提交、推送、标签或 Release。备份及四份验证日志位于本机 `.local/sync-audit-20261202-023/`，保留 stash `1b6940d35a6ac0b32da4310925aa4ab9a6094a79`（`pre-sync-20261202-023-preserve-local-work`）。此前源码同步、安装版本和游戏兼容性检查保留在下节，不能将历史检查当作本次 App 升级验收。

## 2026-12-02：同步最新主线并保留本地塔防修复

- **源码同步**：从 `5527eb2` 快进到 `origin/main` 的 `0f7f87d`，获取 17 个提交；HEAD 与远端跟踪分支一致。原 32 个已跟踪改动和 23 个未跟踪文件已备份、暂存后恢复；核对 55 个原文件无遗漏，非重叠文件内容未丢失。保留主线及本地验证历史，塔防 service 同时保留主线筛选摘要工具与本地路径记忆/规范化/重装入口。备份及日志位于本机 `.local/sync-audit-20261202/`，另保留 `pre-sync-20261202-preserve-local-work` stash。
- **版本状态**：宿主源码 0.22.0，塔防主线 0.10.3 与本地 0.11.0 修复合并；AI 工作台源码 0.5.2、虚拟伙伴 0.8.2、DeepSeek Harness 0.4.2。作品管理器原有本地 0.3.2 改动保留，主线仍 0.3.1。本次未重建不可变产物，已安装塔防 0.11.0 仍是原 `5527eb2` dirty 构建；再次交付合并后的塔防须分配新版本。
- **已验证**：`git diff --check` 与 `npm run check` 通过，含版本校验、TypeScript、182 份源码架构边界；58 项版本测试、307 项主前端、232 项 worker 通过/1 项 Windows 符号链接权限跳过、123 项采集、AI 46+145 项、DeepSeek Harness 4+17 项、虚拟伙伴 70 项，共 **1002 通过、1 跳过**。
- **本机运行配置只读核对**：工程快捷方式指向 `run/OpenDesk/OpenDesk.exe`，文件/产品版本仍为 0.18.0，便携数据根为 `runtime`。塔防持久选择为 0.11.0 且启用，留存日志最近一次成功激活为北京时间 2026-11-21 23:30:44；本次检查未发现宿主或模块 worker 正在运行。源码同步不代表已替换本机程序或安装包。
- **当前游戏兼容性未通过**：合并后源码只读执行 `reader._tables` 检查本机游戏包，返回“游戏规则兼容检查未通过：存档数组尺寸声明缺失或不唯一”。包大小 221,397,512 字节、修改时间为北京时间 2026-12-01 12:04:00；包标识及工程字段均为 1.0.0.0，不将该字段当成 Steam 实际更新版本。自动化用例通过不代表这份新版游戏已适配，本轮没有修改游戏或放宽兼容校验。
- **未执行**：未重建前端产物、Rust、App/NSIS 或页签包，未执行 Rust 测试、独立作品管理器测试、桌面交互及安装验收；未修改个人版本选择或游戏文件。未新增源码提交、推送 Git/SVN、打标签或发布。

## 2026-12-02 · OpenDesk 0.23.0、DeepSeek Harness 0.5.2 与程序索引 0.1.3

- **OpenDesk 0.23.0** 和 **DSH 0.5.2** 来自干净提交 `69d6eee00ddb8bab52cc9a169fbc51ef62645341`。App 只随附塔防 0.10.3。便携版 `OpenDesk.exe` 与构建收据的 SHA-256 一致。在独立数据目录执行 `scripts/smoke.ps1` 时，Windows 在创建进程阶段返回“操作已被用户取消”，没有生成桌面 smoke 报告。此次未执行安装与卸载验证。
- **DSH 0.5.2** 通过项目的 `tests/frozen_smoke.py`。测试从正式包读取冻结 worker，验证版本身份、回环代理、MCP 同步、非法参数拒绝、排空和正常退出。此次未启动真实 DSH 会话。
- **程序索引 0.1.3** 来自干净提交 `78514d9e72dae96be337e845e778a32f8bfce02d`。独立包为 9,117,304 字节，内部与外部模块清单逐字节相同，63 个 ZIP 条目与冻结载荷通过审计。在隔离数据目录用真实 ModuleManager 导入并启用，用 Edge 加载页签和包内 worker。默认扫描发现 197 项，加入便携程序样例后为 198 项。已实测来源筛选、手动分类、取消扫描、刷新和重新打开后保留分类，以及恢复自动分类，前端错误为零。程序索引自身的 12 项自动化测试通过。
- **远端交付** 已逐项核对三个标签的目标提交及三份中文发布说明。三个 Release 的全部 14 个附件已重新下载，大小、SHA-256 及分发清单中的 11 项摘要均一致。GitHub 最新 Release 指向宿主 `v0.23.0`。
- **CI** [宿主标签检查](https://github.com/utxnimda/OpenDesk/actions/runs/46867984149) 的三个作业均通过。[DSH 标签检查](https://github.com/utxnimda/OpenDesk/actions/runs/46867983772) 首次执行 MCP 回环请求时遇到 Windows 10053，在同一提交上重跑了失败作业。
- [程序索引源码提交](https://github.com/utxnimda/OpenDesk/actions/runs/46867391445)和[程序索引标签](https://github.com/utxnimda/OpenDesk/actions/runs/46867655511)均通过桌面及作品管理器检查。全量源码检查中的三项 UE 启动器用例在 Windows 临时目录短路径下失败；[父提交](https://github.com/utxnimda/OpenDesk/actions/runs/46848839187)有同样的失败记录。[版本与附件](downloads.md)

## 2026-12-02 · UE 启动器 0.1.0 本地开发包

独立页签包 `ue-launcher-0.1.0.ndpkg` 共 67 个文件，9,388,974 字节，SHA-256 为 `854d5754cdf120ae411c89fcdf0a4082531f5fd13a1c560dd0a60cd863e418a0`。本次包源自未提交的本地工作树，未上传 Release。

- `npm run check` 通过，包括版本检查、TypeScript 检查、架构检查和模块自动化测试。UE 启动器常规套件 27 项，其中 26 项通过，桌面交接测试默认跳过。在真实 Windows 交互会话开启 `OPENDESK_UE_DESKTOP_SMOKE=1` 后，任务后端 12 项全部通过，包括合成桌面程序在启动 worker 的 Job 回收后继续运行。
- 通过已有 P4 连接只读发现 6 个本机候选 UE 工程，其中包含已知测试工作区。核实工程确属当前 client 和 stream，并取得该工程目录的同步预览状态。检查现有 staging，成功区分 Win64 可执行入口与 Linux 产物。
- Chrome 通过真实模块 SDK 握手与合成宿主验证操作。另以真实 Rust ModuleManager 在隔离数据根导入、选用、打开该包，读取冻结 worker 状态、打开包装页与日志页、识别合成工作区、保存预设、关闭并重开。确认原 worker 退出、旧令牌失效以及工程和预设保留。
- 此次未使用完整 Tauri WebView 手动操作新页签，未启动真实 UE Editor 或游戏，未对业务工程执行编译、Cook 和打包。真实 UE 工程端到端验收仍待进行。

## 2026-12-02 本地交付 · OpenDesk 0.23.0 与 DSH 0.5.2

宿主和 DSH 页签包均从干净提交 `69d6eee00ddb8bab52cc9a169fbc51ef62645341` 重新构建，源码已推送至 `main`。旧 `0.5.1` 页签包及上一轮安装器、便携包另行保留；新 `0.5.2` 沿用原运行行为，未以不同摘要覆盖已使用的模块版本。本轮未创建标签或上传 Release。

- **源码检查与回归**：版本、类型、架构边界检查通过；版本/分发 59 项、宿主前端 294 项、worker 166 项、采集 38 项、AI 前端 46 项及 Python 145 项、DSH 前端 4 项及 Python 31 项、虚拟伙伴 70 项通过，共 853 项。最初两个监督器测试因临时目录继承工程 ESM 声明失败，改用明确的 `.cjs` 夹具后 31 项全部通过。上一轮 Rust 79 项及独立窗口实测保留为历史证据，本轮完成 Rust release 构建。提交 `69d6eee` 的 [Check #46827105562](https://github.com/utxnimda/OpenDesk/actions/runs/46827105562) 三个 job（源码、Rust、作品管理器）均成功。
- **构建与文件审计**：NSIS、58 文件便携目录及 ZIP、284 条目 DSH `.ndpkg` 已生成。逐文件摘要、ZIP CRC、内外 manifest、干净提交来源一致；未发现用户配置、会话或凭据。Python.NET 的 `worker/_internal/pythonnet/runtime` 是运行依赖，未将其误判为用户数据目录。App 仍只随附塔防 `0.10.3` 的原包字节。
- **最终摘要**：安装器 `4eb28903046baade200c614858cc6e75bdb355d8738fcecba1a44d45a41da432`，便携 ZIP `5b23f1d32864dcb5803865bf0b884b508f63084e9f71e0496ca1b303b44cd99e`，DSH `0.5.2` 包 `6b13a5b112e8852881c0b0ad2533857b7ef007ec7003ba2aff7f973b7db6a070`。
- **DSH 独立源码仓**：本机 fork 的 Codex 账号/API ACP 路由、子代理、模型目录刷新及凭据编辑改动已提交推送，远端 `master` 为 `1e4ff180d7dd38d51e8791ec52840dd1d4da5a77`。132 项定向回归、最终 `build` 的 10 项任务、正常提交及推送钩子通过。全仓 `doc-sync` / `hygiene` 未全绿：旧 Cursor/WorkBuddy 文档、入口与导出规则存在已有问题；Codex 本地扩展保持 `private`，不满足上游发布成员要求的公开 npm 元数据。未修改旧接入实现或绕过 Git 钩子；本轮没有配置或调用真实 OpenAI API Key。
- **本机运行与安装边界**：新便携 EXE 的原生 smoke 在 Windows 启动阶段返回“操作已被用户取消”，未执行到应用检查。尚未安装新宿主、导入或切换本机页签；已安装 EXE 的版本仍为 `0.22.0`。构建和冻结 worker 通过不替代当前用户配置下的桌面交互、独立窗口及安装/卸载验收。

本机证据：`.local/update-20261202-check.log`、`update-20261202-dsh.log`、`update-20261202-partner.log`、`update-20261202-module-build.log`、`update-20261202-host-build.log`、`update-20261202-artifact-audit.json`、`dsh-update-focused-final.log`、`dsh-update-clean-build.log`。

## 2026-12-01 本地开发 · OpenDesk 0.23.0 与 DSH 独立应用 0.5.1

实现包内声明式独立应用入口。DSH 独立窗口复用原数据目录，通过单实例锁交接，退出宿主后继续运行，关闭独立窗口时停止自己拥有的后台。宿主从按摘要核验的本机代码缓存启动应用，不改变系统信任策略。源码与构建均为本地未提交状态，未创建标签、推送或发布 Release。

- **源码与自动化**：宿主与 DSH Vue 类型检查、版本检查、架构边界检查通过；版本/分发 59 项、宿主前端 294 项、DSH 前端 4 项、DSH Python 31 项、Rust 常规 79 项通过。两个默认忽略项分别是子进程 fixture 和需人工观察的原生测试，后者已单独执行通过。
- **真实进程与原生窗口**：对最终 `0.5.1` 冻结包，在隔离测试根导入、校验身份并调用真实 `ModuleManager` 独立交接操作；宿主执行 `shutdown()` 后窗口进程仍存活。原生 WebView2 实际显示 DSH 主界面，无需手填启动 token；关闭测试窗口后进程正常退出，原生测试通过。另覆盖托管 Job 回收后独立进程存活、重复唤起、安装/源码任务忙时拒绝交接、启动失败恢复、独立实例存活时拒绝并发写入，以及代码缓存被篡改时拒绝复用。
- **本地构建与包审计**：生成宿主 NSIS 安装器及便携目录、DSH `0.5.1` `.ndpkg`。App 随附包复用已核对的塔防 `0.10.3` 原字节，未重建或替换该正式模块。DSH 包共 284 条目，CRC、内部/外部 manifest、SHA-256 均一致，路径审计未发现用户配置、会话、凭据或运行数据。原 `0.4.3` 和 `0.5.0` 本地候选产物保留。
- **安装与本机状态**：当前用户安装器两次自动启动均返回 Windows“操作已被用户取消”，未执行安装。用户随后明确选择保留产物、稍后手动更新；本机安装版本保持 `0.22.0`，未导入或切换本机使用的 DSH `0.4.3`。此前退出旧宿主由用户完成。
- **最终产物 SHA-256**：安装器 `OpenDesk_0.23.0_x64-setup.exe` 为 `3f3abc9b2f0060e256cb7a26e9b2d1313a9fd1ef4f25803c0b52f16841257150`；`deepseek-harness-0.5.1.ndpkg` 为 `3393a503498569e85ec11335f8d400574e864170173f3358078e32738bf4fbe8`。
- **未验证**：当前用户已有配置下，从正式宿主页签按钮完成交接的交互流程；全新机器安装/卸载；所有第三方插件的完整业务链路。隔离原生测试、冻结包测试和构建不能代替这些验证。

本机证据：`.local/dsh-standalone-rust.log`、`dsh-standalone-native-final.log`、`dsh-standalone-tests.log`、`dsh-standalone-frontend.log`、`dsh-standalone-versioning.log`、`dsh-standalone-package.log`、`dsh-standalone-host-build.log`。

## 2026-11-25 发布结果 · OpenDesk 0.22.0、DeepSeek Harness 0.4.1、塔防 0.10.3

已从干净提交 `184b965ea31554d0e128a474861566a8f3fe2fcb` 构建并公开发布 [App 0.22.0](https://github.com/utxnimda/OpenDesk/releases/tag/v0.22.0)（标为最新，仅随附塔防 0.10.3），并公开发布源自干净提交 `d57e300f580329113fcae9e9c8388cc3b07e6502` 的独立页签 [DeepSeek Harness 0.4.1](https://github.com/utxnimda/OpenDesk/releases/tag/modules%2Fdeepseek-harness%2Fv0.4.1) 与 [塔防 0.10.3](https://github.com/utxnimda/OpenDesk/releases/tag/modules%2Ftower-assistant%2Fv0.10.3)（沿用各自原干净构建身份，不伪造新提交来源）。

- **本地检查与实机联调**：版本、架构边界（178 份源码）、类型检查、前端 294 项、Rust 宿主 76 项（0 警告，含 `moduleToolsV2` 目录/唤醒/参数校验/写操作逐次审批测试）、Worker 与塔防 166 项、AI 工作台 46+145 项、DeepSeek Harness 插件 4+13 项全部通过。另在本机以真实源码版 `deepseek-harness` 完成托管隔离模式零配置 `--patch` MCP 自动连接实机联调（`initialize` / `tools/list` / HTTP 200 / WebSocket 101 / `prepareShutdown` 0.11s）。
- **原生核心桌面 Smoke**：`dist/OpenDesk/OpenDesk.exe`（0.22.0）在隔离测试根通过前端挂载、IPC、设置往返与 worker 启停验证，证据位于本机 `.local/smoke/20261125-145513-118/smoke-result.json`。
- **远端 CI 记录**：`main`（`184b965`，[Check #45564309484](https://github.com/utxnimda/OpenDesk/actions/runs/45564309484)）、`v0.22.0` 标签（[Check #45564310319](https://github.com/utxnimda/OpenDesk/actions/runs/45564310319)）及前序修复提交 `5cc387a`（[Check #45562046276](https://github.com/utxnimda/OpenDesk/actions/runs/45562046276)）的全部 3 项 job（`source-checks`、`desktop-checks`、`media-manager-checks`）均绿灯通过。两个模块标签固定在原构建提交 `d57e300`，该提交本身在远端 `test:ai` 因 `ai-workbench` 包装页缺少 `ToolOperation` 分支收窄而失败（不影响 `deepseek-harness` 与 `tower-assistant` 包内代码），修复已合入 `5cc387a` 并随 `v0.22.0` 全线通过 CI；未移动既有构建标签。
- **包审计与远端回下核验**：逐条目审查便携 ZIP 57 条目、塔防 `.ndpkg` 73 条目、DeepSeek Harness `.ndpkg` 68 条目，无部署工作台、测试 fixture、私人配置或凭据泄漏。三个 Release 共 14 个附件（App 6 + 塔防 4 + DSH 4）均从公开 Release 重新下载并逐项比对字节大小与 SHA-256 一致，证据位于本机 `.local/release-downloads/022-20261125-150431/verified-artifacts.json`。
- **正式附件 SHA-256**：
  - `OpenDesk_0.22.0_x64-setup.exe`：`706ffaf5e6f2e5b62b0d8cc2c1e766c68ad627d1bbf605555a387a34c9f24b12`
  - `OpenDesk_0.22.0_windows-x64_portable.zip`：`031070ee2603e3565dd35b02c9ae28505df607416e9535b9a56159a3776ca76d`
  - `tower-assistant-0.10.3.ndpkg`（App 随附与独立包字节一致）：`f23140e65a7cd2b03bdd37fc9307c40cffc3890767e26ab43272a74ccedbab03`
  - `deepseek-harness-0.4.1.ndpkg`：`6500ff1096cdf01fdd8206abb68b39dff87d2ec1775797e1ee14d5780b2cbfad`
- **未验证边界**：未执行代码签名、全新裸机安装与卸载测试、长时间运行压力测试，以及在桌面 WebView2 窗口中人工点击原生唤醒/写操作确认弹窗的完整交互验收。原本地开发包（`deepseek-harness` 0.1.0–0.4.0、`tower-assistant` 0.10.2）均保留原字节。

## 2026-11-23 发布结果 · OpenDesk 0.21.0、塔防 0.10.1、AI 工作台 0.5.2

从干净提交 `e3b2c821f709787e03dd2c69871db9c030578444` 构建并公开发布 [App 0.21.0](https://github.com/utxnimda/OpenDesk/releases/tag/v0.21.0)、[塔防 0.10.1](https://github.com/utxnimda/OpenDesk/releases/tag/modules%2Ftower-assistant%2Fv0.10.1) 与 [AI 工作台 0.5.2](https://github.com/utxnimda/OpenDesk/releases/tag/modules%2Fai-workbench%2Fv0.5.2)。App 标为最新，仅随附塔防；两个页签提供独立下载。

- 工程版本、类型、架构与 817 项自动化测试通过。同一 Rust 源码此前本地 release 测试 75 项通过。本次构建提交的 main 与三个发布标签的远端 Check 均成功，覆盖源码、Rust 宿主和作品管理器回归。
- 正式安装器、便携目录与两个独立页签构建通过。构建收据及模块 manifest 均为上述提交、`dirty:false`。塔防与 AI 的冻结 worker 检查通过，AI 检查覆盖身份、HTTP 鉴权、静态页面和退出排空。
- 正式便携 EXE 在独立测试根通过前端、IPC、设置读写和 worker 启停 smoke，结果位于本机 `.local/smoke/20261123-151258-573/smoke-result.json`。
- 逐文件复核便携 ZIP 58 条目、塔防 74 条目、AI 71 条目及 NSIS 构建输入。App 随附清单只有塔防；个人配置、资料、导入包、部署工作台、模块测试台 fixture、数据库和日志未进入公开附件。
- 三个注解标签固定在构建提交。App 6 个附件、塔防 4 个、AI 4 个，共 14 个均从公开 Release 重新下载并逐项比较大小与 SHA-256。核验记录位于本机 `.local/release-downloads/021-20261123-152240-238/verified-artifacts.json`。
- 安装器 SHA-256 为 `e625d86a755cb2495e5cbe1354b8d42b3505252e80383ba8e74841467f6a7582`，便携 ZIP 为 `bdb551ad9858c9b20b84d6249b3552315c072ce921703201629abe531555d8a9`。随附和独立塔防均为 `53e7dbbd26bdd8a8dff70779a7492738d20e03f815e2462228f4b6c11c5e9dbc`，AI 为 `941ab1aeadf3d3d92a9a6e88f9298720d50aec12ccdb8e6ed3429a1061031d00`。
- 未执行安装器载荷解包、干净机器安装与卸载、发布者签名、真实 Cursor 模型请求、实际游戏视觉和长时运行。原 App 0.21.0 的 dirty 本地开发输出、塔防 0.10.0 及 AI 0.5.0／0.5.1 包保持原字节。发布结果文档单独提交，构建标签保持原提交。

## 2026-11-23：OpenDesk 0.21.0 本地打包与 AI 工作台 0.5.1

- 本地重建 App 安装器和便携目录。便携 ZIP 核对了 58 个文件的 SHA-256，安装器与构建收据一致。App 只随附塔防助手 0.10.0，与独立页签包的摘要相同。
- `npm run check` 的版本、类型、架构与 817 项自动化测试通过，Rust release 测试 75 项通过。便携 EXE 在隔离数据根通过了前端启动、IPC、设置往返、worker 重启和停止检查。
- AI 工作台 0.5.1 修复 Cursor CLI 输入失败后未关闭管道的问题，并收窄 CLI 与 ACP 测试中刻意使用短限时的场景。已独立打包并通过冻结 worker 的身份、HTTP 鉴权、静态页面和退出排空检查。原 0.5.0 本地包保留。
- 本轮只验证本地开发包。未执行安装器安装与卸载、实际游戏视觉或真实 Cursor 模型请求。

## 2026-11-16：数据简报 UI 风格（本地 0.21.0）

按用户参考图新增 `report`「数据简报」，建议使用 `sand` 暖砂岩配色。采用暖灰纸面、近黑文字、橙色强调、顶部横向标签、低圆角控件和细线表格。设置预览、保存、Rust 枚举及 SDK 外观消息走既有接口，其他七种风格继续可选；配色保持独立。

- 工程 `npm run check` 通过，共 817 项测试，包含 294 项前端及 46 项 AI 前端测试；版本、类型和架构检查通过。Rust `cargo test --release --locked` 的 75 项测试通过，包含新枚举的独立配色往返。
- 生产前端在独立 Chrome 中检查 1440×1000、1180×800、860×620，工作台、功能管理、诊断和版本页的布局共 12 项检查通过，无页面横向溢出；另验证深色配色继续独立生效。预览、截图与检查记录在 `.local/report-style/`。
- `npm run build` 成功生成 App 0.21.0 安装器与便携目录，默认仅随附塔防 0.10.0。AI 0.5.0 独立包构建和冻结 worker 检查通过。塔防独立包与随附包复用同一产物。旧构建目录已移入本机 `.local/report-previous-outputs-*` 保留。
- 标准核心桌面 smoke 通过。另在独立框架数据根预置 `uiStyle:report`、`theme:sand` 后运行打包 EXE，前端就绪、IPC、设置落盘往返与 worker 启停通过，保存结果仍为 report/sand。此检查没有切换用户实例的风格。
- 本轮未执行安装器安装/卸载、实际游戏视觉或用户既有插件升级。包为 dirty 源码的本地开发产物；没有 Git 提交、推送或远端发布。

## 2026-11-16：AI 工作台 0.4.6 本地 CLI 流式接入

Cursor 新模型目录改为读取 `agent models`，完整模型 ID 使用普通 CLI 的 Ask/print/stream-json 路径，旧参数化会话继续使用 ACP。复用现有进程所有权、聊天事件和会话存储；完整提示词经 stdin 发送。AI 页签版本为 0.4.6，宿主仍为 0.20.1。

- `npm run test:ai` 通过类型检查、46 项前端及 145 项 Python 测试。新增真实管道 fixture 验证模型目录、中文增量和重复 flush、长输入、会话继续、断流、异常退出、取消与阻塞输入回收；服务链路测试覆盖两轮对话保存及 nativeThreadId 继续。
- `npm run check` 通过，共 814 项自动化测试；版本、类型和架构检查通过，`git diff --check` 通过。
- `npm run build:module -- ai-workbench` 生成 `dist/modules/ai-workbench/0.4.6/ai-workbench-0.4.6.ndpkg`，SHA-256 为 `c92adff05706bd74075100c2696533cf53aa876f3ed2b731d61e76c395bc54fb`，来源如实标为 dirty。冻结 worker 的身份、HTTP 鉴权、静态页面与关闭排空检查通过。
- 使用冻结 worker、隔离测试数据根及正常 HTTP API 读取本机真实 Cursor 目录，返回 280 个选项，含 133 个 Claude 选项。选择 `claude-opus-5-5-high-fast` 后，真实请求返回 `CURSOR_WORKSPACE_UNTRUSTED`，任务为 failed，正常关闭且无活动任务。工作区信任需用户在官方 CLI 确认；此前同账号的普通 CLI 请求另遇团队用量上限。
- 真实 Claude 完整回答、当前用户实例导入/切换及原生聊天视觉未验收。已有 0.4.5 本地包保留。没有 Git 提交、推送或远端发布。

## 2026-11-11：补齐 Rust、作品管理器与公开插件集成门禁

本轮只调整工程检查、CI 和当前状态文档，不改变应用或页签运行行为，因此保留宿主 0.20.1 与各模块版本。GitHub Actions 新增独立的 `desktop-checks` 和 `media-manager-checks`：前者先生成 Tauri 声明的 worker/随附包资源，再执行 Rust check/test；后者使用作品管理器锁文件，运行原应用及 OpenDesk 适配器的完整回归。源码 job 继续执行快速根检查和前端构建，三个 job 都使用只读仓库权限。

- **根工程。** `npm run check` 通过：58 项版本/分发、291 项前端、166 项框架 worker、38 项采集、46 项 AI 前端、133 项 AI Python、70 项虚拟伙伴，共 802 项。类型检查通过；扩展后的架构扫描自测试通过，检查 173 个源码文件，包含 `apps/` 与公开清单中的两个外部插件集成。未登记的本机插件目录不会被扫描。
- **Rust 宿主。** `npm run desktop:check` 通过；`npm run desktop:test` 为 75 项通过、零失败。
- **作品管理器。** 新建 Git 忽略的 Python 3.12 独立环境并按 `requirements-lock.txt` 安装；最终 `npm run test:media-manager` 通过 121 个 Python 测试文件、83 个 JavaScript 语法检查文件及 43 个 JavaScript 测试文件。完整入口现自动包含适配器回归；Node 或锁定 TypeScript 缺失时明确失败，不再跳过。
- **文档与差异。** README、架构、添加模块、发布手册和作品管理器说明已同步 0.20.1／塔防 0.9.5／虚拟伙伴 0.8.2、实际产物路径和检查命令；`git diff --check` 通过。
- **未验证。** 新工作流尚未在远端 GitHub Actions 或干净 Python 3.13.9 runner 上执行；本轮未重建模块/App、未运行桌面 smoke、安装器或真实业务交互。未读取或修改既有未跟踪目录 `plugins/pocket-port/`，没有 Git 提交、推送、标签或发布。

## 2026-11-03 发布结果 · OpenDesk 0.20.1、塔防 0.9.5、虚拟伙伴 0.8.2

[OpenDesk 0.20.1](https://github.com/utxnimda/OpenDesk/releases/tag/v0.20.1) 仅随附[塔防山贼助手 0.9.5](https://github.com/utxnimda/OpenDesk/releases/tag/modules%2Ftower-assistant%2Fv0.9.5)。[虚拟伙伴 0.8.2](https://github.com/utxnimda/OpenDesk/releases/tag/modules%2Fvirtual-partner%2Fv0.8.2) 单独下载，可在「功能管理」导入并启用。三个版本均从干净提交 `9b1bd6edb128e6f8ae1173dd064b3022c53bcef5` 构建。App 的 6 个附件和两个页签各 4 个附件，共 14 个，经远端重新下载核对大小与 SHA-256。

- **构建与测试。** 完整 `npm run check` 的七组自动化测试合计 800 项通过。Rust 75 项通过。隔离数据根的原生核心和模块 smoke 通过，涵盖设置读写、worker 重启、初始随附清单、页签切换和失败恢复。

- **虚拟伙伴。** 以 0.8.2 独立包在隔离 Chrome 中运行冻结 worker，读取 0.7.0 保存的两条外出记忆。用本机模拟模型验证流式及历史消息的中文粗体、标题、列表、代码高亮和可选中链接。手动输入的来评与回复草稿重启后可恢复。B 站自动评论及收件箱自动回复已暂缓。

- **包内容。** 逐文件核对便携 ZIP 的 60 个文件、塔防包的 76 个条目和伙伴包的 69 个条目。解出 NSIS 载荷并核对 60 个应用文件。安装器内宿主和便携宿主相差 3 个字节，对应 Tauri 的 `NSS`／`UNK` 标记。未运行安装或卸载流程。

- **摘要。** 随附与独立塔防 SHA-256 均为 `e192b95c659de1c5be3564567fdbc9f9e5654c5147f40b728d06568955152d44`，虚拟伙伴为 `eeab07ccf244016739e4da76b1917788a15fc96d8f90aad5e969e51aad804017`。两个独立包均声明 Windows x64、hostApi 1、dataSchema 1。

- **远端 CI。** 主分支、App 标签和虚拟伙伴标签的 Check 首次通过。塔防标签的首次检查在 AI 工作台 `test_layout_endpoint_requires_auth_and_rejects_out_of_range_values` 测试中遇到 `ConnectionAbortedError [WinError 10053]`，本机 HTTP 连接中止。使用同一构建提交重试后，第二次 Check 通过。[main](https://github.com/utxnimda/OpenDesk/actions/runs/41594116109) · [v0.20.1](https://github.com/utxnimda/OpenDesk/actions/runs/41594410635) · [塔防首次](https://github.com/utxnimda/OpenDesk/actions/runs/41594410288/attempts/1) · [塔防重试](https://github.com/utxnimda/OpenDesk/actions/runs/41594410288/attempts/2) · [modules/virtual-partner/v0.8.2](https://github.com/utxnimda/OpenDesk/actions/runs/41594410651)

证据位于 `.local/release-20261103/` 的 `artifact-audit-*/audit-result.json`、`packaged-browser-result.json`、`download-verification-*.json`、`remote-content-verification.json` 和 `ci-results.json`。真实账号的付费模型调用、登录 B 站后的操作、游戏内视觉与长时间使用均未在此次验收中测试。

## 2026-11-03：虚拟伙伴 0.8.1 的回复排版、外出记忆和来评拟稿

使用实际页签包、冻结 worker、隔离 Chrome 和一份 0.7.0 测试档案完成验收。旧档案的两条外出记录首次在新版打开即出现在「记忆簿 → 外出经历」。使用本机模拟模型复现用户截图中的原句，流式阶段和最终消息中的“公开标题和简介”均显示为粗体，标题、列表、代码高亮可见，点击链接可选中实际地址。重新打开后历史消息继续按相同规则排版。

- 在「外出」中贴入一条测试来评并拟回复，确认归档的原话与未发布草稿重启后仍在。模型输入排除私聊测试词。未登录真实 B 站账号、未发送站内消息，未调用真实模型。用户确认使用普通账号，未提供开放平台权限。
- 完整 `npm run check` 重跑通过，包含 291 项宿主及页签前端测试、70 项伙伴后端测试。第一次运行时 AI 工作台的本机回环 HTTP 测试发生一次连接中断，重跑通过。记忆测试覆盖 139 条历史记录的分页与召回、忘记后保留去重标识、旧对话引用失效及迟到拟稿不会重新生成已清除记录。
- 独立页签包 `dist/modules/virtual-partner/0.8.1/virtual-partner-0.8.1.ndpkg` 为 10,074,510 字节，69 个文件，SHA-256 为 `140573d1ee7a2d21fb0380a3cf9a50ebd378a9c6c502e50fb283974e253dadd7`。本地 0.8.0 候选包保留；0.8.1 包含最终的回复记忆召回修正。证据位于 `.local/partner-brain-20261103/` 的 `check-final.log`、`build-final.log`、`packaged-browser-result.json` 和 `formatted-reply.png`。本轮没有重建宿主或修改个人档案，没有提交、推送或发布。

## 2026-11-03：虚拟伙伴 0.7.0 的 B 站外出（本地页签包）

在隔离 Chrome 的宿主 PackageFrame 中加载最终页签包，使用实际冻结 worker 和空白测试档案。先从界面点「外出一次」，匿名读取到视频 `BV19b4A6PECX` 的公开资料。开启自动外出并保持页签可见，一分钟后伙伴自行读取了另一个视频 `BV1mU4u6yEz5`。两条记录各有来源，本地 SSE 模拟模型各返回一条草稿。重启冻结 worker 后，两次阅读、关闭自动外出的选择和当天一次自动尝试的计数仍在；从聊天页询问最近的外出，回答下方显示了引用的来源。

- `npm run check` 完整通过，其中伙伴后端 65 项，宿主与页签前端 284 项。外出专项覆盖候选与详情的区别、重复请求、网络拒绝、模型失败、来源召回、跨日预算和重启。打包浏览器还实测了剪贴板受限时可选中草稿手动复制。
- 本地页签包位于 `dist/modules/virtual-partner/0.7.0/virtual-partner-0.7.0.ndpkg`，共 69 个文件，9,967,114 字节，SHA-256 为 `a2c30da1514b19dc441e0bdc2b27c5ebe7c59580c5ed650b1c88548b025b50be`。输入工作树含未提交改动，构建标记为 `dirty`。本轮未重建宿主、未在个人桌面实例中导入、未用真实模型账号推理、未登录 B 站或发表评论，未提交、推送或发布。
- 独立可见性用例给界面注入提前的到期时间。隐藏页签越过该时间没有触发调度；恢复显示后发出一次检查，真实 worker 按自己的持久化时间拒绝提前联网。实测记录位于 `.local/partner-outings-20261103/` 的 `check.log`、`build.log`、`packaged-browser-result.json` 和 `visibility-result.json`。真实站点读取与模拟模型推理分别验收。

## 2026-11-03：桌宠头像与逐帧取景（本地构建）

OpenDesk 0.20.0 向显式接入的页签提供只读桌宠帧，虚拟伙伴 0.6.0 增加圆形预览、拖动、缩放和逐帧选择。主程序的默认随附包仍只有塔防。由于共用模块 SDK 的构建输入变化，本地塔防包使用 0.9.4，原 0.9.3 归档保留。未进行 Git 提交、推送或公开发布。

- 使用最终宿主源码的 PackageFrame、实际桌宠目录、实际 0.6.0 页签包与冻结 worker，在 Chrome 156 的隔离实例中测试。无自定义头像时，阿宝／阿沐的默认头像与其待机首帧逐像素一致；停用桌宠后恢复名字首字，仍能手选目录中的角色。
- 阿沐骑行第 38/80 帧及思考视频第 71/145 帧可以定位。指针拖动与缩放改变取景，保存后页首、欢迎区与预览像素一致。切换桌宠与重启 worker 均保留自定义头像；恢复默认并保存后再次跟随。旧宿主能力缺失时，本地四帧 GIF 的末帧仍可裁剪、保存与重开。四个头像显示区域均核对为正方形和 50% 圆角。
- 独立解码验证覆盖静态图片、含独立封面的 APNG、带透明和局部更新的 GIF／动态 WebP。完整工程检查、Rust 75 项、Windows 便携 EXE 原生核心与模块生命周期烟测均通过。浏览器内的选帧和取景验收与原生通用烟测分开记录；未在个人桌面实例中替换运行程序或改动档案。
- 本地应用位于 `dist/OpenDesk-0.20.0/`，页签位于 `dist/modules/virtual-partner/0.6.0/`。页签 SHA-256 为 `ab0e6149aabb9059c85709e395e57d9b4d557b5137f8ac089ccdfd49c2f9546b`，程序与资料没有进入源码历史。证据在 `.local/pet-portraits-20261103/` 下的 `packaged-browser-result.json`、`check.log`、`rust-tests.log`、`smoke.log`、`module-smoke.log`、`host-final.log` 和 `partner-build.log`。

## 2026-11-14：游戏路径记忆与更新兼容范围（塔防 0.11.0 本地包）

- **已实现**：有效游戏目录或 `game.exe` 路径通过 `tower.directory.remember` 保存到宿主指定的模块数据目录，使用 schema 1、原子替换和串行写入；重启/升级通过 `tower.discover` 恢复。无效新路径不覆盖旧值，路径暂时不存在仍显示，配置损坏/未知版本或写入失败明确报告。没有数据目录时不写源码、当前工作目录或游戏目录。
- **规则审计与修复**：只读复制本机当前包，SHA-256 为 `46707bf56bc365f124bd6c7c6363ed8ba8d85f9f4cab183187c5dc5a2b61b2b5`。25 层声明新增备用装备/符文，已有城市、灵物和当前装备字段未移位。将原先全存档写入、提示和属性预览依赖缩小为实际字段映射及摆放/灵气规则，32 个摘要项在 10-31 和 11-14 包中一致；尺寸单独检查。职业表追加列及已核实对象末尾扩展不误报。伤害五个表达式正文/绑定、22 个采集动作正文不变，主伤害实际位置为 5976，工作为 6012–6015；碰撞条件、中毒计时祖先和变量定义作为完整新组合核验，旧组合继续支持，混搭拒绝。
- **源码、类型与自动化**：`git diff --check`、`npm run check` 通过，包括版本校验、Vue/TypeScript 类型和 108 文件架构检查。56 项版本、250 项主前端、Python 232 通过/1 项 Windows 符号链接权限跳过、123 项采集、46 项 AI 前端、133 项 AI 后端通过，共 **840 通过、1 跳过**。新增回归包含目录及可执行路径、跨工作目录/worker 重启/版本恢复、无效选择和写入失败保留原值、恢复时读取存档失败不丢路径、无关提示变化放行、字段重映射/未知尺寸拒绝、表尾追加和完整采集组合不可混搭。日志 `.local/tower-update-20261114/check.log`。
- **真实输入副本验证**：复制两目录的六个存档入口及索引，逐个读取前后核对来源摘要；实际尺寸均为 `2501×60×25`。三个槽各自读取到 270/268/245 个实体、706/709/454 件灵物，两目录对应结果一致。布局规划返回 ready，32 个去重图标全部读取成功，无警告。输入和审计记录仅在 Git 忽略的 `.local/tower-update-20261114`，未纳入源码或包。
- **构建与审计**：`npm run build:module -- tower-assistant` 完成，`dist/modules/tower-assistant/0.11.0/tower-assistant-0.11.0.ndpkg` SHA-256 为 `6f82c1ec6f724d005734a0e78854d73c1a7c28b8006178042dff98e365c6e6c8`。来源 `5527eb226708f3133c0d78fc6b0ee98bef7ac0f0`、`dirty:true`；76 个文件、15 个 RPC、内外清单、CRC、摘要及三份采集脚本与源码一致，无游戏文件、存档、个人配置或运行数据。证据 `.local/tower-update-20261114/audit0110/package-audit-0.11.0-1794619317326667300.json`。
- **冻结 worker**：新包接受带复制标记/引号的 `game.exe` 路径，退出并重新启动 worker 后恢复相同目录。随后 20 次 RPC 在独立副本上验证旧入口→模拟游戏更新→旧备份覆盖拒绝→原记录（含半写临时文件）归档→新入口安装，嵌入公式位置正确。工作输出、普通伤害、毒伤和历史明细快照复算通过；明细被 650 个后续事件挤出后仍可查看，错误原始公式位置中断统计且保留已有累计。额外仅改 JSON 空白的未知整包摘要可自动通过并正常安装/移除。测试副本存档、源包和页签产物摘要保持一致，worker 正常退出。证据 `.local/tower-update-20261114/frozen-1794619318096568200/evidence.json`。

**未执行／未验证**：未修改真实游戏包、存档、采集目录或当前个人包选择，未启动/关闭真实游戏。桌面导入、新版游戏实际画面与长时间实战采集未验证；本次构建和冻结 worker/合成事件结果不替代实战。宿主未改变，未重新构建 Rust/App/NSIS。未提交、推送 Git/SVN、打标签或发布 Release，保留既有改动和旧版产物。

## 2026-10-31：复制路径与残留采集临时文件（塔防 0.10.1 本地包）

用户提供的目录在 `D:` 前含 U+202A，导致原始路径的绝对路径检查失败；随后归档检查报“未知或缺失文件”。只读检查实际 `.opendesk-capture` 发现五个文件，其中 `.stream-83d472fc-e3a4-421a-af7c-65c89001f7a5.tmp` 为 1,679,142 字节，名称符合采集写入器生成规则，旧白名单却只接受四种固定名称。进程查询未发现运行中的 `game.exe`；首次 CIM 查询被沙箱拒绝，获准后仅重试只读查询，没有关闭任何进程。

- **已实现**：前端读取、统计、公式请求共用目录清理，编辑完成后输入框同步显示；Python 执行边界独立清理首尾空白、方向标记及成对引号，再校验。保留路径内部字符和原分段，不替相对路径猜盘符，不在采集检查前消除 `..` 或重定向。归档接受最多 32 个名称严格匹配写入器 UUID v4 的流临时文件，每个限 2 MiB，必须为普通无重定向文件；包括空文件/不完整内容在内，均纳入摘要与前后变化检查，整体原样归档，不解析为事件或删除。未知/缺失文件错误列出具体名称。采集三份脚本与 0.10.0 相同。
- **源码、类型与自动化**：`git diff --check` 通过；`npm run check` 的版本、主仓/AI 类型、107 源文件架构边界通过，56 项版本、247 项主前端、Python 222 通过/1 项 Windows 符号链接权限跳过、123 项采集、46 项 AI 前端、133 项 AI 后端，合计 **827 通过、1 跳过**。新增回归覆盖所有路径请求、编辑后显示、非法相对/网络路径、内部字符保留、临时文件保留及名称/类型/大小/数量约束、未知文件定位。日志 `.local/tower-path-archive-20261031/check.log`。
- **实际目录只读检查**：修复后的 `reinstallation()` 对用户当前五文件状态通过资格检查，返回 `semantic-v1`；没有移动、删除或写入真实游戏文件。不会将只读资格检查当作已经完成重装。
- **构建与包审计**：`npm run build:module -- tower-assistant` 完成，`dist/modules/tower-assistant/0.10.1/tower-assistant-0.10.1.ndpkg` SHA-256 为 `b30531ecfb8b17dc8c4c182b6f76ff8c214b21eb8287ad4171698fe4f6c16435`。来源 `5527eb226708f3133c0d78fc6b0ee98bef7ac0f0`、`dirty:true`；76 文件白名单、ZIP CRC、内外 manifest、14 个 RPC、脚本与源码一致，无真实资料或游戏资产混入。证据 `.local/tower-path-archive-20261031/audit0101/package-audit-0.10.1-1793388374452768100.json`。
- **冻结 worker**：20 次 RPC 使用带 U+202A 的目录，在独立副本模拟旧包安装、写到一半的临时文件、Steam 更新和归档重装。真正未知文件仍按名称拒绝；识别临时文件后归档所有旧字节，生成新版备份，旧包覆盖操作仍拒绝。工作/伤害/毒伤公式、明细淘汰后签名快照、错误公式位置拦截及未列入白名单的兼容更新继续通过。来源副本、复制存档和产物摘要不变，worker 退出 0。证据 `.local/tower-path-archive-20261031/frozen-1793388363782889300/evidence.json`。

**未执行／未验证**：未修改真实游戏、存档、旧采集目录、个人包选择；未启动游戏或进行实际画面、长期采集、桌面导入验收。未改宿主，未重跑 Rust 或 App/NSIS。未提交、推送 Git/SVN、打标签或发布 Release，0.10.0 及更早包保留。

## 2026-10-31：自动核验游戏兼容规则（塔防 0.10.0 本地包）

用户再次遇到“完整规则组合尚未核实”。原判定依赖七文件完整摘要，每次无关图集、编译编号变化也需要新白名单。本次只读复制实际游戏包，复制前后摘要一致；未执行游戏代码。发现对象新增/重排、公式编号移动、两个不参与读取的存档标志初始化变化、敌人末尾字段和两类军帐新增；主伤害和四个工作公式正文、输入绑定及采集动作语义保持一致。

- **已实现**：保留历史完整摘要路径，新增独立的存档/灵物与工作/伤害静态兼容契约。按类型解析表达式、对象、方法和属性引用，避免把编译位置当作规则；必要结构或正文改变仍拒绝并指出差异。当前实际位置写入安装入口并绑定本次 data/runtime 摘要；新事件携带稳定公式标识及实际 `sourceExpression`，旧签名快照保留原解释。版本为独立页签 0.10.0，hostApi/dataSchema 均为 1，宿主不变。
- **源码、类型与自动化**：`git diff --check`、版本、主仓/AI 类型及架构检查通过；`npm run check` 一次完整通过 56 项版本、243 项主前端、Python 217 通过/1 项 Windows 符号链接权限跳过、123 项采集、46 项 AI 前端与 133 项 AI 后端，合计 **818 通过、1 跳过**。覆盖引用重排、表格/图集变化、公式/输入/引擎变化拒绝、缺失/重复/越界数据、存档与采集独立判定、入口映射传递、原始位置不匹配拒绝；最后补齐公式详情 TypeScript 类型后再跑 `npm run typecheck` 通过。日志 `.local/tower-compat-20261031/full-check.log`。
- **本地只读副本**：当前包通过 147 项读取契约和 18 项采集契约，实际公式位置为 5630、5666–5669，人物/物品对象为 225/424。六份留存存档的归一化结果与旧规则一致，六次规划均返回 ready；1,115 个图标完成裁剪，存档使用的图标全部存在，无警告。所有输入副本摘要不变。证据 `.local/tower-compat-20261031/read-audit-1793383808086609600/evidence.json`。
- **构建与包审计**：`npm run build:module -- tower-assistant` 完成，`dist/modules/tower-assistant/0.10.0/tower-assistant-0.10.0.ndpkg` 的 SHA-256 为 `5bc095189151029530af28f5a3f6f224f06ce5e4942274761d2423d396a42acc`；来源 `5527eb226708f3133c0d78fc6b0ee98bef7ac0f0`、`dirty:true`。76 文件白名单、ZIP CRC、内外 manifest、14 个 RPC、三份采集脚本和源码一致，未混入游戏、存档、本机配置或运行数据。证据 `.local/tower-compat-20261031/audit0100/package-audit-0.10.0-1793384049091655100.json`。
- **冻结 worker**：19 次 RPC 在独立副本上完成旧包安装→模拟更新→拒绝旧备份覆盖→原记录归档重装；当前映射嵌入入口且不误报需更新。实际工作量、普通伤害、毒伤与逐次详情通过，650 条后继事件挤出原明细后签名快照仍可复算；错误原始公式位置中断统计并保留累计。另造一个只改 JSON 空白、没有任何摘要白名单的新包，自动检查和安装/移除通过。复制存档、来源游戏包和产物摘要不变，worker 退出 0。证据 `.local/tower-compat-20261031/frozen-1793384019874452600/evidence.json`。

**未执行／未验证**：未修改真实游戏、存档、已安装入口或个人包选择，未启动/关闭游戏；当前游戏实际画面、长期采集和桌面导入仍未验收。未改宿主，未重跑 Rust 或 App/NSIS。未 fetch/合并、提交、推送 Git/SVN、打标签或发布 Release，保留此前改动和不可变旧包。自动兼容针对已确认结构，不承诺任何未来规则改动都直接通过；Steam 替换包后仍需用户通过入口管理重新安装采集脚本。

## 2026-10-30：采集流访问拒绝修复（塔防 0.9.5 本地包）

用户报告读取游戏目录 `.opendesk-capture/stream.json` 时出现 `[Errno 13] Permission denied`。本机只读检查显示该文件允许读取，连续 120 次读取成功；这不能还原报错当刻的占用者。源码确认：写入端会原子替换流文件，读取或路径检查的一次访问拒绝此前会直接中断整个计时区间。

- **已实现**：仅对采集流读取、路径检查遇到的 `PermissionError` 进行有界重试，最多五次、累计等待 150 ms；持续失败给出文件名、系统错误码和权限/占用检查提示，保留已统计区间。成功重读仍执行完整身份、心跳、规则、数值与序号校验；缺文件、无效 JSON 和其他 I/O 错误不重试，不回放缓存或自动续接已中断区间。采集入口脚本未改变，已安装 0.9.4 入口时只需导入并选择新页签，重新开始计时。
- **源码、类型与自动化**：`git diff --check`、版本、类型、104 文件架构边界通过；56 项版本、243 项主前端、Python 210 通过/1 项 Windows 符号链接权限跳过、119 项采集、46 项 AI 前端、133 项 AI 后端通过，共 **807 通过、1 跳过**。`npm run check` 首次在 AI 本地回环连接遇到 Windows 10053；获准在沙箱外单独重跑 `npm run test:ai` 后通过，其余已通过子项未重复。新增六项回归覆盖临时打开/路径检查拒绝、持续拒绝、其他错误、恢复后序号缺失及真实 Win32 排他句柄；实际 CRT 读取呈现与用户相同的 errno 13。日志 `.local/tower-stream-20261030/check.log`、`check-ai-retry.log`、`tests-capture.log`。
- **构建与包审计**：`npm run build:module -- tower-assistant` 完成，输出 `dist/modules/tower-assistant/0.9.5/tower-assistant-0.9.5.ndpkg`，SHA-256 `56565503b4a28e5abe5cf77f2fa2e09053ff4a4ddf0f3e21590e1b8374fcbe8e`。来源仍为 `5527eb226708f3133c0d78fc6b0ee98bef7ac0f0`、`dirty:true`。76 文件白名单、ZIP CRC、内外 manifest、14 个 RPC、三份采集脚本与源码核对通过，无游戏或本机数据。证据 `.local/tower-stream-20261030/audit095/package-audit-0.9.5-1793369059232159200.json`。
- **冻结 worker**：在独立游戏包副本执行 11 次 RPC，使用真实 Windows 排他句柄制造读取拒绝；短暂占用恢复后继续计时且无重复，持续占用保留已有累计并中断，释放后必须显式重开，序号缺口仍被拒绝。复制包安装/移除后恢复原字节，源副本与产物摘要不变，worker 退出 0。证据 `.local/tower-stream-20261030/frozen-095-lock-1793369076686425000/evidence.json`。

**未执行／未验证**：未修改真实游戏、权限、存档、入口或个人包选择，未启动/关闭游戏；未在用户游戏中做长时间采集验收。未修改宿主，未重跑 Rust、App/NSIS 或桌面导入；本轮未 fetch/合并、提交、推送 Git/SVN、打标签或发布 Release，保留开工已有改动和旧包。

## 2026-10-30：同步主线并修复采集工作量与毒伤（塔防 0.9.4 本地包）

按用户要求 `git fetch origin` 后，main 从 `6689d23` 快进到远端 `5527eb226708f3133c0d78fc6b0ee98bef7ac0f0`，沿用宿主 0.19.3 与塔防 0.9.3 的 AI 只读方法。原 0.8.4 未提交改动先保存于 `.local/tower-metrics-20261029/pre-sync.patch` 与 `stash@{0}`，再恢复合并；manifest 和验证记录的冲突已逐项解决，恢复的代码与新修复均未提交。最终塔防源码与本地包版本为 0.9.4，保留此前不可变包。

- **已实现**：伐木、采矿、种植使用当次输入计算资源折算前工作量，排除资源等级采集率与直接资源奖励；原资源量/公式单独保留。转换只在接收处执行，已签名历史使用原会话的转换后快照。毒伤在游戏接受施毒覆盖时保存人物、技能、类型、公式与人物属性快照，每跳按保存来源归类；弱毒不覆盖，等强/强毒、到期、实例复用、多目标及嵌套调用按已核实游戏动作处理。详情区分工作量/资源数量、施毒时属性/当前属性。旧入口不能把资源数静默混入新的工作榜。
- **静态规则证据**：只读复制当前游戏包并确认复制前后 SHA 相同。新增 `audited-2026-10-29`，与 10 月 28 日包的完整事件表和运行时相同，变化为对象图集映射。18 个读取/布局函数、873 条存档写动作、34 条存档信息动作、六个工作计算函数以及毒伤相关动作/祖先条件均通过核对；1,115 个图标与六份留存存档副本读取/规划通过。证据在 `.local/tower-metrics-20261029/save-audit/`、`current-work-audit.json`、`capture-profile-1029-audit.json`。不执行游戏 JavaScript。
- **源码、类型与自动化**：最终 `npm run check` 通过版本检查、主仓/AI TypeScript、104 源文件架构边界、56 项版本测试、243 项前端、Python 204 通过/1 项 Windows 符号链接权限跳过、119 项采集、AI 前端 46 项和后端 133 项，合计 **801 通过、1 跳过**；`git diff --check` 通过。首次全量检查在主线新引入的 AI Markdown/高亮依赖缺失处停止；按原锁文件执行 `npm ci --ignore-scripts --no-audit --no-fund` 后完整重跑通过，锁文件未改变。首次沙箱下载遇到 EACCES，获准重试后完成。最终日志 `.local/tower-metrics-20261029/check-final.log`。
- **构建与产物审计**：独立 Vite/冻结 worker 构建完成，`dist/modules/tower-assistant/0.9.4/tower-assistant-0.9.4.ndpkg` SHA-256 为 `d69acdcdb9661aa55c9b672a404ce73876a57628cc1e327dfc6a72e3d4ed8bbb`。来源为上述主线提交、`dirty:true`，API1/schema1；内外 manifest、14 个业务方法、三份采集脚本与源码一致。76 文件白名单、ZIP CRC 与嵌套标准库清单检查通过，无游戏、存档、配置或本机数据。审计证据 `.local/tower-metrics-20261029/audit094/package-audit-0.9.4-1793290235303213800.json`。
- **冻结包验证**：在独立 `.local` 游戏副本中通过 **61 次 RPC、1,208 条合成事件、17 次预期 RPC 拒绝**。两次获得资源分别为 105 和 15，但相同工作输入都统计 1,000，合计 2,000；原资源公式、工作公式与跨会话历史快照均匹配。合成毒伤 2,250 计入魔法与持续伤害，保留原施毒技能，详情复算一致；JS 合成测试另覆盖实际接受/覆盖、弱毒、嵌套多目标和失效链路。游戏更新后归档重装、恢复当前包及历史明细淘汰后的公式读取继续通过；worker 退出码 0，输入/存档副本及产物摘要不变。证据 `.local/tower-metrics-20261029/frozen-094-history-1793290170369596200/evidence.json`。

**未执行／未验证**：没有导入/切换用户页签、修改真实游戏入口或存档，没有启动或关闭用户游戏；真实玩法中的逐次归属、数量和长时间性能仍需更新入口后验收。未修改宿主源码，未重跑 Rust、App/NSIS 构建或真实桌面透明窗口。此次 Git 操作为获取、快进与保留/恢复本地修改，未创建源码提交、推送、SVN 提交、标签或 Release。

## 2026-10-28：塔防 0.8.4 游戏版本适配（本地包，未发布）

本轮处理游戏更新后出现的“完整规则组合尚未核实”。宿主保持 0.18.0，页签新增 `audited-2026-10-28` 完整资源组，保持旧版本与未知组合拒绝规则。工作公式携带规则版本，避免新版修墙 `5622` 与旧版普通生产同号时被错误解释；旧四字段历史快照仍按原语义计算。新增显式 `tower.capture.reinstall`，旧记录整体归档后备份当前游戏包并安装，不将旧备份恢复到新版游戏。

- **静态审计与只读副本**：重新核实 18 个存档/布局函数的 1,640 处表达式引用、全体存档写动作及相关字段；14 个采集观察动作和四个工作返回动作、完整条件祖先、五份公式正文和输入绑定均已核对。六份存档归一化和布局分析通过，1,115 个图标按新图集裁剪后与基线一致；九份输入副本前后摘要不变。证据：`.local/tower-version-20261028/save-audit/` 与 `capture-audit/`。未执行游戏 JavaScript。
- **自动化**：最终 `npm run check` 通过版本检查、TypeScript、架构边界、56 项版本/打包测试、239 项前端测试、Python 190 项通过/1 项 Windows 符号链接权限跳过、71 项采集测试，合计 **556 通过、1 跳过**。采集包含 27 种规则/数据/运行时代码组合矩阵，以及原创 inject、runtime-worker、observer 的启动握手联测，游戏入口为合成 fixture。重装回归覆盖运行中、异常备份/目录、未知规则、并发变更、归档重命名失败及安装失败；缓存预热后新增未知文件/子目录会立即关闭重装入口。日志：`.local/tower-version-20261028/check-final.log`。
- **构建与独立审计**：`tower-assistant-0.8.4.ndpkg` 构建完成，SHA-256 为 `3ea31812cc4674aa0d9afd21039babd722d4917ba1b2825530a0036f565dc10f`。来源记录为基线提交 `6689d2383b2c58a9ef458a4a8b1f003a63132a16`、`dirty:true`；这是本地修复包，不是已提交的正式构建。内外 manifest、76 文件清单、12 个 RPC、三份采集脚本均与源码匹配，`hostApi:1`、`dataSchema:1`，未混入游戏资源、存档或本机数据。此前生成的本地 0.8.3 候选在完整链路检查中发现启动门禁遗漏，未交付、未激活；原产物保留不覆盖，以 0.8.4 完成修复和验收。公开 0.8.2 及其摘要保持不变。
- **冻结包 RPC**：打包后的 worker 在独立 `.local` 副本完成 **54 次 RPC、1,205 条合成事件、17 次预期 RPC 拒绝**，读取六份存档并返回布局分析。模拟旧版安装记录遗留后替换游戏包，旧恢复操作被拒绝；显式重装保留旧目录全部字节，新备份与当前包一致，移除后恢复当前新版。工作/伤害各 600 条后续事件淘汰旧明细后，原签名快照仍复算匹配；新版修墙 `5622` 正确计算，缺少新版规则绑定的流被中断。worker 退出码 0，包、输入及存档副本摘要不变。证据：`.local/tower-version-20261028/frozen-084-history-1793186682906529800/evidence.json`。
- **本机只读状态**：使用 0.8.4 冻结 worker 核对当前游戏，已识别为受支持的新包且没有采集注入，旧记录符合可归档条件；当次 `gameRunning:true`、`reinstallRequired:true`、`canReinstall:false`，因此必须由用户先保存退出后才能重装。该状态检查未读取存档，真实游戏包及四份采集状态文件前后摘要相同，未启动/关闭游戏。证据：`.local/tower-version-20261028/readonly-status-084-1793186770391022200/evidence.json`。

**未执行／未验证**：未替用户导入或启用 0.8.4、重装真实游戏入口或修改存档；新版真实玩法的事件归属、数值与长时间运行仍待用户重启采集后验证。未改 Rust/宿主，未重跑 Rust、App/NSIS 构建或原生透明视觉验收。未执行 Git/SVN 提交、推送、打标签或公开发布。

## 2026-10-29：公开发布 App 0.19.3、AI 工作台 0.4.4、塔防 0.9.3

用户明确授权创建 Release、发布 EXE／页签附件并提交推送 Git。最终源码和三个构建标签固定在干净提交 `92c22f21d21f5287e8acb515d1de4509ed1bec50`；`v0.19.3`、`modules/ai-workbench/v0.4.4`、`modules/tower-assistant/v0.9.3` 已原子推送，远端解析 SHA 一致。结果文档单独提交，不改变构建标签。

第一轮候选 App 0.19.2／AI 0.4.3／塔防 0.9.2 来自 `74a84d36674466d3cd9dbfd21ef427e6e0918003`，本地检查、构建和 smoke 通过，但发布前 CI 检出 AI 终态快照竞态和两个 Windows 短路径测试错误。因此该轮没有创建标签或 Release，旧字节、暂存目录及失败日志保留。修复让 `run()` 与终态事件写入共享服务锁；新增回归人为暂停最终事件，旧无锁实现被该测试明确检出，修复通过。Cursor 测试只规范化预期路径，没有放松运行校验。

| 检查 | 实际结果 |
|---|---|
| 最终完整工程检查 | 版本、类型、架构通过；56 版本／分发、237 宿主前端、166 框架 Python、38 采集、46 AI 前端、133 AI Python，共 676 项通过 |
| Rust 宿主测试 | 75 项通过；零失败／跳过 |
| 构建与冻结运行 | Tauri release、NSIS、便携包及两个正式页签构建通过；AI 冻结身份、带认证 HTTP、静态 UI 与排空退出通过，未发起模型请求 |
| 原生核心 smoke | 最终 EXE 的前端、IPC、设置往返、worker 启停／重启通过；独立测试根 `.local/smoke/20261029-201858-534` |
| 原生模块 smoke | 导入、升级／回退、不兼容拒绝、UI 失败恢复、迟到会话拒绝与选择持久化通过；独立根 `.local/module-smoke/20261029-201904-490-87c121fe`，旧 fixture baseline 实际为 1.0.6，未纳入发布 |
| 分发审计 | 便携 60 文件、AI 73 条目、塔防 76 条目；包内外 manifest、干净来源、冻结 Python 模块归属、AI 8 项依赖通知及 NSIS 生成输入摘要通过；App 只随附塔防，与独立包字节相同 |
| 远端发布核验 | 三个公开非预发布 Release；App 为 latest。重新下载 App 6 个附件、AI 4 个、塔防 4 个，14 个大小与 SHA-256 全部一致，11 条校验和记录全部通过 |
| CI | 构建提交 main、App 标签、塔防标签均首次通过；AI 标签首次运行在非法 Content-Type 拒绝测试出现 Windows HTTP `WinError 10053`，唯一一次失败作业重试通过。四项最终均成功。保留首次日志，本地同一 HTTP 测试套件额外 10 轮共 80 项通过；未据此声称该偶发传输问题已在生产代码中修复 |
| 未执行 | 安装器编译载荷解包、干净机器安装／卸载、发布者数字签名、全部模型真实推理、系统剪贴板逐字节检查、真实游戏透明叠加及长时间稳定性；不能用构建和 smoke 冒充这些验收 |

安装器 SHA-256：`d98c735c5d1525e5272716b39f4ed281f768605933999dd7fc4947f9629c8dc9`；便携 ZIP：`ed870449f3e2dd9d404d350b54d51efcbc4b72dd868a6f5b4ff0e1c159ca4014`；AI 包：`6e83e2f5bd877ed490ea0c48fd359cb87307d7e38e4f1ce12e9439ec07c6c6c6`；塔防包：`5f94831ef3952937873c3a3c41e53a74f4a201d475eac9b12a82774f3f6b246a`。

本机部署工作台、测试台二进制、外部导入包、配置、聊天库、凭据、游戏／存档及原视频均排除；构建从显式源码白名单收集资源，未扫描个人插件目录。没有更改个人页签选择或游戏文件，也没有执行 SVN/P4 提交。旧运行包保留在 `.local/release-20261029/previous-build`，被 CI 拦截的候选保留在 `candidate-0192` 与既有不可变模块／暂存目录。本轮未启动新的个人主窗口。

本地证据：`.local/release-20261029/check-final.log`、`rust-tests-final.log`、`build-final.log`、`build-ai-final.log`、`core-smoke-final.log`、`module-smoke-final.log`、`artifact-audit-20261029T121906Z-6882e52d/audit-result.json`、`download-verification-{app,ai,tower}.json` 与 `ci-release-results.json`。原始失败、回归证明和重试记录均保留。直接下载链接见[下载索引](downloads.md)。

## 2026-10-29：完成本地替换与源码提交

用户明确要求替换本地新包并提交 Git。启动前确认没有 OpenDesk 进程，重新核对昨日候选摘要及文件清单；将原 `dist/OpenDesk` 完整保留到 `.local/local-switch-20261029/previous-build/OpenDesk`，再把已验证的 0.19.1 候选放回原启动路径，并通过既有便携打包脚本复核 60 文件清单、记录本地构建收据。

通过正常桌面上下文启动，实际进程 PID 14060、路径 `dist/OpenDesk/OpenDesk.exe`、产品版本 0.19.1、摘要 `0e624547d1b2c9453c9e9e7179a4aeb5dad128d704a9347c567ac658cdf4706b`。功能管理已导入并选择 AI 0.4.2，摘要与候选一致；默认随附塔防 0.9.1，用户仍选择原有的 0.8.2，没有自动切换其他页签。

原生页面确认重复面包屑/成功版本横条消失，主工作面连续铺满；实际拖动侧栏从 238 到 338 px 成功，随后保留用户自行调整的 422 px。原有会话仍可见，实际旧回复的列表及行内代码按 Markdown 呈现；此轮没有发送模型推理。系统剪贴板复制仍未单独做原生字节验收，不将浏览器复制按钮的成功提示作为该项证明。

更新前后宿主设置、其他页签选择、私有部署工作台注册信息摘要全部一致，AI 0.4.2 选择/摘要一致。新进程 frontend.ready、桌面宠物就绪和正常响应检查通过，启动日志无 error。复用昨日完整工程 675 项检查、服务保护回归及原生隔离烟测证据，今天核对产物字节一致并补齐正常用户实例验收。

提交范围审查为 30 个已跟踪修改和 70 个新增文件（其中 AI 目录 64），均属于 AI 插件、通用工具/凭据接口、塔防只读适配、宿主 UI、版本、测试和文档。未发现真实凭据、聊天数据库、私有部署源码或生成包进入候选；`dist`、`.local`、`.tools`、`workspaces`、`runtime` 忽略规则有效。本轮只执行本地 Git 提交，不推送、不创建标签、不发布 Release。现有二进制保留提交前 `6689d2383b2c58a9ef458a4a8b1f003a63132a16`、dirty:true 的真实构建来源，源码提交不会把旧包改称干净构建。

本轮证据位于 `.local/local-switch-20261029/`：`launch.json`、`portable.log`、`build-receipt.log`、`preferences-before.json`、`preferences-verification.json`、`startup-verification.json`。10-28 候选构建与预览记录保留如下；其“待切换”描述为当时状态。

## 2026-10-28：单层模块工作面、可调侧栏与 Markdown（候选构建）

本轮按截图调整宿主与 AI 组合界面。新候选为宿主 0.19.1（core.workbench 0.8.1、core.module-packages 0.8.1）、AI 0.4.2、随附/独立塔防 0.9.1；当时全部未提交或公开发布。当时正常运行的便携路径 `dist/OpenDesk` 仍是 0.19.0。已请求用户从托盘正常退出；替换前发现 PID 43020 仍在，移动保护明确拒绝，没有移动或覆盖旧目录。以下候选构建、独立烟测和浏览器结果不能代替 10-29 的用户实例切换验收。

宿主模块页移除重复面包屑，PackageFrame 就绪后移除重复版本状态横条；加载/失败保留。二次元模块外卡边距/圆角清除，品牌区保留风格快捷入口。二次元与薄荷的设置、功能管理和宠物选择等内容面板/内层卡片/控件圆角分层收敛，玻璃风格的矩形结构保持。AI 同时清除 SDK 默认 20 px body 内边距，侧栏与聊天区直接组成主工作面。

AI 侧栏支持 pointer capture 拖动、方向键/Shift/Home/End、双击/Enter 复位与 Esc 取消。后台保存 180–480 px 整数，默认 238；窄窗口临时夹宽不写回，≤700 px 回到抽屉布局。布局查询与保存拒绝未知/损坏记录。Markdown 使用锁定 markdown-it 15.0.3 与 highlight.js 11.12.0，转为白名单 Vue 结构，支持标题、列表、引用、表格、行内代码、显式语言高亮和复制按钮；模型 HTML 不执行，远端图片不自动加载。代码/表格独立横滚，长内容降级保留完整原文。依赖许可随最终 AI web 资源附带。

| 检查 | 实际结果 |
|---|---|
| 完整工程检查 | 版本、类型与架构边界通过；56 项版本/分发、237 项宿主前端、166 项框架 worker、38 项采集、46 项 AI 前端、132 项 AI Python，共 675 项通过。最后布局异常写保护另跑服务回归通过 |
| 组合浏览器 | 真实 App、PackageFrame、SDK、AI wrapper/UI 使用三个独立本机来源及合成适配器。七种风格均没有重复成功版本条，宿主内容/包容器/AI body padding 为 0，尺寸和滚动范围一致；设置薄荷面板实测 16 px |
| 侧栏交互 | 实际 pointer drag 238→358 px，方向键到 350 px；消息草稿保留，重新加载后仍为 350 px。临时布局偏好仅写入合成服务 |
| 回答渲染 | 实际 DOM 验证标题、嵌套列表、表格、行内代码与高亮关键词；无 script/img 节点。复制按钮收到 Clipboard API 成功结果，但 Browser Use 虚拟剪贴板没有暴露页面写入，因此未证明系统剪贴板字节；原生复制仍待验证 |
| 浏览器操作边界 | 跨两个来源的 iframe 可观察但自动点击/键盘工具报目标失效；独立 AI 文档交互通过。没有用脚本修改页面隐藏状态冒充操作成功 |
| 宿主构建 | Tauri release 与 NSIS 成功，候选便携包 `dist/OpenDesk-0.19.1` 已独立组装，不替换正在运行的旧目录 |
| 原生隔离烟测 | 新 target/release 宿主 IPC、设置往返、worker 启停/重启通过；模块导入、版本更新/回退、失败恢复、旧会话拒绝及持久选择通过。使用独立数据根，旧用户实例继续运行 |
| AI 冻结包 | 0.4.2 类型/Vite/PyInstaller、冻结身份/HTTP鉴权/静态UI/排空通过。0.4.0、0.4.1 验收候选保留，最终包另出版本，不覆盖字节 |
| 范围审计 | 新便携目录 60 文件，默认仅塔防 0.9.1；与独立塔防包字节相同。AI 包 73 条目，含依赖许可。没有私有部署工作台、测试包、真实聊天/凭据或本机索引进入交付候选 |

候选摘要：宿主 EXE `0e624547d1b2c9453c9e9e7179a4aeb5dad128d704a9347c567ac658cdf4706b`；NSIS `9697f07c2334da7cc4d37354b1ec19e64b0187ac8f7e7452e4139b7c2cbfa979`；塔防 0.9.1 `b5083fa9bb7f99653d0d300ae7e9b31be9b03ab5bcfc4a844c83756f3f9dd397`；AI 0.4.2 `a7fb9bd22234a7ef046c1077433c34f0200f00e95177d7b49ea863d756d9b217`。模块来源为 `6689d2383b2c58a9ef458a4a8b1f003a63132a16`、dirty:true。

证据位于 `.local/ai-layout-20261028/`：`check.log`、`service-final.log`、`host-build.log`、`ai-package-0.4.2.log`、`smoke.log`、`module-smoke.log`、`shell-matrix.json`、`interaction-evidence.json`、`delivery-audit.json` 及各预览截图。尚待正常用户实例切换、原生拖动/回答/复制验收与最终数据摘要比较；未执行干净机器安装、发布或 Git 提交/推送。

## 2026-10-28：隐藏不可用工作区（AI 0.3.1）

用户在 0.3.0 原生验收时要求不可用工作区不再显示。0.3.1 在树状投影完成目录合并后过滤不可用项，连接默认目录或旧对话引用不会把失效目录重新加回侧栏；两个工作区选择入口也仅列可用目录。后台注册和历史数据不删除，目录恢复可用后刷新可重新显示。目录存在但代理连接暂时离线的历史仍可阅读，不冒充可执行的新任务。

Vue 类型检查、32 项前端及 129 项 Python 检查通过，共 161 项；新增回归验证失效目录即使有历史/默认目录引用也隐藏，恢复后原会话重新出现。版本检查、前后端构建、冻结 worker 身份/HTTP鉴权/排空及实际包清单审计通过。原生应用已选择 0.3.1，侧栏显示 7 个可用 Codex 目录和 9 个可用 Cursor 目录，不再显示上一版的灰色失效目录；Codex 选择框同样只有 7 个可用目录。其他功能保持原版本，原生证据为 `native-hidden-workspaces.json` 与 `native-ai-0.3.1.png`。

最终包 `dist/modules/ai-workbench/0.3.1/ai-workbench-0.3.1.ndpkg`，10,197,661 字节、72 条目，SHA-256 `f435a410fa95941fabe977642381199cfd382754f28e1fc03bc43ca2d327f0ce`。宿主仍为原 0.19.0；0.3.0 原包保持不可变。证据在 `.local/ai-agents-20261028/` 的 `check-0.3.1.log`、`package-0.3.1.log`、`package-audit-0.3.1.json`、`preferences-verification-0.3.1.json`。没有额外模型推理，没有提交、推送或公开发布。

## 2026-10-28：Agent 工作区树、连接健康与模型参数（AI 0.3.0）

用户要求移除失效/重复 Codex 选择、选择模型实际参数，并将左侧组织为 Agent 类型 → 工作区 → 对话。此轮仅更新 AI 页签及文档；宿主仍为已有 0.19.0，不重新打包或修改其他插件。

本地连接在进入页签、恢复焦点和实际执行边界检查。严格匹配当前用户官方 Codex 版本目录的失效路径可解析到同安装根的当前程序，任意手填失效路径不回退。相同 Agent、实际程序及默认目录用 duplicateOf 合并新任务入口，原连接/历史不删除；已有选择失效则清空选择并保留草稿，不自动把内容转给另一提供方。官方升级路径保持同连接身份后，修改名称/默认目录仍可保存。

模型目录返回每模型参数描述。Codex effort 与 serviceTierForTurn 使用本机协议实际值，Standard 显式传 default，Fast 传 priority；缺省继承在界面单独标识。Cursor 协商 parameterizedModelPicker，通过 session/set_config_option 设置模型和参数，再核对返回实际值；不能仅拼新 variant ID。参数由后台目录及执行进程双重校验，目录缓存同时绑定工作目录，过时结果不能写回；查询直到缓存写回完成都计入安全排空。

工作区合并手动登记、连接默认目录、OpenDesk 对话目录和原生目录。Codex 使用 project/list；Cursor 只读 ACP session/list 的 cwd，以及 App 白名单目录字段/数据库唯一固定的最近工作区 metadata key；不读取聊天正文、凭据或加载外部会话。工作区树按类型和规范化路径合并，空目录折叠、已有对话/当前目录展开；单连接来源放在提示内。新增手动目录只写本插件数据。兼容添加 workspaces 表及可选字段，dataSchema 仍为 1。

| 检查 | 实际结果 |
|---|---|
| 类型与回归 | Vue 类型检查、31 项前端和 129 项 Python 检查通过，共 160 项；版本检查及 diff 空白检查通过。新增覆盖健康/去重、历史绑定、模型参数、目录来源、缓存失效、查询排空和草稿不重定向 |
| Codex 实际目录 | 旧官方路径自动修复后成功读取 8 模型；各模型 effort 取自目录，6.1 Sol 等提供 low 至 ultra，Luna 等最多 max；8 项都提供 Standard/Fast。project/list 读取 11 工作区 |
| Cursor 实际参数 | 32 项模型目录中 26 项提供参数。使用真实参数化 ACP 将指定模型 reasoning/fast 设为所选值并核对，恢复原值、确认拥有进程退出；此轮没有发送推理。App 与 Agent 目录去重合并为 14 个工作区 |
| 服务集成 | 隔离临时 Store 实测旧路径修复、重复身份保留、两提供方目录、模型参数验证与持久化、手动目录；查询后活动数为 0，安全排空完成 |
| 浏览器 | 生产包装页/SDK/UI 通过 49 种风格配色组合，参数与草稿保留、页面无额外横纵溢出；完整工作区树、无效/重复项过滤、旧会话继承值、模型参数修改与手动添加目录通过，640 宽参数区可用 |
| 冻结包 | 0.3.0 前端/PyInstaller 及冻结 worker 身份、HTTP 鉴权、静态页面和排空检查通过；72 个 ZIP 条目、CRC、内外 manifest 和文件范围审计通过 |
| 原生应用 | 已导入并启用 0.3.0；自动读到工作区树，Codex 顶层仅一个有效新任务连接，旧官方路径提示已找到更新程序；模型选择器显示真实档位，Ultra/Fast 可选择并显示用量说明，随后恢复 Low/Standard，没有发送消息 |
| 范围与数据 | 原有两条会话继续保留。升级前后宿主设置、其他页签选择与私有部署工作台注册摘要一致；保留本轮开始时的 anime/sand 外观。包中无工作区索引、真实聊天、凭据、私有页签或 Cursor CLI |

最终包 `dist/modules/ai-workbench/0.3.0/ai-workbench-0.3.0.ndpkg`，10,197,665 字节，SHA-256 `056b2eb9002063b26a0940c78b7cc1b65e84d86a7d1e28d63d6f6328fe3474cd`。来源仍为 `6689d2383b2c58a9ef458a4a8b1f003a63132a16`、dirty:true；宿主 EXE 摘要仍为 `b9b2ecb4b0410c42a8904372c8545e2649655662256427eda17fbda9d82e0385`。

证据在 `.local/ai-agents-20261028/`：`check-final.log`、`version-check.log`、`package.log`、`package-audit.json`、`live-registry.json`、`ui-matrix.json`、`ui-interactions.json`、`preferences-verification.json`；Codex 实测在 `.local/ai-codex-20261028/model-parameters-live.json`，Cursor 参数实测在 `.local/ai-refinement-20261028/cursor-cli/parameters-workspaces-verification.json`。新参数没有逐模型实际推理，本轮未重跑全套宿主 Rust 测试或干净机器安装；程序存在、目录返回、参数被接受和模型推理额度分别判断。没有 Git 提交、推送、标签或公开发布。

## 2026-10-28：Cursor 接入、Codex 模型与工作区、聊天界面整理（AI 0.2.1）

此次只更新 AI 独立页签，宿主继续使用原本地 0.19.0。修复模型 datalist 按当前文本过滤候选、已有会话只能显示固定模型的问题，改为完整目录选择器、显式刷新和手填；回合间换模型由后台确认，运行中拒绝修改。Codex 空路径自动发现已安装 CLI；旧显式路径失效不静默换程序，另存新的自动发现连接并保留原会话绑定。模型/工作区查询同样计入后台活动和进程清理，关闭过程不会漏掉查询进程。

Cursor 使用官方 Agent CLI 的 ACP，先确认 Ask 模式和具体模型，再发送消息；仅一次性审批，未知交互拒绝。真实验证发现 CLI `--list-models` 的 270 个命令行别名不能直接用于 ACP，改读 `cursor/list_available_models` 的 32 项结构化目录；保留完整配置 ID，无参数模型也附 `[]`。全部拥有的 ACP 启动加入官方 `--disable-auto-update`。CLI 是本机依赖，不装入页签包；没有改写 Cursor IDE，也没有复制认证文件。

Codex 工作区来自本机 CLI 已实现的实验性 `project/list`，仅目录查询启用实验协议，不扫描聊天或私有数据库。不同平台绝对路径、UNC 和已移动目录显示为不可用；不因远程项目使本地列表整体失败，不探测网络共享。界面参考 Codex 的会话侧栏、正文和底部输入结构，移除装饰星形、宣传标题和重复卡片，复用 Lucide 图标及 OpenDesk 颜色/材质。原生验收修正了隐藏 iframe 初次加载时的窄屏判断，以及切换连接后旧模型数量提示残留；0.2.0 候选原字节保留，最终另发本地 0.2.1 包。

| 检查 | 实际结果 |
|---|---|
| 类型和自动化 | Vue 类型检查通过；21 项前端及 92 项 Python 测试通过，共 113 项。覆盖完整模型目录、回合间模型切换、目录权限边界、关闭等待、Cursor/Codex 协议及失败/取消/清理重试 |
| Codex 实机 | CLI 0.165.0-alpha.1.2 返回 8 个模型；project/list 返回 11 个工作区、7 个本机目录可用。本轮 Codex 未执行真实推理 |
| Cursor 实机 | 官方 CLI 2026.10.22-27dcf5f 登录后返回 32 项 ACP 模型；32/32 ID 均经真实 session/set_model 接受。最小 Ask 推理完成，回答含 Cursor Auto 路由提示及 OpenDesk connected；没有工具审批，独立空目录不变，拥有进程退出码 0。逐项模型选择检查没有额外推理 |
| 浏览器 UI | 生产包装页/SDK/UI，49 个风格×配色组合同步，语义文字色和强调色与宿主一致，草稿保留，页面无额外横纵溢出；操作图标几何居中。920/640/480 宽设置面板保持在视口内 |
| 冻结构建 | 0.2.1 类型/Vite/PyInstaller 构建和冻结 worker 身份、HTTP 鉴权、静态页面与排空检查通过。ZIP CRC、72 项实际文件清单、内外 manifest、版本和摘要通过 |
| 正常原生应用 | 功能管理导入并选择 0.2.1，原会话仍显示；保存 Codex 自动发现和 Cursor 连接，冻结包分别读到 8 与 32 个模型，工作区列表可用。最终侧栏在隐藏页签显示后恢复桌面布局，切换连接清除旧数量提示 |
| 数据与范围 | 升级前后设置、其他页签选择及私有部署工作台注册信息摘要一致；保留 anime/sakura 外观。没有部署工作台、测试包、会话、凭据或官方 Cursor CLI 混入产物 |

最终包 `dist/modules/ai-workbench/0.2.1/ai-workbench-0.2.1.ndpkg`，SHA-256 `181f426b5b5300977b1c2c0d4dbf7e56ccf230fbfe2875268f3f058fd234eecf`，10,168,547 字节；来源 `6689d2383b2c58a9ef458a4a8b1f003a63132a16`、dirty:true。宿主 EXE 摘要仍为 `b9b2ecb4b0410c42a8904372c8545e2649655662256427eda17fbda9d82e0385`。测试模型目录不证明每个模型都具有账号推理额度，也没有逐个推理；Cursor 当前为 Ask 模式，尚未接入 OpenDesk 动态插件工具。API 推理、全套宿主 Rust 回归和干净机器安装未在本轮重跑。

证据：`.local/ai-refinement-20261028/` 的 `check-0.2.1.log`、`package-0.2.1.log`、`package-audit-0.2.1.json`、`ui-matrix.json`、`ui-responsive.json`、`preferences-verification.json`，以及 `cursor-cli/model-selection-verification.json`、`cursor-cli/final-verification.json`；Codex 目录实测在 `.local/ai-codex-20261028/live-evidence.json`。旧 Cursor 命令行别名检查和修正前失败证据保留原义，不冒充最终模型目录结果。预览浏览器/服务已关闭，窗口尺寸覆盖已恢复。没有 Git 提交、推送、标签或公开 Release。

## 2026-10-26：AI 风格完整跟随宿主（AI 0.1.4）

用户指出宿主切换风格后 AI 面板仍为薄荷。确认 0.1.2 的包装页仅转发 theme，漏掉 uiStyle；AI CSS 又以自己的薄荷/绿黑色板覆盖宿主。此次仅修改 AI 页签的外观链路与样式，宿主仍为已有 0.19.0，没有重建宿主或修改其他业务、凭据与会话格式。

包装页初始片段和带 source/origin/nonce 校验的实时消息现同时传递 theme、uiStyle、surfaceEffects；监听风格独立变化及材质属性，iframe load 后补发当前状态。内层不再固定薄荷颜色，直接复用宿主主题、风格和材质来源，并对七种风格适配密度、圆角与表面。消息只更新样式属性，不重载 iframe 或后台。实际渲染还修正了紧凑侧栏标题换行。

| 检查 | 实际结果 |
|---|---|
| AI 回归 | Vue 类型检查、18 项前端/外观契约测试和 54 项后台/代理/凭据测试通过；包括初始值、只切风格、预览回退、非法消息和伪造来源拒绝 |
| 浏览器真实渲染 | 使用生产模块 SDK、包装页和 AI UI 的本地合成宿主，49 个风格×配色组合均同步，正文/强调色与宿主语义变量一致，草稿保留，包装页仅载入一次；最终品牌标题单行 |
| 小窗口 | 860×620 下七种风格设置面板均位于视口内，连接草稿和聊天草稿保留，body 无横向/纵向溢出；640 宽度的抽屉边界通过；取消预览恢复 simple/light |
| 打包 | AI 0.1.4 独立包完成类型、Vite、PyInstaller、冻结程序身份/HTTP鉴权/关闭检查，72 条目；0.1.3 构建候选保留，不覆盖已有同版本产物 |
| 原生应用 | 通过正常功能管理导入并选择0.1.4；首次打开即匹配当前 Codex/light。真实设置中保存 Cursor，返回已打开AI面板观察到紧凑样式与原草稿；随后恢复 Codex/light，草稿仍在，再清除本次临时草稿，没有发送消息 |
| 数据与范围 | 旧0.1.2包保留；数据schema仍为1，原本地Codex连接仍可见；没有模型请求、没有私有插件或运行数据进入包。最终数据摘要核对保存在本机证据中 |

AI 包 SHA-256 为 `9222406a342bed1596c9a44b0fe5d9b3dcd00ab7f7e6baea7c27a58efb88e8e1`；源码来源仍为 `6689d2383b2c58a9ef458a4a8b1f003a63132a16`、dirty:true。宿主 EXE 摘要保持 `b9b2ecb4b0410c42a8904372c8545e2649655662256427eda17fbda9d82e0385`。原生验收后进程已关闭，因此最终偏好校验与运行状态分开记录，不将已关闭实例报告为仍在运行。

证据位于 `.local/ai-style-sync-20261026/`：`check.log`、`package-0.1.4.log`、`package-audit.json`、`final-matrix.json`、`browser-results.json`、`native-codex.png`、`glass-dark.png`、`anime-sakura.png`、`preferences-verification.json`。浏览器页面仅含合成消息；原生截图是已安装的AI页签。预览页和服务已清理，临时浏览器尺寸覆盖已恢复。未执行真实模型推理、重新发布或全套宿主Rust回归；本轮没有Git提交、推送或Release。

## 2026-10-26：AI 工作台第一阶段（本地 0.19.0 / AI 0.1.2）

用户确认方案后授权先更新最新 OpenDesk，再开始第一阶段实现。源码从 `23b8658` 快进到远端最新 `6689d2383b2c58a9ef458a4a8b1f003a63132a16`（0.18.0 正式基线）；随后新增宿主可选只读工具能力，开发宿主版本为 0.19.0，AI 独立包 0.1.2，塔防工具适配 0.9.0。本轮没有创建 Git 提交、推送、标签或 Release。所有开发产物真实记录 dirty:true，不能当作新的干净公开发布包。

AI 包提供 API 连接/动态模型、Responses 与 Chat Completions 流式适配、SQLite 会话、Windows DPAPI 密钥、取消与状态、Codex App Server 及审批。宿主工具目录/原生授权绑定完整工具快照与目标版本、摘要、代次，首期仅支持已打开目标的无参数只读工具。塔防导出当前统计摘要，既不启动采集也不读取任意路径。Cursor、WorkBuddy、通用 MCP 适配和可写业务工具尚未实现，Codex 本期不使用 OpenDesk 动态工具列表。

| 验证 | 实际结果 |
|---|---|
| 源码与类型 | 最终 `npm run check` 通过：56 版本/分发、237 宿主前端、166 Python、38 采集脚本、14 AI 前端、54 AI 后台/代理/凭据测试，共 565 项 |
| Rust | 最终 75/75 通过，与源码检查合计 **640 项**；包括授权快照漂移、排队调用关闭、真实双线程准入竞争、关闭重试与退出幂等 |
| 构建 | 0.19.0 Tauri、NSIS、60 文件便携包通过；App 仅随附塔防 0.9.0。AI 0.1.2 另行冻结与打包，72 条目、10,132,855 字节 |
| AI 冻结程序 | 烘焙身份、精确 capabilities、静态页面、无凭据 API 拒绝、带凭据状态访问与 prepareShutdown / runtime.shutdown 通过；没有真实推理 |
| API 协议 | 本机合成 HTTP/SSE 服务覆盖模型发现、两种协议文本/工具往返、未授权调用拒绝、取消、异常/空完成/截断、重定向不携带密钥；不是生产模型服务验收 |
| Codex | 23 项假 app-server 及真实 Windows Job 回收测试；对本机 CLI 只做真实 model/list，返回 7 个模型；未读取原有聊天或发起推理 |
| UI | 本机模拟 API 浏览器验收连接保存/Key 清空、模型、流式、取消中/已取消、审批、错误、历史；1280×720 和 860×620 无 body 双向溢出，聊天只有消息区滚动，graphite 可读 |
| 宿主原生回归 | 最终核心 smoke 与模块导入/升级/回退/失败恢复 smoke 通过，测试实例正常退出 |
| 真实工具闭环 | 在独立数据根通过真实 Tauri UI 导入并启用 AI 0.1.2，打开真实塔防 0.9.0；先在原生授权框选“否”，模型模拟服务的越权请求被拒绝；再明确授权，API→AI 后台→宿主→同一塔防 worker→模型模拟服务往返成功 |
| 工具结果证据 | 共 3 次本地 Responses 请求（1 次拒绝探针 + 2 次正常工具循环），仅 1 次 tool_request / tool_result。来源版本及摘要与塔防包一致，返回 configured:false、eventCount:0、state:idle，未伪造战斗数据或启动采集；宿主错误数 0 |
| 正常使用环境 | 开发宿主经 Explorer 启动 PID 59128；正常界面导入/选择/启用 AI 0.1.2，配置本地 Codex 并实际显示 7 个模型。没有填入真实 API Key、没有发送聊天。框架设置、除新增 AI 外的既有页签选择及部署工作台登记摘要保持一致，宠物就绪 |
| 包范围 | AI 包内外 manifest 一致，PYZ151项仅含7个AI业务模块；不含塔防或私有部署业务、测试fixture、数据库、DPAPI凭据或用户配置；6项UI/包装资源和8项AI/凭据语义字节码与最终源码一致 |

主要摘要：

- 最终 `OpenDesk.exe`：`b9b2ecb4b0410c42a8904372c8545e2649655662256427eda17fbda9d82e0385`。
- `ai-workbench-0.1.2.ndpkg`：`a535403a23349c63e5d22c5a3d0291b89813541787925e433a492f7379168f71`。
- `tower-assistant-0.9.0.ndpkg`：`fe9606967a061408097b291839a02861e036bca6c165ac79ceaf208e0d4bfd18`。

原生回归发现并修复重复 shutdown 被误判为“正在关闭”的问题；增加成功后幂等返回、进行中拒绝以及失败/取消可重试测试，最终原生回归通过。另补充已有会话不能更换提供方地址/代理程序的限制，同 endpoint 的重命名和 Key 轮换仍允许，保存连接会撤销旧工具选择授权并清空模型缓存。AI 0.1.0/0.1.1 候选保留，本次实际安装0.1.2，不覆盖同版本包。

旧 0.18.0 正式便携目录保留于 `.local/ai-stage1-20261026/previous-build/dist/OpenDesk/`。隔离测试使用 `.local/ai-native-20261026-frontend/data/`，其中仅有塔防和AI；测试宿主正常关闭，模拟服务只按已核对命令/PID/启动时间清理。原生控制子任务曾授权超时，主会话随后通过正常原生UI完成导入、选择与授权，没有直接改写注册表或绕过审批。

本机证据：`.local/ai-check-delivery.log`、`.local/ai-rust-delivery.log`、`.local/ai-host-build-delivery.log`、`.local/ai-package-0.1.2.log`；`.local/ai-stage1-20261026/{package-audit-0.1.2.json,core-smoke-final.log,module-smoke-final.log,startup-verification.json,launch.json}`；`.local/ai-native-20261026-frontend/{verification.json,model-evidence.json}`；`.local/ai-ui-preview/{browser-results.json,chat-1280.png,approval-860.png,connection-error-860.png,graphite-860.png}`。原生画面通过工具观察，未保存成上述浏览器截图；浏览器截图明确使用模拟接口。

未执行真实 API Key 推理、Codex 实际模型推理、干净机器安装/卸载、长时运行或公开 CI；安装器未签名。当前可直接在已打开的AI页签选择Codex模型，或新增自己的API连接。使用塔防只读工具需由用户在功能管理选择0.9.0并打开；既有固定0.1.4选择保持不变。操作说明见[AI 工作台](ai-workbench.md)。


## 2026-10-26：App 0.18.0 / 塔防 0.8.2 正式交付

用户授权源码提交、推送及 App／塔防两个 Release 后，从干净提交 `036ba0ace3583cbff410a0ae1155b46a44386e13` 构建正式 App 0.18.0 与塔防 0.8.2。0.8.2 与下方本地 0.8.1 功能一致，使用新版本保留旧 dirty 产物、来源和摘要；本节记录新产物的独立验证，下方所有历史结果仍保留当时版本与执行范围。

- **源码、类型与自动化**：`npm run check` 通过，版本/分发 56、前端 235、Python 164（163 通过、1 项 Windows 符号链接权限跳过）、采集 38，合计 **492 通过、1 跳过**；TypeScript 与 101 文件架构边界检查通过。Rust **66 项通过**。后台、采集及测试提交范围审阅未发现真实资料、令牌、本机用户路径或游戏原始素材；测试使用合成数组、临时 ZIP 和生成像素。
- **源码与 CI**：构建提交已推送，远端 `v0.18.0`、`modules/tower-assistant/v0.8.2` 标签与本地内容一致。源码通过 `git push` 推送；两个附注标签因 Git 端点连接失败改由 GitHub API 创建，远端标签对象 SHA 与本地一致；没有覆盖历史标签。[主线 Check](https://github.com/utxnimda/OpenDesk/actions/runs/40222991290)、[App 标签 Check](https://github.com/utxnimda/OpenDesk/actions/runs/40224196320)、[模块标签 Check](https://github.com/utxnimda/OpenDesk/actions/runs/40224217963) 全部成功。
- **正式构建与暂存**：App 前端、框架 worker、Rust/NSIS、便携包及独立塔防构建完成，`dist/app-build.json` 与正式清单均记录上述提交及 `dirty:false`。App 只随附塔防 0.8.2；独立包与 App 随附包字节一致，包内 76 文件，`hostApi: 1`、`dataSchema: 1`。App 6 个、模块 4 个附件分别暂存于 `dist/releases/app/0.18.0/`、`dist/releases/modules/tower-assistant/0.8.2/`。
- **实际载荷审计**：便携包 62 个文件均匹配构建收据；模块 76 个文件与允许清单、内外 manifest 和三份已审阅采集脚本一致。提取 NSIS 的 62 个应用文件中，61 个与便携包字节一致；主程序仅有 Tauri 包类型标记 `UNK` → `NSS` 的 3 字节差异，归一化后完全一致，其余 6 个为已核对工具链的安装器支持文件。没有游戏、存档、采集流、备份、runtime、便携本机标记、fixture、私有包或真实配置。7-Zip 对 NSIS 指令报告 `BadCmd=13`，本次仅验证提取载荷，未执行或验证全部安装命令。证据：`.local/release-20261026/staged-payload-audit.json`。
- **核心原生 smoke**：`.local/smoke/20261026-024958-918` 通过，覆盖前端挂载、IPC、设置往返、worker ping／重启／停止。
- **模块原生 smoke**：首次进程退出 0 但没有生成结果报告，不计为通过；使用新目录重跑 `.local/module-smoke/20261026-025445-039-130ba047` 通过，覆盖真实 iframe/worker、独立测试根的导入/切换/拒绝，以及第二视图与主页面共享 worker、关闭不重置、重开代次、主包切换撤销。报告 `visualTransparencyVerified:false`，不证明游戏上的透明视觉效果。
- **冻结包 RPC**：0.8.2 worker 在独立 `.local` 测试副本内完成 **35 次 RPC、1,204 条合成事件、16 次预期拒绝**。工作和伤害各经历 600 条同组后续事件，原序号无快照查询明确拒绝，带快照返回原会话、原人物、原数值及匹配公式；篡改载荷/签名、错误会话/序号/版本均拒绝，新会话后仍可解释原快照。worker 退出码 0，测试副本恢复、源副本及合成存档摘要未变。首轮本地 fixture 文件替换发生占用冲突，仅在 `.local` 工具加入有界重试后重跑通过，没有产品代码改动。证据：`.local/tower-formula-20261026/frozen-082-history-1792954280069668000/evidence.json`。
- **远端交付**：App 与塔防两个 Release 均已公开（非草稿、非预发布），App 保持最新入口。App 6 个附件和模块 4 个附件均已重新下载，大小及 SHA-256 与本地审核暂存一致；8 条校验清单、便携包内部 62 个文件、模块内部 76 个条目均通过，内外 manifest 及随附/独立包一致。证据：`.local/release-20261026/remote-verification-018-082-1792955454300606700.json`；下载来源另由 `.local/release-20261026/remote-app-metadata.json` 与 `remote-module-metadata.json` 记录。 下载入口见[下载索引](downloads.md)。旧 App、塔防公开版本和 0.8.1 等本地不可变包均未覆盖。
- **本机状态与未执行项目**：本轮不改变个人版本选择、运行目录、游戏采集入口或真实存档；不以此前观察到本机 0.8.1 运行推断目前仍在运行。没有执行 SVN 提交、安装器安装/卸载、真实游戏的透明叠加视觉验收或长时间性能测试。真实工作/命中归属、数值及新字段覆盖仍遵循下方各项验证边界，不能由合成事件或公开发布替代。

| 正式产物 | SHA-256 |
|---|---|
| `tower-assistant-0.8.2.ndpkg` | `6ac145c18c7caf5de865894a50b50866322ef544bfb935f55d171c79ac3a2bad` |
| `OpenDesk_0.18.0_x64-setup.exe` | `156bdad3cf8f454c498e4660a25c2aa126c6e225117d7a92a0aacaf09aaaa198` |
| `OpenDesk_0.18.0_windows-x64_portable.zip` | `21f0cce384bcd2106980df4935d1c2cf700182ffc17d8b0033ee0e25c80040e0` |

## 2026-10-26：塔防助手 0.8.1 逐次明细公式快照修复

用户已选择 0.8.0，明确反馈底部「逐次明细」的工作与伤害详情仍提示事件已淘汰。0.7.1 的修复只覆盖汇总格按分组读取最近事件；底部历史行仍只按序号查后台缓存。复现确认：最旧可见事件在后台只新增一条后就可能淘汰；带人物资料时 256 KiB 容量会先于 500 条数量生效。暂停前端列表没有冻结后台缓存，首次点击或关闭后重开都会失败。

0.8.1 给已显示事件附带 `detailSnapshot`，原样 JSON 载荷绑定原会话、序号、公式输入及当时人物资料，由所属目录的统计实例作 HMAC 校验。点击传回快照后仍由 Python 既有算法复算，前端不实现第二份公式；缓存淘汰不再使已取得的明细失效，也不改读同组最新事件。快照读取不切换采集目录、不轮询或改变累计，同实例新计时可读原会话快照；进程或目录实例释放后明确失效。旧无快照接口继续严格校验原会话和后台保留序号，畸形或篡改快照不降级。

- **源码、类型与自动化**：`npm run check` 全部通过，版本/分发 56、前端 235、Python 164（163 通过、1 项 Windows 符号链接权限跳过）、采集 38，合计 **492 通过、1 跳过**；TypeScript、101 文件架构边界及 `git diff --check` 通过。前端新增工作/伤害暂停列表后淘汰、首次点击、反复关闭重开、新会话原次读取，以及回包身份/金额/时间/原输入不符、畸形快照、迟到响应和最近事件精确重试测试。后端新增验签先于解析、跨目录只读、实例淘汰、错误会话/序号及 RPC 参数边界回归。
- **传输与数值边界**：实际协议最大测试响应为 1,720,991 字节（上限 2,097,152），富人物资料及长目录请求为 15,467 字节（上限 65,536）。载荷单独限制为 12 KiB UTF-8，未扩展后台历史容量。根代理另用真实 Node `JSON.parse`/`JSON.stringify` 往返 `1e20`、`0.1`、`-0.0` 场景后验签复算通过，避免对跨语言重新序列化后的浮点对象直接签名。容量证据：`.local/tower-ranking-20261026/snapshot-frame-budgets-1792952162536510500.json`。
- **独立构建**：`npm run build:module -- tower-assistant` 通过，构建器冻结 worker 身份、非法请求及退出检查成功；包含 76 文件，SHA-256 为 `5b45168cfa814489ff9e98e79cfe907f65088e4a921fc5399078df6a6a7b10e1`。来源仍为 `53628a5f63a03846853a8224388288a9fb75f58e` 加未提交改动，`hostApi: 1`、`dataSchema: 1`。0.8.0 原包摘要核对未变，不覆盖既有版本。 包内 76 个普通相对路径文件逐项审计通过，规范化清单与 0.8.0 一致，三份采集脚本与 0.8.0 及当前源码字节一致，没有游戏包、存档、配置、事件流或工作区数据。审计记录：`.local/tower-formula-20261026/package-audit-0.8.1.json`。
- **冻结包 RPC**：最终 0.8.1 worker 在独立 `.local` 目录完成 35 次 RPC（含 16 次预期拒绝），处理 1,204 条合成事件；工作 #1 和伤害 #2 分别经历 600 条同组后续事件后，普通序号查询明确拒绝，有快照查询返回原会话、原人物和复算一致的公式；篡改载荷/签名及错误序号/会话/版本均拒绝，新会话后仍可准确读取原快照。最大 RPC 响应 594,058 字节，worker 退出码 0、无清理错误。仅使用既有审计原包副本、不可执行 game.exe 占位和合成存档，测试副本恢复原包，源副本、合成存档和待交付包摘要均未变。证据：`.local/tower-formula-20261026/frozen-081-history-1792952272288921600/evidence.json`。
- **用户环境只读核对**：registry 已选择 0.8.0；真实游戏内 inject、observer、runtime-worker 三份脚本与当前源码逐字节一致，本次修复无需重装游戏采集入口。只读核对安装元数据与三脚本，没有写入游戏或读取真实存档。

**未验证／未执行**：尚未替用户导入/启用 0.8.1，原生桌面实际点击与真实玩法长时间运行未验证；本轮未改宿主，未重跑 Rust、宿主/NSIS 构建或透明窗口测试。未启动/关闭用户游戏或宿主，未修改采集入口、真实游戏、存档或 runtime 选择，未提交、推送 Git/SVN、打标签或公开发布。

## 2026-10-26：塔防助手 0.8.0 紧凑多榜与透明条形榜

用户确认主页面「紧凑表格」与透明窗口「游戏条形榜」组合后实施。工作按多选类型各建一榜，展示最近一次实际输出、次数与累计；战斗支持多选力/物理、智/魔法、敏/穿刺及未知，合并为一个榜或按属性、职业分榜。两处使用模块内共享的只读排行计算，筛选后的完整人物集合决定累计及占比，再截取 Top N；条形宽度始终相对本榜最大累计量。头像、固定人物/公式详情、整数完整输出及四位有效数字中文单位保持可用。

- **源码、类型与自动化**：`npm run check` 通过，随后界面审阅修正的最终前端回归为 18 文件、228 项全部通过；版本/分发 56、Python 155（154 通过、1 项 Windows 符号链接权限跳过）、采集 38，合计 **476 通过、1 跳过**。最终 `npm run typecheck` 与 `git diff --check` 通过；本轮完整检查中的 101 文件架构边界通过。回归覆盖多选全选/清空、未知类型、筛选后的占比分母、分榜稳定键、Top N、上下文参数边界、打开时传递筛选、切换工作/战斗的合法排序，以及固定详情保留。末次仅修正透明窗网格行高，又通过 22 项透明窗交互回归和类型检查。
- **实际 Vue 浏览器验证**：使用明确标注的 4 个合成人物、10 个工作类别及 652 条合成事件，未连接真实游戏。主页面在 1280 像素容器中三列、1024 像素中两列，窄到 320 像素时控制区正常换行；透明窗宽屏多榜、440/320 像素单列可读。修复固定高度透明窗十榜时网格行被压缩导致重叠的问题，实际浏览器复测确认内容撑开并滚动。验证工作类型多选、力与敏合并累计 `382,444,170` 与主页面到透明窗的筛选传递、属性分榜、工匠/术士职业多选分榜及排序数值显示。工作公式固定 #1 后新增 600 条事件并取消该工作榜，详情仍保留；人物快照 #649 在新会话和模拟断线时仍保留，断线明确提示沿用上次结果。浏览器无控制台错误。证据位于 `.local/tower-ranking-20261026/`，截图 `main-compact-boards.png`、`overlay-multi-boards.png` 均是合成数据界面，不是游戏截图。
- **独立页签构建与审计**：`npm run build:module -- tower-assistant` 通过，构建器完成冻结 worker 身份、非法请求及正常退出检查。0.8.0 含 76 文件，SHA-256 为 `029d956aac11f69bf116fad7c2d02270c4ed251d2a55f9ea48c3f434c583d1d5`；内外 manifest 一致，`hostApi: 1`、`dataSchema: 1`，来源 `53628a5f63a03846853a8224388288a9fb75f58e` 加未提交改动。逐项核对清单、ZIP CRC 与安全路径，未发现运行数据、真实资料、游戏包、存档或备份；三份采集脚本与 0.7.1 及当前源码逐字节一致。0.7.0、0.7.1 既有包保留。审计证据为 `.local/tower-ranking-20261026/package-audit-080-1792951009065600000.json`。

**未验证／未执行**：本轮未修改宿主，未重跑 Rust、宿主/NSIS 构建或原生窗口测试，沿用前述 0.18.0 宿主及通用第二视图验收；本机模块选择核对仍为 0.7.0，0.8.0 未自动导入或启用。真实游戏上的透明视觉、逐次输出和长时间运行尚待实测。未启动/停止用户游戏或宿主，未修改真实游戏、存档或采集入口，未提交、推送 Git/SVN、打标签或公开发布。

## 2026-10-26：塔防助手 0.7.1 公式读取修复与本机宿主升级

修复汇总格的状态快照与点击之间出现新事件时，旧序号从滚动明细和分类最近缓存同时淘汰，导致无法查看工作或攻击公式的问题。汇总格按会话、人物及工作类型或攻击类别/技能原子读取「读取时最近一次」事件，再固定实际返回的序号、人物与公式；读取成功后的重试及历史明细始终严格对应原序号，不用新事件替代。完整数字模式中的输出、累计、DPS 和平均输出四舍五入为整数，公式原始项、倍率与后台计算保留精度。

- **源码、类型、自动化**：`npm run check` 通过，版本／分发 56、前端 200、Python 155（154 通过、1 项 Windows 符号链接权限跳过）、采集 38，合计 **448 通过、1 跳过**；TypeScript、101 文件架构边界与差异检查通过。新增回归覆盖 600 次伤害造成淘汰后同组工作更新、点击触发刷新、分组／会话身份、成功后固定序号、换目录与改选后的迟到响应，以及完整数字整数显示。本轮未改 Rust，未重跑 Rust 测试或宿主构建，宿主使用上一条 0.18.0 构建和验证记录。
- **独立页签构建**：`npm run build:module -- tower-assistant` 通过；0.7.1 包含 76 文件，SHA-256 为 `b3af5f56cbab23d5ef33d4075d554bcca8a53d2973e849b8fa728c75e7d07052`，来源为 `53628a5f63a03846853a8224388288a9fb75f58e` 加未提交改动。0.7.0 等既有包保留，不覆盖同版本产物。
- **冻结包 RPC**：实际解包运行 0.7.1 worker，23 次 RPC、1,203 条合成事件通过；500 条保留容量下，工作最近事件 #602 与攻击最近事件 #1203 均返回正确人物、数值及匹配公式，已淘汰的历史 #1／#601 明确拒绝；错误组、旧会话、参数混传与缺少会话均拒绝。仅使用 `.local` 中已审计的游戏包副本，新建不可执行 `game.exe` 占位和合成存档；测试原包恢复、源副本与合成存档摘要不变，worker 退出码 0、无清理错误，没有访问真实游戏或存档。证据：`.local/tower-fixes-20261026/frozen-071-1792949019430221600/evidence.json`。
- **本机宿主部署**：确认没有相关宿主／worker 进程后，把常用 `run/OpenDesk` 从 0.17.0 整套更新到已验证的 0.18.0。来源、暂存及安装后 62 文件逐项符合 `dist/app-build.json` 的大小和 SHA-256；旧 63 文件（含便携标记）完整备份并核对原摘要。快捷方式和便携标记逐字节不变，继续使用原 `runtime`；模块 registry 前后 SHA-256 均为 `68ec60b99005f25bb8254b374bdeb4d1e5241f7414d10e9f3e8dc5ad269c2cd9`，选择仍为 0.7.0。未启动／停止用户应用或游戏。证据：`.local/tower-fixes-20261026/host-upgrade-20261026-012040-c05a6a64.json`。
- **布局状态**：正式页面与透明窗排行布局未修改。工作多类型独立榜单、战斗按属性／职业分榜或合并多选仅提供会话样式草案，等待用户确认后实施。

**未验证／未执行**：0.7.1 尚未导入或激活用户工作台；更新后的常用宿主尚未启动验收，游戏上的透明叠加视觉及真实逐次工作／战斗输出仍待实测。本轮没有改动游戏采集入口、真实存档或运行数据，没有执行 NSIS 安装、Git/SVN 提交、推送、打标签或公开发布。

## 2026-10-26：OpenDesk 0.18.0 / 塔防助手 0.7.0 透明排行榜本地候选

新增 `core.module-packages` 0.7.0 的通用第二视图契约，以及 `tower.statistics-overlay`：透明无边框窗口借用当前模块会话，提供置顶、拖动、调整尺寸和独立关闭。模块自行展示排行榜、筛选、背景不透明度和人物快照；框架不导入塔防业务，不接收任意页面 URL。关闭第二视图不停止 worker，主模块关闭、停用或切换版本会撤销对应窗口。旧宿主不提供可选 `surface` 能力，页签明确提示需升级宿主，基本统计继续兼容。

排行支持工作／战斗、人物名称或编号、职业、单一输出口径、累计量／DPS／次数／平均单次排序、Top 5／10／20／全部和隐藏零输出。伤害类型与攻击类别使用互斥口径，不从独立边际汇总伪造交叉统计；占比按 Top N 截断前的完整筛选结果计算。数字可切换完整值和四位有效数字中文单位，工作不显示 DPS，战斗次数明确为命中数。

- **源码、类型、自动化**：`npm run check` 通过，版本／分发 56、前端 192、Python 150（149 通过、1 项 Windows 符号链接权限跳过）、采集 38，合计 435 通过、1 跳过；TypeScript 与 101 文件架构边界检查通过。后续仅按独立视图标识隔离页面边距／高度并放大文字，已再次通过类型检查。Rust `cargo test` 66 项全部通过，`cargo check`、格式检查及 `git diff --check` 通过。新增测试覆盖可选 SDK、代次／身份／参数边界、后台慢请求不阻塞关闭与拖动、迟到结果拒绝、Top N 前占比、加权单次均值、旧宿主提示、失败保留结果和人物快照。
- **构建及范围审计**：`npm run build:module -- tower-assistant` 和 `npm run build` 成功，生成独立页签、NSIS 安装器及 62 文件便携目录。App 仅随附塔防 0.7.0，没有混入测试台、外部导入包或本地数据；旧 0.17.0 构建目录已完整移入本机备份，用户运行目录未替换。独立页签含 76 文件，SHA-256 为 `5cb377cf63e5f5a8977f916debad2eb9a28912581322d593c9cbf594f6171215`；NSIS 为 `0a4d35d7de7e582f08ef97dbde19e96647bb91d9a96df9c377177549f0bb304d`；便携宿主 exe 为 `690731750db2c15b9211516b9e2c43d4b241f87115d2e1ab3c1106af60250610`。来源如实为 `53628a5f63a03846853a8224388288a9fb75f58e` 加未提交改动，不声称正式发布。
- **冻结页签**：实际解包运行 0.7.0 worker，核对所有文件、冻结身份与三份采集脚本。603 条合成事件的工作／伤害公式复算一致，600 次伤害后最新工作仍可解释，错误会话被拒绝，正常退出码 0。真实旧入口正确提示需要更新，真实 `package.nw` 和 8 个存档摘要未变，测试副本已恢复。证据为 `.local/module-surface-20261026/frozen-1792944940008176800/evidence.json`。
- **浏览器展示**：正式 Vue 排行组件以明确标注的 652 条合成事件验证四位数字、排行、技能口径与人物组合筛选、DPS、空结果以及固定人物详情。半透明背景、头像和更大的主数值通过截图检查；预览为 `.local/module-surface-20261026/transparent-ranking-preview.png`，没有把浏览器底图当作游戏实测。
- **真实桌面链路**：从最终便携构建运行隔离 `--module-smoke`，沿用既有测试台包，不重新生成同版本异摘要 fixture。真实第二窗口 iframe 成功调用同一 worker，PID／token 一致；关闭保留 worker、重新打开使用新 generation、主包换版关闭窗口、无边框、可调整大小及置顶均通过。其余模块切换、非法包保留、旧会话拒绝、UI 失败恢复也通过，宿主退出码 0，自有 worker 无残留。报告为 `.local/module-surface-20261026/native-smoke-desktop-20261026-002118/data/module-smoke-result.json`。这项检查使用测试台验证通用链路，报告的 `visualTransparencyVerified` 明确为 `false`。
- **测试环境故障与边界**：第一次测试因与当前 OpenDesk 共用 WebView 配置目录而报 `0x800700AA`；独立配置目录在受限启动环境下仍卡于应用初始化之前。核对路径和启动时间后仅停止该测试进程，最终在沙箱外使用独立应用数据与 WebView 数据目录重测通过，没有改动产品代码来吞掉错误。成功退出日志含 WebView 注销窗口类的收尾警告。用户原有 `run/OpenDesk` 进程保持运行，真实游戏未启动、停止或更新。

**未验证／未执行**：游戏画面上的透明叠加视觉、真实游戏中新增字段与逐次输出归属、长时间性能、NSIS 的实际安装／升级及跨机器运行。未替用户升级宿主、选择新页签或安装新游戏采集入口；新字段仍需退出游戏后按页面流程移除旧入口、安装新入口并重启。

本轮没有 Git/SVN 提交、推送、标签或公开发布。版本通过 `version:prepare` 维护，历史与既有包保留；构建、浏览器展示、通用原生窗口和实际游戏玩法分别记录。

## 2026-10-25：塔防助手 0.6.1 人物统计、工作公式与固定详情

本轮按人物整理工作与战斗统计：工作每种类型一列，突出最近一次实际工作量与次数，并保留完整累计；战斗显示头像、职业、力（物理）／智（魔法）／敏（穿刺）分类、完整伤害与 DPS，以及普攻、技能和持续伤害的命中明细。当前采集没有可靠的施放身份，因此显示命中次数和平均每次命中伤害，不把多目标命中次数冒充技能释放次数。人物详情与公式使用明确的事件快照，快速刷新或更早记录被淘汰不会自动关闭已打开详情；简写数字使用千、万、亿、兆、京及四位有效数字，后台计算保留原精度。

0.6.0 本地候选构建后，复核发现最新事件缓存按展示名称分组，会让不同技能的持续伤害或同名攻击互相覆盖。0.6.1 将战斗缓存键改为人物、攻击类型与技能 ID，工作仍按工作类型；保留 512 组／2 MiB 限制，并覆盖滚动明细淘汰后的解释回归。0.6.0 产物保留，不用另一摘要覆盖同版本包。

- **源码、类型和自动化**：最终 `npm run check` 通过：版本／分发 56、前端 175、Python 150（149 通过、1 项 Windows 符号链接权限跳过）、采集 38，合计 418 通过、1 跳过；TypeScript 与 96 文件架构边界检查通过。日志为 `.local/tower-metrics-20261025/check-final.log`。统计覆盖按人物分列、未知分类、完整工作量、命中与施放口径、固定详情、最新工作在大量战斗后仍可解释，以及实际 2 MiB 响应边界；检查不替代真实玩法验收。
- **规则与算术核对**：对两个已核验游戏 profile 的 8 个工作表达式进行 8,232 组真实隔离 JS 算术差分，全部与 Python 复算一致，包含零、小数、负固定增加量、超过 `2^53` 的数值及修墙取整顺序。两个 profile 的 14 个实际观测动作映射、参数与相关条件核对一致；`采集核心碰撞` 函数整体并不完全相同，不能把已观测边界相同描述成整函数相同。证据为 `.local/tower-metrics-20261025/work-differential-result.json` 与同目录 profile 比较结果。
- **构建与冻结包验收**：最终独立 `tower-assistant-0.6.1.ndpkg` 包含 76 文件，SHA-256 为 `2b31401c69b05a3375f5d034df7db4ca6aee072e9f0b139bc6baae01b6de2f38`，来源仍为 `53628a5f63a03846853a8224388288a9fb75f58e` 加 `dirty:true`。实际冻结 worker 处理 603 条合成事件，保留 367 条明细，工作及伤害公式均匹配；600 条战斗后最新工作快照仍可解释。真实游戏仍为旧采集入口，正确返回 `updateRequired:true`；真实 `package.nw` 和 8 个存档摘要未变。测试副本恢复原包，worker 退出码为 0。证据为 `.local/tower-metrics-20261025/frozen-1792943899229195100/evidence.json`。
- **真实引擎副本与界面检查**：新 observer 在无真实存档的游戏副本中启动，采集心跳推进且 `error:null`，测试副本随后恢复原包；证据为 `.local/tower-metrics-20261025/engine-check.json`。真实 Vue 页面用 652 条合成事件检查了汇总、人物详情、公式及数值简写，已固定的详情没有因持续刷新自动消失。游戏副本启动、合成事件界面与真实用户玩法是不同验收范围。
- **未执行与限制**：没有向用户工作台导入／启用 0.6.1，也没有升级真实游戏中的采集入口；尚未验收新增字段的真实工作／战斗数值、长时间运行和原生桌面人工交互。0.6.1 未执行宿主 Rust 或 App 安装器构建。本记录不代表随后开发中的宿主 0.18.0／塔防 0.7.0 透明第二视图已经通过验收。

本轮未提交或推送 Git/SVN，未打标签或公开发布；本地候选、已有安装包及真实游戏备份均保留。

## 2026-10-25：塔防助手 0.5.3 目录未填写时的采集状态修复

用户导入并运行 0.5.2 后反馈游戏已启动，却显示「未检测到游戏进程」和「安装采集入口」，随后确认页面没有显示游戏目录。旧前端把未取得响应的 `undefined` 当成否定状态；`tower.discover` 只检查程序父目录，独立安装的模块不会自动定位 Steam 游戏。实际 0.5.2 冻结 worker 显式传入正确目录后返回 `installed:true`、`gameRunning:true`、`state:connected`，说明本次问题不是入口丢失或要求先载入存档。只读核对个人选择及运行进程，当前用户页签已为 0.5.2。

0.5.3 在目录为空时展开输入，输入首字后保持展开，明确提示无需先载入存档；无响应、读取失败与后台未知状态不再显示为未安装或未运行。安装状态与进程状态独立查询，失败项为 `null`，保留另一项的已核实结果；状态不确定时禁止安装/移除。已安装明确提示无需重复安装。采集脚本与 0.5.2 完全相同，不改写真实游戏或存档。

- **源码、类型和自动化**：`npm run check` 通过，包括版本/分发 56、前端 163、Python 129（128 通过、1 项 Windows 符号链接权限跳过）、采集 32，合计 379 通过、1 跳过；TypeScript 和 94 文件架构边界检查通过。15 项统计前端测试使用真实编译 Vue 模板，覆盖空目录、初次请求、未知状态、失败后旧按钮不可执行、目录输入展开并保持；后端覆盖无存档/无事件时的状态、两项独立探测失败与恢复。后者使用模拟进程结果，与真实冻结包读取分别记录。
- **构建与冻结检查**：独立包 `tower-assistant-0.5.3.ndpkg` 含 76 文件，SHA-256 为 `0e8043e21328dcfd1b482277c3ebd07dd36d04c171f3930326abd375d7a227b0`，来源 `53628a5f63a03846853a8224388288a9fb75f58e` 加 `dirty:true`。实际解包核对所有文件、冻结身份、三份采集脚本与 0.5.2 包及真实游戏中入口一致。冻结 worker 在不同 cwd 对真实游戏执行只读状态查询，返回已安装、游戏运行中、采集已连接；非法目录请求后仍能正常响应，测试进程正常退出。两版检查期间游戏包、安装元数据、原始备份和 8 个存档摘要未变。证据位于 `.local/tower-status-20261025/qa-0.5.2-1792942055697612600/evidence.json` 和 `qa-0.5.3-1792942186108267300/evidence.json`。
- **未执行与限制**：未替用户导入/启用 0.5.3，未执行原生界面人工验收、Rust 检查或宿主安装器构建；本次不修改宿主。未开始真实工作/伤害计时，逐次输出和长时间性能仍待验收。游戏由用户启动，本轮没有启动或关闭真实游戏，没有安装/移除采集入口。

本轮未提交、推送 Git/SVN，未打标签或发布；保留 0.5.2 既有包，不覆盖同版本产物。

## 2026-10-25：0.5.1 采集入口黑屏故障与 0.5.2 修复

用户实际开启 0.5.1 采集入口后报告游戏启动黑屏。原 0.5.1 的自动化与合成 NW 检查没有覆盖真实引擎的相对资源请求，不能据其通过认定真实游戏可用。本次确认采集流停在引擎未初始化、序号和心跳均为 0；没有把这种状态显示成已连接。

用户确认退出后，按同路径进程检查、备份/安装包双摘要校验恢复真实游戏包。恢复后的 SHA-256 为 `0b70a8b1a45375275676e07159758a4ad723878f70a174a0b77ff63224949031`，8 个存档文件恢复前后摘要一致；保留原始备份，移除故障采集配置与流文件。恢复证据保存在 Git 忽略的 `.local/tower-black-screen-20261025/restore-evidence.json`，没有把令牌写入报告。

根因是将顶层 Runtime Worker 改成 Blob URL，改变了 Worker 的相对资源基准。真实引擎初始化通过 `fetch('data.json')` 请求资源；仅在 Blob 中 `import` 原 `workermain.js` 不会恢复该基准。独立 NW 0.82.0 对照中，同一模块在 Blob Worker 读取相对 JSON 报 `Failed to parse URL`，同目录文件 Worker 成功读取；二者的 `import.meta.url` 都是原模块地址，因此只检查导入路径不足以发现问题。

0.5.2 改用包根固定 `opendesk-capture-worker.js`，与原入口同目录；原引擎业务脚本保持原字节。新增初始化握手，在确认原入口导入前保留主线程持有的初始化消息和可转移对象，入口报错或握手超时回退原 Worker；观察器加载失败也继续启动原游戏并明确报告采集失败。安装器仅加入三份原创脚本，拒绝已有同名入口及缺失素材；旧安装记录仍可恢复，更新页签本身不会悄悄改写游戏内脚本。

- **源码与回归**：最终 `npm run check` 通过：版本/分发 56、前端 157、Python 126（125 通过、1 权限跳过）、采集 32，合计 370 通过、1 跳过，另通过 TypeScript 与 94 文件架构边界检查。首次检查发现动态导入不符合边界规则，已改为两个明确字面量导入分支后完整复跑通过，没有放宽架构检查。
- **真实 NW 0.82 对照**：最终脚本的正常启动、入口抛错和握手超时三场景均通过。相对 JSON、PNG、FontFace、WASM 正常加载，MessagePort、OffscreenCanvas 及原消息监听保持；异常场景原入口继续执行，采集明确报错且不伪造就绪。三份报告位于 `.local/tower-live-probe/black-screen-final-{normal,error,timeout}-result.json`，各自进程正常退出。
- **真实游戏副本引擎检查**：显式复制 20 个运行文件及原包，不复制真实存档；复制路径的 `game.exe` 使用同目录 cwd、命令行显式独立 `--user-data-dir`，后台启动。修复入口在真实游戏引擎中完成 WebGL 2 初始化，采集 `error:null`、`dropped:0` 且心跳持续推进；随后只结束本次复制路径、开始时间之后创建的测试进程，副本恢复原包，真实游戏包和 8 个存档前后摘要一致。证据为 `.local/tower-black-screen-20261025/real-game-qa/fixed-engine-check.json`。受限测试环境 Greenworks 加载有 EPERM 警告，此轮不代表 Steam 集成已验收。
- **可视测试限制及测试工具错误**：窗口截图接口多次超时，未取得标题画面的可视通过证据。一次尝试把独立数据目录写入仅 QA 包的 `chromium-args`，NW 弹出无法创建/读取目录错误，用户也观察到此测试错误；该方案已弃用，测试进程退出，QA 包恢复。它没有修改用户真实游戏包或存档；有效引擎检查最终使用的是前述命令行参数，不能将这次失败的可视测试写成通过。
- **构建与冻结验收**：独立 `0.5.2` 包包含 76 文件，SHA-256 为 `5ae959b4e2839e9c670521b19e173709d8194eb1fb4865a177fe40e3aa718650`，来源仍为 `53628a5f63a03846853a8224388288a9fb75f58e` 加 `dirty:true`。实际解包核对内外 manifest、冻结身份、11 个业务 RPC 和三份脚本字节；独立副本安装、原成员不变、CRC、统计、14 项公式及恢复通过。另用真实 0.5.1 冻结 worker 安装旧两文件，验证新 worker 拒绝覆盖、移除、三文件重装与再次恢复。测试 worker 正常退出，无残留；报告 `.local/tower-black-screen-20261025/frozen-qa/run-20261025-230343-8cbc27/evidence.json`。
- **用户游戏中的修复入口**：确认同路径游戏进程已退出后，用上述已验收的 0.5.2 冻结 worker 执行命名安装操作；核对新包三脚本与该构建一致，8 个存档摘要未变，原备份保留。安装后为 `waiting`，未主动启动用户游戏。证据为 `.local/tower-black-screen-20261025/fixed-install-evidence.json`。OpenDesk 当前所选页签仍为 0.5.1；窗口接口缺少点击坐标，未完成 0.5.2 页签导入/启用，不能用游戏内入口已更新代替页签已切换。

- **用户重启确认**：用户随后明确反馈「画面正常」，确认此前黑屏已消失。只读复核真实采集文件，规则为 r2，心跳已产生，`error:null`、`dropped:0`，说明该次启动采集初始化成功；检查时已未检测到同路径游戏进程，最后心跳约 14 秒前，不据此声称当前仍连接。事件序号为 0、无保留事件，本次确认仅覆盖正常启动与采集初始化，不替代实际工作/伤害数值验收。

本轮没有 Git/SVN 提交、推送、标签或公开发布；0.5.1 的既有包保留，不覆盖同版本产物。独立合成检查、真实游戏副本启动、冻结包及用户实例的验收分别记录，不能互相替代。

## 2026-10-25：塔防助手 0.5.1 工作与伤害统计候选

沿用 Git 主线 `53628a5f63a03846853a8224388288a9fb75f58e`，未合入本机 0.3.0。新增 `tower.output-statistics`、`tower.damage-explanation`：显式安装/恢复采集入口、从指定计时点累计完整工作与伤害、人物/类型汇总、最近 500 条事件和逐击 14 项公式及局部增益比较。工作输出 100 万、任务需求仅 1 万时记完整 100 万；真实工作观察目前不采有效进度，界面将其及溢出显示为未知。宿主仍为 0.17.0；未提交、推送、打标签、发布，未替换用户当前选中的页签。

- **源码、类型与自动化**：最终 `npm run check` 成功，包括版本/分发 56 项、前端 157 项、Python 123 项（122 通过、1 项 Windows 符号链接权限跳过）、采集脚本 24 项，合计 359 通过、1 跳过；TypeScript 与 93 文件架构边界检查通过。覆盖逐次完整输出、有效值未知、公式不匹配禁用比较、序号丢失/重复/回退、心跳中断、真实失败保留旧结果、安装备份与游戏更新保护、跨规则版本/公式索引混搭拒绝。`git diff --check` 通过。
- **游戏版本变化与审计**：初始候选 0.5.0 构建后，发现用户实际游戏包已在外部变化，旧白名单正确拒绝。静态比较确认 r2 的 9 个工作和 3 个伤害动作 SID、参数语义、27 个共同祖先条件及引擎入口不变；主伤害表达式从 5579 变为 5584，正文和 14 输入顺序相同。锻造完成后的自动出售分支不改变先前工作消费。新增独立完整规则组 `audited-2026-10-25-r2`，保留旧组，配置/备份记录/事件流/计时会话均绑定实际版本。
- **存档与图标兼容**：对 r2 只读核对 18 个依赖函数、23 层数组、图标 224/423 的身份与映射。6 个存档入口含两种实际内容，均与旧语义标准化结果一致；slot1 为 261 实体、582 件灵物（57 摆放/525 仓库），slot2/3 为 261 实体、573 件（58/515），职业与装备详情无警告。新旧 1,115 个图标全部解码且缩略图摘要一致，动态映射正确吸收物品图集坐标变化。当前样本规划为 1324.6 → 1786.1，证明最少 4 次实体移动。该验收区间内游戏包及 8 个存档文件摘要一致。
- **实际 NW.js 的合成链路**：最终双版本脚本在独立 NW 0.82.0 探针中使用 r2 配置与表达式 5584；验证原型绑定发生在事件表加载前、完整工作/伤害各 100 万、实际扣血 1 万、14 项公式、MessagePort 和 OffscreenCanvas 转移。事件流 `error=null`、`dropped=0`，自有探针退出码 0、无残留。使用自制引擎夹具，没有执行真实游戏业务脚本，不等于实际存档中的命中归属已验证。
- **界面与后台联调**：本机浏览器加载正式 Vue 统计面板，经本地验证桥接调用真实源码 worker，并将页面明确标为合成链路。开始/停止、工作/伤害切换、人物与类型展示、逐击选择、14 项展开及收益表通过；15 次工作总量 1500 万，15 次伤害总量 50625、实际 1500；3375 的单击复算一致。停止后结果冻结，控制台无警告/错误。发现并修复 Windows 读写句柄竞争：写端保留原完整流文件，最多 150 ms 有界重试原子替换，持续失败明确中断。验证服务器及其 worker 已退出，测试游戏包副本恢复原摘要。
- **独立构建**：`npm run build:module -- tower-assistant` 成功，`dist/modules/tower-assistant/0.5.1/tower-assistant-0.5.1.ndpkg` 含 75 文件，SHA-256 为 `c1f2cb6678f4feb2d3bb6062897d9657026c544d7fa2de231221ff500f198007`；来源如实记录上述提交及 `dirty:true`。初始 0.5.0 包保留原字节（`df622c5c34917ddd6d4a20a493ce821d3bd43f18623d7c7b80c46fb124ef9b71`），没有覆盖同版本产物。0.5.0 冻结 worker 已在旧审计游戏副本通过安装、无页面轮询时后台消费、公式解释、非法参数拒绝、停止和逐字节恢复。
- **最终 0.5.1 冻结包**：从实际 ndpkg 解包运行，内外 manifest、冻结身份、11 个业务 RPC 及两份 JS 与源码一致，75 文件清单无游戏私有数据。真实游戏只读状态为 `not-installed / gameRunning:true / canInstall:false`。在独立新版副本上验证安装、计时基线、无 UI 轮询的后台消费、工作完整 100 万/合成有效 1 万、伤害 3375/实际 100、5584 的 14 项复算一致、非法参数后正常响应、停止后时间/数值冻结及移除原样恢复；旧版独立副本也安装并原样恢复。正常 shutdown 退出码 0，精确路径检查无自有 worker 残留；该验收区间内 9 个真实游戏文件摘要一致。报告为 `.local/tower-statistics-20261025/frozen-qa-051/run-20261025-191308-e773eb/evidence.json`。

本机证据位于 Git 忽略的 `.local/tower-statistics-20261025`（检查/构建日志、复制游戏包的集成与冻结验收、存档版本审计、界面截图）和 `.local/tower-live-probe`（NW 探针、版本语义审计、脚本摘要、进程退出证明）。源码与模块构建资源仅含原创脚本，不包含游戏包、存档、图集、身份令牌或事件流。

**未验证**：真实游戏安装采集入口后的重启、实际工作/逐击人物归属与数值、所有特殊伤害分支、长时间性能、原生桌面导入/激活 0.5.1、安装器与跨机器运行。真实游戏文件没有被本工具修改，游戏由用户自行控制；合成测试和构建成功不代表已连接当前游戏。本轮未改动 Rust，未重建 App/安装器或运行 Rust 复测。统计只驻留模块 worker 内存，关闭/停用模块会结束该会话。

## 2026-10-25：塔防助手 0.4.0 本地开发候选

按用户要求，以 Git 主线 `53628a5f63a03846853a8224388288a9fb75f58e` 中的 0.1.9 为起点开发，没有恢复或合并本机 0.3.0。0.4.0 新增指定存档的灵物总览，宿主保持 0.17.0；本轮没有 Git/SVN 提交、推送、标签或公开发布，也没有切换用户正在使用的模块包。

- **源码、类型和自动化检查**：`npm run check` 通过，包括版本/分发、TypeScript、架构边界、前端与 Python 检查；Python 共 88 项，87 通过、1 项 Windows 符号链接权限跳过。新增检查覆盖完整工作输出与有效量分离、序号断档、非法大整数中断、全局并列排名、筛选后名次、快照切换、台/物品双向唯一绑定和整组规则版本。`git diff --check` 通过。
- **真实只读数据**：识别 6 个存档入口，每份读取 258 个实体、586 件灵物（已摆 58、仓库 528）。适配经完整摘要核验的 2026-10-25 规则包与 23 层存档；保留 2026-10-18 的 22 层规则。当前样本中置物台均在渡劫台范围外，贡献为 0，不能误把基础灵气总和当作当前贡献。9 个输入文件（游戏包及存档）在读取验证前后摘要一致。
- **界面验证**：本机浏览器运行真实 Vue 页面，以明确标识的只读存档快照回放验证：仓库筛选显示 528/586、首项仍是全局第 11 名；已摆第 1 名基础灵气 82.4、3 级台灵气 119.5、范围贡献 0；仓库显示未摆放；列表定位地图、地图反选列表及原「渡劫布局」页签均通过，控制台无警告/错误。回放未连接游戏进程、未加载游戏图标，不冒充原生桌面验收。
- **独立包构建与审计**：`npm run build:module -- tower-assistant` 成功。`dist/modules/tower-assistant/0.4.0/tower-assistant-0.4.0.ndpkg` 含 72 文件，SHA-256 为 `8ad106e279611c0a874d7dbde706f1f2ba4e5ea92f43e878f480c6b0e3032b94`；内外 manifest 一致，来源如实为上述提交加 `dirty:true`。仅包含 manifest、frontend、worker，没有存档、游戏包、工作区、runtime 或探针实验文件。
- **冻结 worker**：从实际 ndpkg 解包运行，身份为 tower-assistant 0.4.0 / hostApi 1；非法参数拒绝后仍能读取指定真实存档的 586 件灵物及全部 15 种灵物图标，正常响应关闭，9 个输入文件摘要仍一致。
- **实时统计边界**：统计核心已通过合成事件测试，完整工作输出 100 万、有效进度 1 万分别累计。独立 NW.js 合成实验验证了 Worker 启动观察及原行为保留，候选 8 项合成检查通过，覆盖工作消费边界防重复和完整伤害/实际扣血分离。当前运行实例没有可用接入口；尚未对真实游戏验证逐次事件、人物归属、全部伤害分支或持续运行性能，没有提供实时连接 UI/RPC 或真实启动器。原有 8 个游戏进程的 PID/启动时间保持，自有探针均已退出；没有修改、重启或注入当前游戏。
- **未执行**：原生桌面导入/切换 0.4.0、安装器重建、Rust 复测、跨机器验证和实时游戏采集验收。本轮没有改动宿主/Rust；本地候选不能当作正式发布包。

本机证据保存在 Git 忽略目录 `.local/tower-expansion-20261025`（只读前后摘要、包审计和界面截图）及 `.local/tower-live-probe`（合成接入实验）；真实存档回放数据不进入源码或发布附件。

## 2026-10-25：App 0.17.0 与作品管理器 0.3.1 正式发布

用户本轮明确授权提交 Git/SVN、打包与公开发布。源码提交 `95e1107761710d7f2b61cb575a802c6507831b66` 已推送 main；标签 `v0.17.0`、`modules/nimda-workspace/v0.3.1` 指向该实际构建来源。已发布 [App 0.17.0](https://github.com/utxnimda/OpenDesk/releases/tag/v0.17.0) 和[作品管理器 0.3.1](https://github.com/utxnimda/OpenDesk/releases/tag/modules%2Fnimda-workspace%2Fv0.3.1)，App 作为最新入口。下方较早“未提交/未发布”的记录保留其当时含义，不代表当前发布状态。

- Git 源码经过公开候选审阅后提交，未合并旧 Nimda 含真实资料的历史。源码 Git 和公开包不含 workspaces、runtime、凭据、本机配置或私人资料。SVN 数据地址此前已在 r196 提交；本轮复查工作副本无新差异，没有制造空提交。
- 从干净提交完成主仓检查：54 项版本/分发测试、TypeScript、架构检查、142 项前端测试及 69 项 Python 测试（1 项权限跳过）；Rust 59 项通过。替换原样例中的实际目录内容为虚构测试示例后，相关 5 项测试通过。
- 作品管理器业务回归沿用本轮前一阶段的 1,830 项 Python 测试（5 项符号链接权限跳过）、867 项 JavaScript 测试，以及适配器 Python 28 项、JavaScript 9 项结果；这些不是声称在发布阶段重复执行。正式 0.3.1 冻结包另通过实际身份、鉴权及正常关闭检查。
- App 安装器与 62 文件便携包构建成功，App 收据和前端构建来源均为该提交且 dirty:false。独立原生 core smoke 与 module-smoke 均通过，测试运行使用隔离数据根；fixture 仅用于本机验证，不进入公开目录。
- 作品管理器 0.3.1 包含 370 项文件，包内外 manifest 一致，来源为该干净提交，hostApi 2 / dataSchema 1。实际包审计未发现真实资料、工作区 bootstrap 或凭据，公开默认根为空；稳定 ID 保留 nimda-workspace。旧 0.3.0 开发包保留原字节。
- App 只随附塔防 0.1.9 原包，SHA-256 为 `bacc16c3aa03054932ccb76cad08039a1091b972ab449c8ea620a89c66df4b91`，来源仍为原提交 aa7bdd7346fc1544bebff939b79ed40886c215a2。作品管理器单独发布；模块测试台二进制、部署工作台、私人模块和本机独立 EXE ZIP 均排除。
- App 的 6 个附件与作品管理器的 4 个附件已全部重新从远端下载，名称、数量、长度及 SHA-256 与已审核暂存产物一致；没有覆盖旧标签、旧 Release 或同名不可变产物。主分支和两个标签的 Check CI 均为 completed/success：[main](https://github.com/utxnimda/OpenDesk/actions/runs/40127317311)、[modules/nimda-workspace/v0.3.1](https://github.com/utxnimda/OpenDesk/actions/runs/40127317278)、[v0.17.0](https://github.com/utxnimda/OpenDesk/actions/runs/40127317350)。
- 本轮没有完成原生人工点击和弹窗切换验收，桌面控制接口仍存在坐标信息不可用限制。没有执行安装/卸载、发布者签名、其他机器兼容性或长期运行验证；构建成功、自动 smoke 和摘要核验不替代这些项目。

| 主要附件 | 已下载远端 SHA-256 |
|---|---|
| `OpenDesk_0.17.0_x64-setup.exe` | `0381341cf05d16bb0d3b11e064d69f64f61defaff760c0d7f476e7d73b4ebef9` |
| `OpenDesk_0.17.0_windows-x64_portable.zip` | `4e4c8c766d13a0cd02de55c4d5b209c9c022c4985a23f9dbc401c97ad33b0c6c` |
| `nimda-workspace-0.3.1.ndpkg` | `a47b0681b9791e58225a626f9af57f894540d2306baf58b6e92e2862db498f18` |

完整附件清单及摘要见各 Release 的 release-manifest.json / SHA256SUMS.txt。本机证据保存在忽略目录 .local/release-20261025，包括构建、测试、包审计、remote-verification.json 和 ci-release.json；不上传真实资料或本机审计细节。发布结果文档在核验后单独提交，发布标签仍固定在上述构建提交。

## 2026-10-25：作品管理器 0.3.0 命名统一与边界审查

本轮将当前显示名统一为作品管理器，源码、资料、构建环境和独立输出统一使用 media-manager / MediaManager。稳定模块 ID nimda-workspace、旧 RPC、偏好键与单实例锁保持兼容。按用户授权完成 SVN 地址改名提交 r196；没有 Git 提交、推送或公开发布。审查范围及修复见[代码审查](media-manager-review.md)，接入形态取舍见[模式评估](application-modes.md)。

- 数据地址现为 file:///W:/~Repo/trunk/Manager/OpenDesc/media-manager，本地工作副本为 workspaces/media-manager。原目录历史保留；改名前后 29,465 个本地文件逐项校验一致，迁移及只读验收后 SVN 状态为空。根 README 同一 SVN 修订更新。
- 修复路径随 cwd 漂移、显式配置损坏被忽略、收集记录未知版本被覆盖、关闭先报成功和初始化失败无法完整重试等边界问题。新写模块设置/偏好使用扁平 schemaVersion:1，旧裸对象读取不改字节。通用构建入口改为 --project，media-manager 构建别名仍通过公开清单校验。
- 主仓 npm run check 通过：54 项版本/分发测试、TypeScript、81 源文件架构边界、142 项前端测试与 69 项 Python 测试（1 项跳过）。分发契约专门回归 17 项通过；本轮未修改 Rust 运行时，未重复此前 Rust 59 项检查。
- 作品管理器完整 Python 部分为 117 个 unittest suites、1,830 项测试，5 项因 Windows 符号链接权限跳过，均无失败。JavaScript 79 文件语法检查及 41 文件中的 867 项测试通过。修正测试脚本将浏览器 ES module 当作 CommonJS 检查的问题后，PowerShell 7 与 Windows PowerShell 5 均通过 JS 检查；该修复只涉及测试入口，没有修改已构建运行时代码。
- OpenDesk 适配器 Python 28 项与 JavaScript 9 项通过，覆盖实际队列排空、关闭失败重试、初始化未完成重试、路径和持久化版本边界；新构建环境 pip check 通过。
- 插件 0.3.0 包构建成功：370 文件，24,617,080 字节，SHA-256 2320123a06356320741db5d7305d1ddf2660498787c4847d840452c8d21603fd。冻结程序通过身份、固定来源、认证拒绝与正常 GUI 退出检查；来源如实标记为主仓未提交开发树。
- 独立 MediaManager.exe 与 MediaManager-Windows-x64.zip 构建成功，校验 117 个 Python 模块、57 个前端文件和 366 项归档内容。EXE SHA-256 为 27385400adbb96ea0098ff14bba57c39e715ce8d70259cfa99f80cc24a045c7b；ZIP 为 5547842ec01081ce10151e47e2fa4ce388f63b9b40677ef0c187cb0bbc9ceb89。独立启动配置采用 media-manager-desktop.yaml 并明确指向新本地工作区；含本机绝对路径的启动配置不作为通用发布默认值。
- 冻结 0.3.0 使用隔离控制目录，只读访问新工作区：1,534 个作品、168 个人物/角色、72 个目录资料文件、1 项收集记录、9 项 UI 资源及本地封面/头像读取成功。307 个规范资料文件前后指纹相同，没有增加、删除或变更；进程排空并以 0 退出。凭据和派生缓存不计入该规范资料指纹，另由 SVN 清洁状态及迁移文件清单核对。
- 程序关闭后，使用生产 Rust Store 校验原有安装包，导入并选择启用 0.3.0；保留原 0.2.0 和其他模块的版本选择。更新 plugins/media-manager/作品管理器.lnk 指向新 EXE；旧名称虚拟环境与生成产物移至 Git 忽略的 .local/migration-backups，未删除历史备份。
- 重新启动 run/OpenDesk/OpenDesk.exe，桌面可读到宿主 0.17.0、作品管理器已选 0.3.0，模块测试台 1.0.3 和塔防 0.3.0 保持不变。桌面点击仍报 coordinate input geometry is unavailable，重选并激活窗口后重试相同；因此未声称完成本轮页签内点击、弹窗切换或原生对话框验收。

本机证据位于忽略的 .local/media-manager-rename-20261025-030357，包含迁移、测试、构建、实际资料读取汇总与导入日志。公开文档只记录计数和校验结果，不包含资料正文或访问凭据。当前 Git 跟踪清单不含 workspaces、runtime、.local 或 .venvs。

## 2026-10-25：SVN 插件数据目录迁移

用户单独授权迁移 SVN 数据并删除旧路径；本次 SVN 提交为 r195，没有执行 Git 提交、推送或公开发布。下方此前“未提交 SVN”的记录保留当时的验证含义。

- 在同一修订中新增 Manager/OpenDesc/work-manager 并删除 Manager/Project/nimda；三个数据目录分别保留旧 config/data/docs@194 的复制来源，其他 Manager/Project 子项不变。
- 新地址包含 665 个正式资料文件、47 个目录；源文件与暂存文件逐个 SHA-256 一致，183 个属性目标与源工作副本实时属性一致。旧 docs 改为 legacy-documents；新数据树没有应用源码或访问凭据。
- 检出新地址后，完整保留配置、数据、旧维护记录、旧备份共 29,456 个本地文件；切换前后及归档副本逐个长度与 SHA-256 一致。
- 本地 workspaces/work-manager URL 已切到新地址，正常 SVN 状态为空；凭据、缓存、日志、运行锁与旧备份仍被忽略。旧路径在当前版本中已删除，r194 历史仍可读取。
- 迁移后使用冻结插件 0.2.0 只读验收：成功读取 1,534 个作品、168 个人物/角色、72 个目录资料文件，以及九项 UI 资源和本地图片；正式资料指纹未变，验证进程正常排空并以 0 退出。此项不等同于原生界面点击验证。
- 本轮改变的是版本库目录和工作副本元数据，未改变宿主或插件业务代码，因此不提升应用/模块版本，也不重复完整构建回归。

## 2026-10-25：0.17.0 统一目录与作品管理工具 0.2.0

用户授权 OpenDesk 与原 Nimda 的代码、数据迁至统一工程；当前代码并入主仓，真实资料放独立 SVN 工作副本，旧 Git 历史留本机备份。未提交、推送或公开发布。

- 主仓 `npm run check` 通过：50 项版本/分发检查、TypeScript、架构边界、前端与 Python 回归；Rust 59 项测试通过。
- 原应用完整 Python 测试入口通过（现有 Windows 符号链接权限用例跳过）；原应用 JavaScript 867/867、适配器 Python 21/21、适配器 JavaScript 9/9 通过。94 条 HTTP 路由与业务静态挂载契约保留。
- 插件 0.2.0 独立包构建成功，366 个文件，压缩大小 24,613,403 字节，SHA-256 `c465eb2f09cc862fae14d9524d2a89564a4239cede869428abb784c734f5bbaf`。冻结 worker 实测身份、固定 HTTP 地址、认证拒绝及 GUI 正常退出；来源如实为主仓 dirty 开发树。
- 宿主 0.17.0 完成 Tauri release、NSIS 安装器、62 文件便携包和构建收据。继续复用官方塔防 0.1.9 的原字节与来源，本次未重建塔防包。
- 本地 runtime 的 1,060 文件已复制并逐文件核对，12 个导入原件路径与作品管理工具工作区路径已调整，其他版本、选择和偏好保留。使用正式 Rust Store 校验全部已安装版本，再导入并选择 0.2.0，原 0.1.0 和其他模块选择仍保留。离线登记不等于已观察到桌面激活。
- 新根目录 605 个公开源码文件与迁移源逐文件 SHA-256 一致，`npm run check` 在新目录重新通过。独立 WorkManager.exe 也在新目录构建并通过 117 个 Python 模块、57 个前端文件、362 项归档内容检查；校验脚本遗留的旧 EXE 名称已修正。
- 数据迁移共 29,447 文件：配置 5、数据 24,335、旧备份 5,093、旧维护文档 14，全部源/目标 SHA-256 一致。冻结插件在隔离控制目录下实际读取新工作区：1,534 个作品、168 个人物/角色、72 个目录资料文件；九项原 UI 资源与本地图片读取成功，规范数据前后指纹未变，正常排空且退出码 0。此项是 API/资源验收，尚不能代替原生页面点击与弹窗交互。

旧 OpenDesk 退役前另对全部 53,538 文件、11,862,601,499 字节完成 SHA-256 保留核验，包含全部 Git 忽略项；新工程有差异的 129 个原文件另存本机备份。原游戏目录中的 Tower 副本已清理，游戏目录本身保持不变。

迁移收尾：独立 SVN 工作副本已登记 662 个正式候选文件，逐项核对无遗漏、无非白名单添加、凭据保持忽略。原已跟踪运行锁停止跟踪并保留本地文件。旧 Nimda 的完整 41,615 文件及 Git 历史同盘移入忽略的 `.local/migration-backups`；旧父 SVN 仅取消该子树检出，其他项目状态不变，未提交仓库。

新 `run/OpenDesk/OpenDesk.exe` 已正常启动，桌面可读到宿主 0.17.0、作品管理工具已选 0.2.0，旧测试台 1.0.3 与塔防 0.3.0 个人选择保留。桌面点击接口仍报 `coordinate input geometry is unavailable`；重选窗口和激活后重试仍失败，因此本轮未声称完成嵌入页面点击、弹窗或原生目录对话框验收。实际冻结插件的真实资料读取与正常退出已由上述独立控制流程验证。

## 2026-10-25：0.16.0 本地 Web 应用接入开发版

本轮新增 hostApi 2 完整本地应用契约及安全停机；原 hostApi 1 包继续兼容。没有提交、推送或公开发布。外部应用的接入源码保留在自身工程，私有包不进入公开分发清单。

- `npm run check` 通过：版本与分发、TypeScript、架构边界、前端和 Python 检查。
- Rust 55 项测试通过，包括真实受管进程等待任务完成、控制超时保留进程、迟到响应恢复、退出防重入与失败重试。
- 私有适配器 18 项 Python、6 项 JavaScript 测试通过；原队列集成用合成任务确认取消待执行任务、等待已开始任务、停止接收新请求。
- 冻结 worker 实测身份、固定 HTTP 地址、未授权请求拒绝及 GUI 正常退出；源码模式另以合成工作区完成原应用初始化、认证 API 与关闭，未对真实目录执行整理操作。
- 私有包 365 个文件、展开 46,002,946 字节，逐文件摘要与构建目录相同；只含程序、静态前端和默认模板，没有真实配置、数据和日志。运行时与最终源码及烘焙身份已对照验证。
- Tauri release、NSIS 安装器和 62 文件便携目录已生成；`dist/app-build.json` 记录本地 dirty 来源。NSIS 因构建工具缓存目录权限首次失败，获得权限后以已有二进制单独完成 bundle，没有重编译或修改二进制。
- 随附塔防继续使用官方 0.1.9 原包，SHA-256 为 `bacc16c3aa03054932ccb76cad08039a1091b972ab449c8ea620a89c66df4b91`，没有重新包装或修改该版本来源。本机构建通过临时 Tauri 配置仅执行 `build:web` / `build:worker`，复用已验证随附包；未伪造构建缓存指纹。旧本地输出移入忽略的 `.local` 备份保留。
- 新 OpenDesk 正常启动并能读取 0.16.0 工作台及原模块选择。桌面控制读取可用，但截图超时、点击报 `coordinate input geometry is unavailable`；外部模块的实际嵌入与弹出页面交互尚待手动导入后验收，不能以自动化通过代替此项。

后续桌面验收：用户导入外部应用后，发现 Windows 复制路径的前导 U+202A 导致工作区校验失败，且前端轮询会清掉操作错误。独立适配器提升为 0.1.1，规范化边界方向标记与成对双引号、拒绝控制字符，并保留操作错误到编辑或重试；21 项 Python、6 项认证 JavaScript、3 项包装页回归及新包冻结检查通过。包装页回归覆盖错误提示跨轮询保留、成功重试清除，以及同一 iframe 和草稿在模式切换中保留。旧 0.1.0 包保持原字节。

纠正已输入路径后，在实际宿主中读到原应用完整导航、作品库列表、封面节点及读取完成状态。用户确认原界面和弹出窗口均能打开；宿主日志记录两次展示模式切换成功，期间仍是同一个模块 worker。验收时本机已激活版本仍为 0.1.0，0.1.1 已出包但尚未观察到导入/激活；不能把源码与新包验证写成已安装。原生目录选择和评分辅助窗口未做真实交互验证，截图能力仍不可用。

## 2026-10-23：OpenDesk 0.15.0 与塔防 0.1.9 正式发布

用户在现有改动已提交后，进一步明确要求先完善发布文档、再执行发布，并再次排除本机导入的部署工作台。本次完成源码推送、App/模块标签与独立 Release、远端附件下载核验；[发布手册](releasing.md)记录后续可复用步骤，[下载索引](downloads.md)保留新旧版本入口。以下记录不改写此前各开发阶段的未发布事实。

实现提交为 `aab87044c4c4713a7bc486fdf27bf6511260d9e8`；发布准备与实际构建来源为 `aa7bdd7346fc1544bebff939b79ed40886c215a2`，`dirty:false`。本轮维持尚未发布的宿主 0.15.0，将已使用过的 dirty 塔防 0.1.8 升为正式 0.1.9，以免同 ID/版本产生另一摘要。旧开发包、旧公开 0.1.7、缓存和用户选择均保留；没有修改旧包来源字段来伪装干净产物。

| 验证范围 | 实际结果 |
|---|---|
| 源码与授权 | 实际 Git 清单 195 文件，审查未发现私有模块、真实部署配置、运行数据、原视频、安装器或 `.ndpkg` 入库；处理后思考资源授权单独补充，不虚构第三方许可证 |
| 源码检查 | `npm run check` 通过：46 项版本/分发、140 项前端、69 项 Python，共 255 项；类型与 80 个源码文件架构边界检查通过 |
| Rust | `npm run desktop:test` 47/47 通过；与上述合计 302 项 |
| 构建 | 从 aa7bdd7 干净提交完成正式前端、worker、Tauri、NSIS、60 文件便携包及独立塔防 0.1.9；App 收据与两个包来源一致 |
| 公开范围 | `bundledModules` 和 `publicModules` 仅 `tower-assistant`；App 6 附件、独立页签 4 附件，无部署工作台、外部导入包、测试台二进制、fixture、私人配置/数据/图片、原始视频或完整动画母版 |
| 实际包内容 | 塔防 ZIP 70 entries；通用 worker 的 113 个 PYZ 模块无具体业务，塔防 worker 的业务仅 tower_assistant 下 6 项；NSIS 的 59 个资源加主程序全部与便携收据摘要一致，便携 ZIP 60 文件逐项匹配 |
| 核心原生 smoke | 新 EXE 的 WebView、IPC、设置往返及冻结 worker 启停/重启通过，worker PID 51616/31584；退出无残留 |
| 模块原生 smoke | 实际 iframe/worker 往返、既有测试 fixture 1.0.6→1.1.0→1.0.6、UI 失败恢复、禁用/过期会话拒绝、不兼容原件保留通过；初始随附仅塔防，fixture 没有公开 |
| 双宠物原生 smoke | 阿宝/阿沐各自隔离数据根、mint/light 下均通过真实面板 ready、窗口复用、菜单代次拒绝、关闭、屏幕边界、显示位置切换、大小与设置保留检查 |
| 正常桌面启动 | Explorer 启动正式 `dist/OpenDesk/OpenDesk.exe`，PID 38556；frontend.ready、companion.ready 到达，无 error，Responding=true；设置完整摘要、全部页签选择及本地部署工作台登记保持一致，塔防 0.1.9 登记成功 |
| Git 与 Release | main 及两个注解标签解析后均指向实际构建提交 aa7bdd7；App `v0.15.0` 为 Latest，页签 `modules/tower-assistant/v0.1.9` 为独立非 Latest；历史版本未覆盖 |
| 远端附件复核 | App 6 个与模块 4 个附件均从 GitHub 下载，实际名称/数量符合白名单；每个 SHA-256 与暂存文件一致，下载的 SHA256SUMS 也逐项通过；两处页签包字节相同 |
| GitHub Actions | 实际构建提交的三次运行全部 success：[main 39916819584](https://github.com/utxnimda/OpenDesk/actions/runs/39916819584)、[App 标签 39916819896](https://github.com/utxnimda/OpenDesk/actions/runs/39916819896)、[模块标签 39916819656](https://github.com/utxnimda/OpenDesk/actions/runs/39916819656)；检查与前端构建通过，两个标签版本核验通过 |

主要交付摘要：

| 文件 | SHA-256 |
|---|---|
| `OpenDesk_0.15.0_x64-setup.exe` | `9bed99568de903c71c17b11e94345a0d090895958f6bc88c23f0a4a54d7bf964` |
| `OpenDesk_0.15.0_windows-x64_portable.zip` | `e3a24b8db160dece17e9e68e765f1201de114c44f972f0a77e805483e2415e27` |
| `tower-assistant-0.1.9.ndpkg` | `bacc16c3aa03054932ccb76cad08039a1091b972ab449c8ea620a89c66df4b91` |
| 便携目录 `OpenDesk.exe` | `b29f6551f8573ade9c03ce1f2f6538a010bf3a868142b52f5cd033cc224f2348` |

中间失败与修正：受限环境先阻止测试调用 Git（EPERM），改用已授权本机权限后完整检查通过；首次核心 smoke 自身通过，但包装命令误读同进程残留 LASTEXITCODE，后续脚本改由独立 PowerShell 进程返回真实退出码。宠物辅助脚本在 Windows PowerShell 5.1 使用 `Set-Content -Encoding utf8` 生成 BOM，宿主按规则拒绝该测试设置；仅将忽略目录内的辅助脚本改为无 BOM UTF-8 后，双角色检查通过。第一次正常启动取样早于模块/宠物就绪，稍后重新只读检查通过；没有为通过测试修改产品代码、放宽设置解析或跳过失败。

旧便携目录、旧随附目录、旧安装器及旧收据完整保留于 `.local/release-0.15/previous-build/`。构建前仅停止核实路径/PID/启动时间的当前 OpenDesk 实例，没有按进程名批量结束其他应用。用户数据根不作为构建输入，启动核验只记录设置与登记的摘要，不把私人内容复制到公开附件。

本机证据：`.local/release-0.15-check.log`、`.local/release-0.15-rust-tests.log`、`.local/release-0.15-build.log`、`.local/release-0.15/{scope-audit.json,stage-app.log,stage-module.log,module-smoke.log,companion-smoke-retry.log,startup-verification.json,download-verification-app.json,download-verification-module.json}`；核心结果 `.local/smoke/20261023-151505-882/`，模块结果 `.local/module-smoke/20261023-151538-201-6e5383e5/`，双宠物 `.local/release-0.15/companion-smoke/20261023-151654-485/`。审计原文和测试产物保持本地，不加入公开附件。

本轮未重做素材制作或浏览器视觉验收，媒体与界面证据仍引用本日此前相应验证；没有原生菜单逐项人工点击/视觉验收、干净机器安装/卸载、多显示器或长期运行验收。安装器未签名。发布结果文档另作后续提交，两个 Release 标签保持绑定实际构建来源，不移动到文档提交。


## 2026-10-23：现有改动提交范围与上传流程审阅

用户要求先提交现有改动及相关资源到 Git，并明确排除本地导入的部署工作台，同时确认代码、资源、App 与正式页签的打包发布流程。本轮执行范围为本地提交和分发审计；没有执行 push、标签推送或 Release 上传。此前各开发阶段“未提交/未发布”的记录保留原始时间含义。

审阅初始候选为173个跟踪文件、21个未忽略未跟踪文件。没有部署工作台/DSWorldDesk私有模块源码、真实环境配置、运行数据、EXE、ZIP、`.ndpkg`或原始MP4；旧小鸭素材摘要及已撤路径检查为0命中。新增入库资源为阿沐透明思考WebM、静态PNG、灰度alpha种子、轮廓及来源记录；完整APNG母版仍在忽略的dist。两处本机工程绝对路径属于既有通用工程验证历史，按规范保留，未包含私有部署配置。

分发白名单仍只有tower-assistant。已核对App随附、独立输出及固定便携目录中的三份塔防0.1.8包，均70条目、摘要`800b268e8b78e9962a7d290fc97fcbf75e0911cc631671d33c5ad498ed626be2`，无部署工作台、测试包、本机imports/installed或私有数据。通用worker归档的122入口不含具体业务。Git忽略目录和实际打包入口分别检查，未把ignore或“没有密码”当作完整公开依据。

当前开发包仍为dirty来源，App构建收据是旧0.12.0，不能直接正式上传。只读验证进一步确认模块缓存会保留旧包的dirty来源，不能仅靠提交后重复build粉饰为clean；正式交付宜保留已使用的0.1.8并提升正式页签版本，再从干净提交构建、检查包内清单、按版本暂存和核对SHA。CI当前只检查，不自动构建安装器或创建Release。详细流程与资源归属已同步[版本维护](versioning.md)。

本机审计记录为`.local/public-source-audit.json`、`.local/replaced-companion-audit.json`；最终提交及文件范围以Git记录为准，不将开发包或私人审计输出加入源码历史。

## 2026-10-23：薄荷奶油风格与精致宠物浮层（本地 0.15.0）

用户提供浅粉/薄荷、圆角白卡与柔和阴影的参考图，要求增加对应风格并美化宠物右键菜单。新增第七种 `mint`“薄荷奶油”，推荐浅色但不强制更换配色；界面使用静态渐变、宽松内容列、26px 圆卡和薄荷选中态，深色/石墨夜保留可读语义色。未恢复背景图片或氛围设置，未采用参考图中的旧角色素材或语音功能。

菜单改为共享 Vue 面板：头像/状态、播放按钮、显示位置分段按钮、真实动作选项、五档尺寸、桌面置顶及收起/打开应用。应用内用定位浮层，桌面用同进程的 `companion-menu` 独立透明窗口，基准320×480逻辑像素并限制在当前显示器工作区。新代次控制上下文、ready、局部写入与关闭；菜单权限不包含角色选择、全量设置、业务 worker 或任意执行能力。

| 检查 | 实际结果 |
|---|---|
| 类型/版本/边界/自动化 | 最终 `npm run check` 通过：46 项版本/分发、140 项前端、69 项 Python，共255项；79个源文件边界检查通过 |
| Rust | `npm run desktop:test` 47/47、fmt通过，包含新代次拒绝、角色/模式/旧默认模型、负坐标/分数DPI/小工作区与权限边界；合计302项测试 |
| 样式和组件 | CSS解析、Vue scoped CSS编译与菜单SSR行为检查通过；薄荷浅色主要文字/说明文字对比约7.85/4.87，菜单说明文字约4.85 |
| 实际浏览器画面 | 工具恢复后在内置浏览器完成实际UI验收：1280×720浅色、860×620最小窗口、石墨夜配色。没有body横向溢出，页面由main-content单独滚动；菜单320×373.1875完整限制在视口内 |
| 菜单交互 | 右击打开、思考选项、暂停/继续、256px选择、方向键256→200、Escape关闭和焦点回到宠物通过；未提供的桌面能力在浏览器正确禁用，无console warn/error |
| 模块产物 | 新塔防0.1.8包含mint SDK与共享样式，70文件、冻结worker检查通过；独立包与App随附包SHA-256均为`800b268e8b78e9962a7d290fc97fcbf75e0911cc631671d33c5ad498ed626be2`。旧公开0.1.7原包保留，测试台/fixture未进入App |
| 最终构建 | Tauri release、NSIS及60文件便携包通过；当前源码基线仍是de5c9c0，dirty。独立候选`dist/OpenDesk-0.15.0-20261023-130550/`，固定启动目录同步更新 |
| 双角色真实菜单 smoke | 阿宝与阿沐在独立数据根、mint/light设置下均通过实际Vue面板ready、同窗口复用、新代次与过期操作拒绝、关闭、模式切换/隐藏同步关闭、屏幕范围及原有宠物设置检查。150%缩放下菜单实际480×720物理像素 |
| 原生核心 smoke | WebView、IPC、设置往返及冻结worker启停/重启通过，worker PID29804/20292，退出无残留 |
| 原生模块 smoke | 实际iframe/worker往返、1.0.6→1.1.0→1.0.6、不兼容原件保留、UI失败恢复、禁用与过期会话拒绝通过；测试使用既有本地fixture，未声称重新构建了当前测试台1.0.7 |
| 正常启动 | 固定`dist/OpenDesk/OpenDesk.exe`为0.15.0，Explorer启动PID20948；frontend.ready、阿沐companion.ready、Responding=true、0error。原web/ocean、阿沐256px桌面模式和全部模块选择保留；塔防0.1.8已登记 |

首次候选的快速模式/禁用/恢复测试在第4次菜单打开等待ready超时，日志只证明前3代ready，未记录关闭原因。源码确认主界面设置镜像、宠物设置刷新和可见性通知会重复发送无代次hide；修正为Rust偏好命令独占后续原生窗口效果，前端通知只刷新显示，主界面仅初始读取/显式重试协调窗口，并忽略过期设置读取。没有给测试加盲等或跳过快速切换；最终相同双角色smoke通过。首次候选保留在`.local/previous-builds/mint-before-window-owner-fix/`，失败证据仍留存。

最终EXE SHA-256：`5d8d260e636422c0fa61b21b03491a5bf12759b91569d3fe53a7f6a71399e073`；安装器SHA-256：`f543b28dee537e688940f7b6934c24a51e708bac1242457b5a42f24db69eb3be`。旧固定目录0.14.0完整备份至`.local/mint-launch-20261023-130550/previous-stable-portable/`。切换时未发现仍运行的旧主实例，没有按进程名批量停止任何程序。

真实用户原先固定塔防0.1.4，保持该选择；需要新模块内部样式时由用户在功能管理选择0.1.8。本次没有Git提交、推送、标签或公开发布；新独立包只在本机。未执行原生菜单逐项人工点击/截图、干净机器安装卸载或长期运行，浏览器交互与原生自动化证据分别记录。

证据：`.local/mint-check-final.log`、`.local/mint-build-final.log`、`.local/mint-modules-build.log`、`.local/mint-preview/{browser-results.json,mint-light-menu.png,mint-860-menu.png,mint-graphite-menu.png}`、`.local/mint-native/20261023-130550-807/`、`.local/smoke/20261023-130637-627/`、`.local/module-smoke/20261023-130636-269-3524f2c7/`、`.local/mint-launch-20261023-130550/{package.json,launch.json,verification.json}`。失败目录为`.local/mint-native/20261023-130113-578/`。临时浏览器标签、视口覆盖和本任务预览服务均已清理。

## 2026-10-23：独立宠物右键菜单与即时角色选择（本地 0.14.0）

用户要求应用内只选宠物，其余控制放在宠物右键菜单，并确认同时保留桌面/应用内显示位置与动作模式。应用内改为角色卡和“不启用宠物”，立即保存，点击当前角色可以召回。宠物工具条保留播放/暂停与更多；右键、Shift+F10、菜单键或更多打开菜单。桌面使用 Tauri 原生弹出菜单，避免小透明窗口裁切；浏览器使用明确的本地预览菜单，不冒充原生桌面能力。

菜单提供显示位置、实际存在的循环动作、96/128/160/200/256px 大小、桌面置顶、暂停/继续、暂时收起和打开 OpenDesk。新增持久化 `actionMode`，旧数据默认 `idle`；选择思考模式后按视频 `ended` 开始下一轮，主点击的临时动作结束后回到当前所选模式。`animated` 是唯一手动播放开关，取消原局部暂停状态；暂停后继续按钮可用，系统减少动态效果仍优先。

原生增加只选择角色、只更新单个宠物字段、只保存外观、打开主界面的受限命令，校验调用窗口、精确参数键、枚举和范围。宠物窗口不取得全量设置、角色选择或外观保存权限。局部修改在同一锁内读取、更新、校验和原子保存；设置页三方合并保留尚未保存的外观草稿。托盘新增“显示宠物”，根据已保存位置召回；没有启用角色时打开主界面。主界面空白处取消 WebView 默认菜单，输入框与选中文字保留标准文本操作；未改模块 iframe 自己的菜单。

| 验证 | 本次实际结果 |
|---|---|
| 版本/类型/边界/自动化 | `npm run check` 通过：46 项版本/分发、130 项前端、69 项 Python，共 245 项；77 个源文件架构检查通过。最后的失效菜单回调守卫补充后，`vue-tsc` 与生产构建通过 |
| Rust | 43/43 lib tests、fmt 检查通过；覆盖权限矩阵、未知/缺失参数、非法局部更新不改原文件、旧字段缺省、角色切换和锁内并发保存。与上述合计 288 项测试 |
| 浏览器正式 UI | 实际选择阿沐，右击、更多、Shift+F10打开菜单；思考持续循环从代次 2 到 16 仍为 thinking，暂停切静态且可继续；调整256px后avatar/video均256×256；切默认模式返回原骑行 |
| 菜单与召回边界 | 收起后点同角色已召回；阿宝动作菜单只提供默认循环；不启用移除宠物/召回/菜单；Escape关闭菜单；菜单与角色处于视口内，无warn/error。主界面空白实际右击无菜单。文本编辑例外做源码检查，未作实际剪贴板验收 |
| 打包 | Tauri release与NSIS成功，独立候选和固定便携目录均60文件。角色卡CSS放在组件内，所有参与模块指纹的共享样式未改变；塔防0.1.7继续复用原SHA-256，没有同版换包 |
| 双角色原生 smoke | `traveler-01`与`amu-01`分别在独立数据根启动，真实图像ready、设置往返、局部更新、外观不覆盖宠物、同角色偏好保留、256px原生窗口尺寸、desktop/in-app切换、禁用后更新不启用、隐藏和重开均通过 |
| 原生核心 smoke | WebView挂载、IPC、设置往返及冻结worker启动/重启/停止通过，worker PID52860/47960，退出无残留 |
| 正常启动 | 固定`dist/OpenDesk/OpenDesk.exe`为0.14.0，经Explorer启动PID23588；frontend.ready和阿沐companion.ready到达，Responding=true、0error。原Codex/浅色、桌面宠物选项与全部模块选择保留 |

EXE SHA-256为`eb89cecda4e1c9e414939772e4a2049ac849bf0d2992fb6a6363e2cda5b0d4af`；安装器为`9ec0ea5c0854e1c25c548db9686f4956d2a4df1113e43cb6b04a6d1a819be196`。源码基线`de5c9c0e040f5a882b848d5145af435827dd2a29`、工作树dirty。独立候选`dist/OpenDesk-0.14.0-20261023-121012/`保留；固定目录的原0.13.1完整备份到`.local/pet-menu-launch-20261023-121012/previous-stable-portable/`，只停止已核对路径与启动时间的旧PID55588。

本轮未做原生系统弹出菜单的人工点选/截图验收；原生smoke直接检验持久化与窗口行为，浏览器验收检验菜单选择及组件交互，两者不混同。未做安装器安装/卸载、多屏DPI或长期运行测试。宠物媒体摘要均未变；本次没有Git提交、推送、标签或公开发布。

证据：`.local/pet-menu-check.log`、`.local/companion-menu-native-validation.json`、`.local/pet-menu-build.log`、`.local/pet-menu-preview/{remaining-boundaries.json,final-role-selection-and-menu.jpg,blank-context-suppressed.jpg}`、`.local/pet-menu-native/20261023-121017-843/`、`.local/smoke/20261023-121037-515/`、`.local/pet-menu-launch-20261023-121012/{package.json,launch.json,verification.json}`。本次创建的浏览器预览标签与精确身份匹配的Vite服务已清理；用户新版实例继续运行。

## 2026-10-23：阿沐托腮思考透明修正（本地 0.13.1）

用户指出 0.13.0 的思考动作显示了整幅房间，需要像原骑行一样透出桌面。修正为保留阿沐、显示器、键盘及桌椅前景，去除墙面、天花板和物体间背景空隙。接受半身构图，不补画身体；最终颜色取自原视频，生成首帧仅提供 alpha 轮廓参考，未将生成 RGB 用作视频帧。原阿宝与阿沐骑行的四份运行资源摘要保持不变。

运行时替换为 768×768 VP9 alpha `thinking.webm`，保留全部 145 帧、24 FPS，容器时长 6.042 秒；源时长为精确 145/24 秒。所有帧使用共同源边界 `[0,167,720,1280]`，等比缩放到 453×700，位于画布 `[157,34]`、底线 734，不逐帧居中。透明 APNG 母版单次播放，独立保留；默认骑行和单次 `ended` 返回策略不变。

| 检查 | 本次实际结果 |
|---|---|
| 逐帧前景 | 145 帧源 RGB 在归一化前保持原值；固定背景/前景样点、首中尾黑白/棋盘对照检查通过，纠正桌下蓝墙残留和头顶外连墙边 |
| 视频解码 | 强制 `libvpx-vp9` 解码全部 145 帧：所有源 alpha 0/255 分别保持完全透明/完全不透明，中间 alpha 最大差 1 级；不宣称 RGBA 逐字节无损。帧序/帧数保留，PTS 与 24 FPS 理论值误差不超过 1 ms；RGB 转 YUV420 存在色差 |
| 透明 APNG | 145 帧、plays=1，Pillow 解码与处理帧逐像素相同，作为独立母版保留 |
| 实际透明播放 | CUA 可见 Chrome 加载正式 `CompanionPet` 和同摘要 WebM，黑/白/棋盘三底实际播放。外围与原墙面黑底 0、白底 255；物间/桌下空隙黑底不高于 2、白底不低于 254；256px 下无整幅房间矩形或明显块状光晕 |
| 完成和重播 | 正式视频 duration=6.042，5.902 秒仍在播放，之后回到原骑行；重播 1.968→0.165 秒，新建视频节点，旧节点已断开、暂停并清空 src；无浏览器 warn/error |
| 版本、类型、边界及自动化 | `npm run check` 通过：46 项版本/分发、119 项前端、69 项 Python，共 234 项；73 个源文件架构检查通过。Rust 逻辑未改，本轮未重复其单元测试 |
| 本地构建与内容 | Tauri release、NSIS 安装器和 60 文件便携目录完成。Vite 的 `thinking-*.webm` 与生产文件 SHA-256 相同；唯一随附页签仍是塔防 0.1.7 原包，未重新发布或改变摘要 |
| 原生核心 smoke | 独立数据根中 WebView、IPC、设置往返、冻结 worker 启动/重启/停止通过，worker PID 56336 / 55568，无残留 |
| 正常桌面启动 | 固定 `dist/OpenDesk/OpenDesk.exe` 已更新为 0.13.1，经 Explorer 启动 PID 55588；frontend/companion.ready、响应正常、0 error。原 Codex/浅色、宠物选项与全部模块选择保持不变，桌面宠物仍启用 |

运行视频 14,061,447 字节，SHA-256 `9a0d6c9cf31a40458ed4d15d62557ed4da841042df705da1dfada3e8b3812449`；透明母版 71,216,736 字节，SHA-256 `69cc304b94b5aedbecb31c9dfe8e57d1fd2963a93b2b4ffe43c2214d1a8fe6eb`；透明静态图 SHA-256 `7568a0d13eea539c28eb72b51d882b141a5d04e7e90bd8a34654e81690de59b4`。

EXE SHA-256 `b8a8f40d104dd31f015a0c7cd4edc7630855b49d1c97ad2a2888f33ff04bd87c`，安装器 SHA-256 `20108cf38f6739954e58f6dae3c62f217fb8bbf9601a4a73b2c70e34811f11e1`。源码基线仍是 `de5c9c0e040f5a882b848d5145af435827dd2a29`、dirty；独立候选目录 `dist/OpenDesk-0.13.1-20261023-114055/` 保留，固定目录中的原 0.12.0 已备份到 `.local/transparent-launch-20261023-114055/previous-stable-portable/`。切换只停止已核对路径、产品名和启动时间的原 OpenDesk PID 24008。

这次没有原生窗口内新动作的实际点击/透明视觉截图、安装器安装卸载、多显示器/DPI或长期运行验收；浏览器透明播放与原生启动分别记录。没有 Git 提交、推送或公开发布。此前用户请求的 0.13.0 重打包也曾生成安装器并启动，属于旧不透明素材的本地执行记录；下节初次 0.13.0 验证仍保留原始时间范围，不改写为透明通过。

本机证据：`.local/amu-thinking-transparent-check.log`、`.local/amu-thinking-transparent-build.log`、`.local/new-companion-video/amu-action-04/transparent-candidate/`、`.local/amu-thinking-alpha-real/{result.json,browser-playback.json,screenshot-pixel-evidence.json,real-alpha-playing-stable.jpg}`、`.local/smoke/20261023-114106-876/`、`.local/transparent-launch-20261023-114055/{package.json,launch.json,verification.json}`。预览服务和标签已清理，用户运行的新版保留。

## 2026-10-23：阿沐托腮思考动作（本地 0.13.0）

用户确认视频 (4) 属于现有阿沐，并接受半身、保留电脑桌场景。新增 `thinking` 动作，不创建新角色、不改写阿宝或阿沐原骑行 `loop.png` / `still.png`。原视频 720×1280、145 帧、24 FPS、精确 145/24 秒；运行时使用去除音轨、字幕/数据轨、章节及用户 metadata 的 H.264 派生视频，通过视频流复制保留每帧画面和时序，不重新编码、插帧、变速、扣像或补身体。

运行时 `thinking.mp4` 为 1,166,241 字节，SHA-256 `07f3a1a7a33c62d11ad971b8c872efd003041c69bf6a051d4533141a96f687c4`。768×768、单次播放的 62,030,218 字节 APNG 另存 `dist/companion-assets/amu-01/thinking/thinking.png`，不加入运行时；其完整场景等比缩放至 394×700，只在画布边距透明。静态首帧单独保留，不替换骑行静态图。

模型以 `primaryAction: thinking` 和独立按钮提供动作。视频在 `loadeddata` 后实际 `play()` 成功才报告就绪，`ended` 是自动返回骑行的依据，6042ms 仅为时长元数据。重复点击建立新视频节点，过期 load/play/error/ended 回调被隔离；暂停、隐藏、减少动效、换角色及卸载清理当前播放。旧图片动作仍兼容原有默认时长，计时从图片加载成功后开始，加载失败不冒充动作完成。

| 验证 | 本次实际结果 |
|---|---|
| 视频素材 | 原视频与运行时 MP4 的全部 145 帧解码 SHA-256、时间戳逐项相同；仅一个 H.264 视频轨，原文件摘要未变 |
| 逐帧导出 | APNG 全 145 帧经 Pillow/FFmpeg 双解码与处理帧完全一致，play count 为 1；完整源场景缩放与透明边距核对通过 |
| 转换工具 | `scene`、`--plays 0/1`、`--export-scene-video` 正向 CLI 检查通过；错误 profile、预览模式、非 H.264、截取范围及非法次数明确拒绝。旧抠像和归一化函数保持不变，默认 APNG 封装复现已发布的旧资源摘要 |
| 版本、类型、架构、自动化 | `npm run check` 通过：46 项版本/分发、119 项前端、69 项 Python，共 234 项；73 个源文件架构检查通过。Rust 实现未改，本轮未重复其单元测试 |
| 浏览器动作 | CUA 可见 Chrome 实测视频自然尺寸 720×1280、duration 6.041667；5.785 秒仍播放，随后回到骑行。重复点击从 2.792 秒返回 0.227 秒，新旧节点不同，旧节点已脱离 DOM、暂停并移除 src |
| 浏览器取消与尺寸 | 暂停、换角色、收起均移除视频且没有残留错误；初次截图发现视频自然比例撑大网格，改为明确方形尺寸与 `object-fit: contain` 后，160/256px 两档均完整包含在角色框和视口内；修复后结束返回骑行仍通过，无 warn/error |
| 最终本地构建 | Tauri `build --no-bundle` 成功，最终 60 文件候选位于 `dist/OpenDesk-0.13.0/`；前端和 Tauri 嵌入视频摘要均等于生产 MP4。随附塔防仍为原 0.1.7 字节，没有变更或重发模块 |
| 最终原生启动 | 隔离数据下阿宝/阿沐初始图像 ready、设置往返、显示/隐藏/重开均通过；宿主 WebView/IPC 与冻结 worker 启动、重启、停止通过，worker PID 30012 / 71652 |

最终 EXE SHA-256 为 `07b08e344dcaa6d6669585f4769b41b3133d5c23d837ab306209d8eab7dd540c`；来源基线 `de5c9c0e040f5a882b848d5145af435827dd2a29`，工作树如实标记 dirty。初次存在视频尺寸问题的候选仅保留在 `.local/previous-builds/amu-thinking-before-video-size-fix/` 作诊断，交付路径已替换为最终重建。

浏览器实际动作验证与原生窗口启动是不同证据：本轮没有执行原生窗口内的新动作点击、实际多显示器/DPI或长期运行验收。未生成 0.13.0 安装器，未提交、推送或公开发布；此前公开版本及其产物保持原记录，新素材不继承 2026-10-22 的发布授权。

本机证据：`.local/new-companion-video/amu-action-04/processed/{verification.json,scene-video-verification.json}`、同级 `video-export-tests/results.json`、`regression/results.json`、`.local/amu-thinking-check.log`、`.local/amu-thinking-build-final.log`、`.local/amu-thinking-local-build.json`、`.local/amu-thinking-review/{browser-evidence.json,sizing-evidence.json,thinking-256-contained.jpg,thinking-160-contained.jpg}`、`.local/amu-thinking-native/20261023-104541-336/`、`.local/smoke/20261023-104546-327/`。浏览器验证使用独立预览，不修改真实设置，两次专用预览进程和标签已清理。

## 2026-10-22：App 与正式页签分别发布（0.12.0 / tower-assistant 0.1.7）

用户明确要求提交当前代码，并按 App、正式页签各自的版本提供下载；进一步限定主 App 仅随附塔防山贼助手，模块测试台及其他额外导入、非当前开发归属的包不上传。新增显式 `config/distribution.json`；打包及发布准备入口检查精确模块清单、实际目录内容、摘要和来源分支。`test-lab` 源码只用于开发验证，其基线与其他 fixture 由隔离 smoke 显式导入，不进入正式 App 或独立发布附件。

源码检查阶段 `npm run check` 已通过 46 项版本/分发边界测试、108 项前端和 69 项 Python 测试，共 223 项；类型、72 个源文件架构检查通过。新增用例覆盖未知/重复/测试模块公开拒绝、残留导入包拒绝、同版本异内容保护、缓存身份和发布产物缺失/篡改。旧构建目录已完整保留到 `.local/previous-builds/distribution-20261022/`，没有删除本机已导入包或用户选择。

源码提交并推送为 `5f56e901dd07a87663e8a8f77d0167e0fc5304bb`。App 与模块均从该干净提交构建，来源记录为 `dirty: false`，再准备 `dist/releases/app/0.12.0/`、`dist/releases/modules/tower-assistant/0.1.7/`。以下为本次实际执行结果：

| 验证 | 结果 |
|---|---|
| Rust 与格式 | 全部 34 项测试、fmt 检查通过；包含 fixture 索引缺失/重复、路径边界、身份和摘要拒绝。与上述 223 项合计 257 项自动化测试通过 |
| 测试启动前检查 | PowerShell 语法与 6 项无效 fixture 前置拒绝检查通过，拒绝时未启动宿主 |
| 构建 | Tauri release、NSIS、60 文件便携目录构建成功，`dist/app-build.json` 绑定实际提交与每个文件摘要；正式 bundle 仅塔防助手 0.1.7 |
| 原生宿主 smoke | WebView、IPC、设置往返、冻结 worker 启动/重启/停止通过；worker PID 6660 / 74280，退出无残留 |
| 原生页签 smoke | 确认初始目录仅塔防；从独立 fixture 导入测试台基线后，真实 iframe/worker 完成 `1.0.6 → 1.1.0 → 1.0.6`，UI 加载失败恢复、禁用、过期会话拒绝、新 ID 导入及选择持久化通过 |
| 原生宠物 smoke | 正式 0.12.0 分别显式选择阿宝与阿沐，图片 ready、设置往返、显示/隐藏/重开通过 |
| 内容审计 | 塔防 ZIP 70 文件，冻结业务仅 tower-assistant；宿主 worker 仅框架。App ZIP 60 文件逐项与目录及构建收据相同，唯一 `.ndpkg` 为塔防 0.1.7；没有 test-lab、fixture、原视频、imports/installed、私有模块或运行配置 |
| 安装器边界 | 核对 NSIS 实际编译输入清单，唯一页签同为塔防 0.1.7；安装器摘要与构建收据一致。未执行安装/卸载，不将清单核对当作安装测试 |
| 发布入口失败行为 | 实际调用独立发布入口时拒绝 `test-lab`；重复暂存已存在的模块版本目录明确失败，原包摘要不变 |
| GitHub CI | [main 提交](https://github.com/utxnimda/OpenDesk/actions/runs/39712678062)、[App 标签](https://github.com/utxnimda/OpenDesk/actions/runs/39712898819)、[页签标签](https://github.com/utxnimda/OpenDesk/actions/runs/39712898567) 均通过；页签标签额外核对公开清单与源 manifest 版本 |
| 远端附件 | App 6 个附件、独立页签 4 个附件均已从 GitHub 下载，逐个 SHA-256 与本地产物一致；App 随附及单独下载的塔防包字节相同 |

[OpenDesk v0.12.0](https://github.com/utxnimda/OpenDesk/releases/tag/v0.12.0) 与 [塔防山贼助手 v0.1.7](https://github.com/utxnimda/OpenDesk/releases/tag/modules/tower-assistant/v0.1.7) 已于北京时间 2026-10-22 10:50 公开发布，均非草稿；App 被设置为 Latest，插件独立发布不抢占 App 最新版入口。公开下载链接无登录请求返回 HTTP 200。旧 v0.6.0 Release 保留，未覆盖历史标签或附件；测试台未发布。

| 发布文件 | 字节数 | SHA-256 |
|---|---:|---|
| `OpenDesk_0.12.0_windows-x64_portable.zip` | 78,174,984 | `56666d7edb2cbf214368270d848285bd979e9ab85b0f525ba3fe22c60ac303b3` |
| `OpenDesk_0.12.0_x64-setup.exe` | 75,594,030 | `19b8d395e9b09f24b94e021d1e9ab4b40a96f7b63d3ed8cad3d9d885610c8960` |
| `tower-assistant-0.1.7.ndpkg` | 15,433,091 | `132e67dfaf67edfdda35245ec44ac6fb36fbea93370cb11276e173461e99a151` |

本次已执行 Git 提交、main 推送、两个版本标签推送及上述两个 Release 发布，范围依据用户 2026-10-22 的明确请求。未执行干净机器安装/卸载、多显示器/DPI 或长期运行验收，安装器未签名。远端依赖安装曾较慢，最终三个 CI 均成功，没有把等待期间的状态当作通过。

本机证据：`.local/distribution-check.log`、`.local/distribution-build.log`、`.local/distribution-rust-tests.log`、`.local/module-smoke-preflight-checks.json`、`.local/smoke/20261022-104120-946/`、`.local/module-smoke/20261022-104119-413-61f70e5f/`、`.local/distribution-companions-native/20261022-104513-089/`、`.local/app-release-download-verification.json`、`.local/module-release-download-verification.json`、`.local/release-downloads/20261022/`、`.local/release-ci-main.log`、`.local/release-ci-app-tag.log`、`.local/release-ci-module-tag.log`。这些本机文件、原始视频、fixture 和生成包没有进入 Git。

## 2026-10-21：阿宝命名与阿沐全身骑行素材（0.11.0）

第一只跑步角色正式显示为“阿宝”，保留稳定 ID `traveler-01`，97 帧动画及静态图的摘要没有变化。第二只“阿沐”使用本次补充的完整人物与自行车视频，ID 为 `amu-01`；此前裁切身体和车轮的近景视频未用于生产资源。

阿沐源视频为 145 帧、24 FPS、6.041667 秒。当前默认连续选取源帧 51–130（从 1 开始、含首尾），共 80 帧、3.333333 秒，避开片尾闭眼后回到开头的较大跳变；这是已向用户说明的可逆默认选择，不将未答复偏好视为明确选择。全 145 帧仍共同决定固定画布、缩放和底线，静态图仍取源帧 1。完整动作另存 `dist/companion-assets/amu-01/full-cycle.png`，不重复加入 App。两者都是 768×768 RGBA APNG，没有 AI 重画、插帧、逐帧居中或变速，不宣称严格无缝。

| 验证 | 本次实际结果 |
|---|---|
| 素材解码 | 阿沐默认 80 帧及完整 145 帧均经 Pillow、FFmpeg 独立解码，每帧像素与对应处理 PNG 完全一致；画布边界 alpha 全为 0，精确 1/24 秒时序及无限循环通过 |
| 可复现与回归 | 从原视频重新处理后得到默认短循环；完整动作与已检查候选逐字节相同。默认 purple 分支完整重建阿宝后，原两份资源摘要保持不变。三段原视频摘要均未变化 |
| 素材工具边界 | 8 类无效区间/profile 参数明确退出 2、未写处理帧；独立检查确认非空输出目录不被覆盖。FFprobe/FFmpeg 设置阶段超时，失败不返回成功；最终增加超时控制不改变像素算法，执行与最终工具摘要分别记录 |
| 版本、类型、架构与自动化 | `npm run check` 通过：33 项版本、108 项前端、69 项 Python 测试，共 210 项；72 个源文件架构检查通过。原生实现未变，本轮未重复 Rust 单元测试，31 项结果仍属于前一节 0.10.0 证据 |
| 浏览器交互 | CUA 控制的独立 Chrome 可见标签验证阿宝/阿沐选择、暂停由 loop 切 still、恢复切回 loop；仅有实际暂停与收起控件；两图自然尺寸 768×768、CSS filter 为 none，无背景入口，无 warn/error |
| 原生双角色 smoke | 0.11.0 真实 EXE 在两个独立数据根明确选择 `traveler-01`、`amu-01`，均通过图片 ready、设置往返、显示/隐藏/重开；测试完成退出 |
| 原生宿主 smoke | WebView、IPC、设置往返与冻结 worker 启动/重启/停止通过，worker PID 36160 / 54996；测试完成无该候选 worker 残留 |
| 构建与包 | Tauri release 与 NSIS 成功；独立便携目录 61 文件，ZIP 所有文件摘要与原目录一致。随附塔防 0.1.6、测试台 1.0.6 摘要与 0.10.0 完全一致，未重复模块版本切换 smoke |
| 正常桌面启动 | 替换本任务拥有的 0.10.0 实例，经 Explorer 启动 0.11.0，PID 10160；主界面与默认阿宝图片 ready、无 error。保留 Codex/浅色、152px、桌面宠物启用状态及全部模块选择 |
| 退役素材复核 | 当前源图、前端构建及 Tauri 编码资源共检查 14 个 PNG 文件，仅阿宝/阿沐四种摘要，无旧五份素材匹配，已撤回路径保持不存在 |

正常桌面核验第一次因 Windows PowerShell 默认编码误读含中文的 UTF-8 模块清单而失败；修正本机只读核验脚本的显式 UTF-8 读取后通过，没有改写应用数据或放宽模块路径校验。初次失败报告保留在 `.local/launch-0.11.0/verification-first-encoding-error.json`，不当作应用启动失败。

生产资源见 `apps/features/companion/assets/{traveler-01,amu-01}/`；阿沐默认循环 SHA-256 为 `1019ad07b9ef2421e409b7e8417ec99ec0bb8f4493fe265ad78f2c7c8cc03fc9`，完整动作 `d9ebec6db1999c6d08184f506b87efe6982e0d1e5cd188c59ac8876facdf8d00`。来源、选帧与工具信息在各自 `SOURCES.md` / `provenance.json` 中。原始视频和音轨未进入源码或应用包。

本地便携目录为 `dist/OpenDesk-0.11.0/`；ZIP、安装器及摘要位于 `dist/releases/0.11.0/`。ZIP 为 86,956,239 字节，SHA-256 `4f300c7c8ba84ce75795e1717206120826a7bdf979286d2921f27e0171d8cddd`；NSIS 为 83,772,512 字节，SHA-256 `c08815665a218f0fafec4b11d9d96cc810fa3597596c923efeee3d252fda7e0b`。未执行干净机器安装/卸载、多显示器/DPI、原生窗口手动拖动或长期常驻验收；浏览器截图和原生图片 ready 不冒充这些结果。未提交、推送或公开发布。

本机证据：`.local/new-companion-video/amu/candidate/selected-reproduction/{report.json,selection-verification.json,installation.json}`、同级 `final-purple-regression/selection-verification.json` 与 `range-validation/results.json`、`.local/companion-video-readonly-review.json`、`.local/two-companions-check.log`、`.local/two-companions-build.log`、`.local/two-companions-review/`、`.local/two-companions-native/20261021-180415-159/`、`.local/smoke/20261021-180420-800/smoke-result.json`、`.local/launch-0.11.0/verification.json`、`.local/two-companions-source-hashes.json`、`.local/replaced-companion-audit.json`。

## 2026-10-21：撤下未授权旧素材并接入用户视频宠物（0.9.1 / 0.10.0）

用户明确要求删除“小鸭薄荷”后，删除了五个原始 PNG/APNG、角色注册与旧来源说明；撤回本工程中含它的 0.8/0.9 宿主 EXE、便携 ZIP、安装器、四张预览截图和本任务参考克隆。使用 `cargo clean --package opendesk --release` 清理已确认嵌入素材的本 crate 构建产物，未清理第三方依赖或原 Pet 工程。旧版本的文字记录和摘要保留，旧 release manifest 标记为 withdrawn；下文历史截图或产物链接可能已失效，不代表这些已撤回文件仍可分发。

0.9.1 记录先撤下素材与空目录保护；用户随后提供第一段全身跑步视频并要求继续制作，0.10.0 接入新模型 `traveler-01`，显示名“旅途伙伴”。第二段骑行视频下半身和车轮被裁切，用户明确选择等待补充全身视频，故第二只仅作本机检查，没有进入生产角色目录。

新资源由用户第一段视频逐帧处理：去除紫底和地面投影，生成连续透明边缘，保留灰衣、鞋、背包及头发；全帧使用共同包围盒和固定基线，没有逐帧重居中、AI 重画或动作插值。输出为 768×768、97 帧、精确 24 FPS、4.041667 秒的 RGBA APNG 及同画布静态首帧。保留源视频站立—跑步—站立节奏，源首尾不是相同帧，因此不将其声称为完全无缝的新生成循环。

模型目前仅注册实际提供的 `idle` 与 `still`。`walk`、`wave`、`sleep` 改为可选，缺失或复用同一资源时不提供额外动作按钮；暂停与系统减少动效优先静态形象。显式空目录、失效模型与旧启用设置仍有守卫，避免创建无资源窗口或假成功动作。

| 验证 | 本次实际结果 |
|---|---|
| 素材完整性 | Pillow 与 FFmpeg 独立读回全部 97 帧，每帧像素与处理 PNG 完全一致；画布边界 alpha 全为 0；帧数、无限循环、精确时长均通过 |
| 可复现性 | 使用正式 `scripts/prepare-companion-video.py` 从原视频重新完整抽帧、处理、封装，APNG 与静态图均与生产资源逐字节一致；原始两段视频 SHA-256 前后不变 |
| 编码兼容处理 | 最初优化 OVER 封装在两个解码器之间出现差异，最终改为完整 SOURCE 帧并通过双解码检查；保留通过画面的像素和时序 |
| 版本、类型、架构、自动化 | `npm run check` 通过：33 项版本、108 项前端、69 项 Python 测试通过，72 个源文件的架构检查通过；Rust 0.10.0 的 31 项测试与最终 fmt 检查通过，共 241 项 |
| 浏览器交互 | 正式 App 读取 768×768 循环资源，暂停后明确切到 `still.png`；只显示暂停与收起等实际可用控件，没有虚构挥手/休息素材；浏览器检查与原生窗口实际点击是不同证据 |
| 原生宠物 smoke | 真实 EXE 以明确 `modelId=traveler-01` 启动，图片 ready、设置往返、显示/隐藏/重开全部通过 |
| 原生宿主 smoke | WebView、IPC、设置往返及冻结 worker 启动/重启/停止通过，worker PID 67264 / 24188，退出后无测试 worker 残留 |
| 模块与打包 | 随附塔防 0.1.6、测试台 1.0.6 的摘要与 0.9.0 已验证包完全一致，本轮未重复模块版本切换测试；生成 NSIS 与 61 文件便携包，ZIP逐文件摘要与目录一致 |
| 正常桌面启动 | 经 Explorer 启动 0.10.0，PID 20196；主前端与新模型图片 ready，启动无 error；保留用户 Codex/浅色、152px 宠物大小和模块选择 |
| 撤回核验 | 当前源素材、前端产物和 Tauri Brotli 编码资源共检查 6 个 PNG 文件，仅两种新摘要，无五种旧素材摘要；确认旧待撤回路径均已移除 |

新原始视频未放入源码或分发包，来源说明只记录用户提供并委托本地处理的事实，不推定额外公开分发许可。安装器已生成，未做干净机器安装/卸载、原生多显示器/DPI及长期运行验收。没有提交、推送或公开发布。

新素材位于 `apps/features/companion/assets/traveler-01/`，来源与参数见其 `SOURCES.md` / `provenance.json`；应用及本地包分别位于 `dist/OpenDesk-0.10.0/`、`dist/releases/0.10.0/`。上下文整理见[宠物资源重建上下文](companion-assets.md)。

本机证据：`.local/new-companion-video/reproduction/{report.json,verification.json,production-comparison.json}`、`.local/video-companion-check.log`、`.local/video-companion-native-tests.log`、`.local/video-companion-build.log`、`.local/video-companion-review/`、`.local/video-companion-native/20261021-171719-538/companion-smoke-result.json`、`.local/smoke/20261021-171759-403/smoke-result.json`、`.local/launch-0.10.0/verification.json`、`.local/removed-mint-assets.json`、`.local/withdrawn-companion-artifacts.json`、`.local/replaced-companion-audit.json`。

## 2026-10-21：OpenDesk 0.9.0 移除背景与氛围、重做深海透明风格

按用户后续要求移除「背景与氛围」整项功能：设置页分类、背景导入/读取 IPC、图片显示与缓存、场景/粒子、用户材质及动效调节均删除。`Personalization` 只保留宠物配置；旧 schema 1 的已知 `background` / `effects` 字段兼容读取后忽略，读取本身不改文件，显式保存时不再输出退役字段。未知字段、坏宠物配置和未来 schema 仍拒绝。已有图片文件不读取、不删除；图片专用 JPEG/WebP 依赖及本次为 Blob 预览增加的 CSP 能力一并撤回。

根据用户提供的界面参考图，将原 `glass` 布局重做并命名为「深海透明」，保留存储/协议 ID。采用 50px 顶部标签、190px 次级侧栏（最小窗口为 170px）、青色细边、低圆角和紧凑分区；建议深色配色使用蓝黑半透明分组和静态底色，浅色仍遵循主题变量。这里是应用内部的表面质感，不把主窗口改成透出其他桌面应用的透明窗口。其他五种风格和两种宠物模式保留。

| 验证 | 本次实际结果 |
|---|---|
| 版本、类型、架构与自动化 | `npm run check` 通过；33 项版本、95 项前端、69 项 Python 测试全部通过；72 个源文件的架构检查通过 |
| Rust 与格式 | `cargo test --release --locked --offline` 在 0.9.0 上 31/31 通过，`cargo fmt --check` 通过；覆盖旧背景字段兼容丢弃、宠物偏好保留、未来 schema/未知字段保护及退役 CLI 参数提前拒绝 |
| 浏览器外观 | 检查深海透明深色、浅色；设置仅三类、无背景/场景 DOM；1280×720 与 860×620 无宿主横向或 body 纵向溢出；最小窗口顶部标签完整，主内容无需额外滚动；检查时无 warn/error |
| 模块滚动与协议 | 显式模拟适配器配合真实跨来源 iframe/SDK；1280×720 下宿主 main 为 646/646、overflow hidden，iframe body 为 619/2432、overflow auto；收到 glass 材质、motion off，只有模块内部长内容滚动 |
| 原生宠物与升级设置 | 使用真实旧 0.8 设置但不提供旧背景图片，`--companion-smoke --enable-companion` 通过；宠物图片加载、显示/隐藏/重开和设置往返均成功，保存后的个性化只含 pet，未创建壁纸目录 |
| 原生宿主 smoke | WebView、IPC、设置往返、打包 worker 启动/重启/停止通过；worker PID 81852、50004，测试退出后无候选 worker 残留 |
| 原生模块 smoke | 真实 iframe/worker 完成 `1.0.6 → 1.1.0 → 1.0.6`，新增页签、禁用拒绝、不兼容原件保留、旧会话拒绝和 UI 失败恢复通过 |
| 本地出包 | Tauri release、NSIS 与 61 文件便携包生成成功；ZIP 逐文件 SHA-256 与原件一致；塔防助手 0.1.6、测试台 1.0.6；来源仍如实标记 dirty |
| 实际切换启动 | 经 Explorer 正常启动 0.9.0，PID 30152，前端和桌面宠物 ready，启动无 error；普通桌面数据视图下核对退役设置已移除、其他偏好与模块选择保持、原背景文件 SHA-256 未变；现有 Codex 风格与跟随系统配色保留 |

当前程序为 `dist/OpenDesk-0.9.0/OpenDesk.exe`；安装器、ZIP 和校验清单位于 `dist/releases/0.9.0/`。浏览器截图是实际前端预览，模块布局截图来自明确标识的模拟夹具，不冒充原生窗口点击。未进行干净机器安装/卸载、原生窗口拖动或多显示器/DPI 实机验收。宠物透明矩形鼠标命中的已有边界保持。没有 Git 提交、推送或公开发布。

本机证据：`.local/remove-background-check.log`、`.local/companion-native-tests-final.log`、`.local/remove-background-build.log`、`.local/transparent-style-review/`、`.local/companion-native/20261021-163034-990/companion-smoke-result.json`、`.local/smoke/20261021-163048-079/smoke-result.json`、`.local/module-smoke/20261021-163142-878-0b048be4/module-smoke-result.json`、`.local/launch-0.9.0/verification.json`。

## 2026-10-21：OpenDesk 0.8.0 背景、流光玻璃与宠物陪伴

设置新增「背景与氛围」「宠物陪伴」分类，增加第六种流光玻璃布局、三处背景位置、磨砂材质、星尘/樱花及可关闭动效。壁纸由 Rust 有界导入并保存到应用数据目录，前端仅持有图片标识和受控显示数据；示例原图未加入源码或分发包。前端使用可释放的 Blob URL 显示大图，避免大型 data URL 写入 CSS 变量后失效。

宠物提供应用内与桌面两种模式。桌面模式由主应用进程创建独立透明窗口，关闭宠物为临时隐藏，退出应用销毁宠物；应用内模式可拖动、收起和唤回。角色资源来自用户指定 Pet 仓库的固定提交，经过显式组合根注入框架，未引入原工程的网络、音频和 Electron 行为。资产来源和实际授权信息见 `apps/features/companion/assets/SOURCES.md`。

| 验证 | 本次实际结果 |
|---|---|
| 版本、类型、架构与自动化 | `npm run check` 通过；33 项版本、94 项前端、69 项 Python 测试全部通过；76 个源文件的架构检查通过 |
| 原生测试与格式 | `cargo test --release --locked` 30/30 通过；`cargo fmt --check` 通过。覆盖旧设置补全、壁纸尺寸/格式/路径边界、窗口缩放后坐标约束、验证入口参数及普通单实例保留 |
| 浏览器背景与氛围 | 使用指定的 6015×4093 示例图片实际导入预览；整窗、工作台封面、导航区切换，模糊滑条和关闭动效均检查；流光玻璃设置页只有 `main-content` 一个纵向滚动容器；检查时无浏览器 warn/error |
| 浏览器宠物交互 | 实际点击挥手显示气泡、暂停切换静态资源、拖动改变位置、收起后唤回，图片加载成功；此处使用应用内模式，不冒充原生桌面拖动验收 |
| 新风格模块滚动与同步 | 显式模拟适配器配合真实跨来源 iframe/SDK；1280×720 下 glass 宿主 main 高度/内容均 619，iframe body 为 592/4303；anime 宿主均 575，iframe 为 548/3612。宿主为 hidden，iframe 为 auto；风格、材质和动效同步正确，切换后仍为同一实例 `browser-fixture-1` |
| 原生个性化 smoke | 发布 EXE 导入示例图，得到 2560×1742 规范化背景；设置落盘往返、壁纸读取、宠物真实图片加载、显示/隐藏/重新显示全部通过，角色为 `mint-duck`，宿主退出码 0 |
| 原生宿主 smoke | WebView 挂载、IPC、设置往返及冻结 worker 启动/重启/停止通过；worker PID 为 62408、69816，测试后无候选目录下进程残留 |
| 原生模块 smoke | 真实 iframe/worker 完成 `1.0.5 → 1.1.0 → 1.0.5`；新增模块、禁用拒绝、不兼容原件保留、过期会话拒绝及 UI 失败恢复通过 |
| 本地构建与便携包 | Tauri release 与 NSIS 生成成功；便携目录 61 文件，ZIP 逐项 SHA-256 与目录原件一致；产品元数据为 OpenDesk 0.8.0；随附塔防助手 0.1.5、测试台 1.0.5，包来源如实标记 dirty |

候选位于 `dist/OpenDesk-0.8.0/`，ZIP、安装器、摘要及来源清单位于 `dist/releases/0.8.0/`。验证期间保留用户自行运行的 `dist/OpenDesk/` 旧实例，不覆盖其文件。首次候选提前退出且没有生成报告，未计为通过；包含最终验证入口的重新构建通过上述三种原生 smoke。只有显式绝对测试数据根下的验证模式跳过单实例，普通启动仍保持单实例；WebView2 缓存不因此完全隔离。并行保留旧实例时，日志如实记录原有全局快捷键已被注册的 warning，不把该次 smoke 当作快捷键验收。

当前限制：桌面透明窗口的矩形范围仍参与鼠标命中，没有实现按图片透明像素穿透；原生窗口拖动、实际多显示器/DPI、长时间常驻与干净机器安装/卸载未验证。安装器已生成，不代表已安装或签名。当前改动未提交、推送或发布 GitHub Release。

用户确认切换后，0.8.0 于当日 16:16 通过 Explorer 正常启动，进程 PID 78184；主前端、宠物图片就绪，示例背景导入，普通桌面数据视图中的随附新模块安装完成，本次启动无 error。直接从 Codex 的打包运行环境启动时，Windows 将新建 AppData 目录重定向至该包的 LocalCache，导致路径包含检查拒绝；普通 `Shell.Application` 调用也未改变这一上下文。通过 Explorer 打开仅含指定启动参数的本地快捷方式后，查询进程返回 `APPMODEL_ERROR_NO_PACKAGE`，问题消失；没有改动模块存储校验或安全策略。该重定向行为可参考 [Microsoft 的 MSIX 文件系统说明](https://learn.microsoft.com/en-us/windows/msix/desktop/desktop-to-uwp-behind-the-scenes)。此前在打包环境取得的配置快照属于另一合并视图，不能当作普通桌面数据的逐字节升级前快照；后续验证已从正常桌面上下文单独保存基线。该过程的证据位于 `.local/launch-0.8.0/20261021-161116-199/actual-startup-verification.json` 与 `.local/explorer-launch-package-identity.json`。

本机证据：`.local/personalization-check-final.log`、`.local/personalization-native-tests-final.log`、`.local/personalization-build-final.log`、`.local/personalization-review/`、`.local/personalization-native/20261021-154503-499/personalization-smoke-result.json`、`.local/smoke/20261021-154524-973/smoke-result.json`、`.local/module-smoke/20261021-154559-922-a00edc09/module-smoke-result.json`。

## 2026-10-20：OpenDesk 0.7.0 五种界面风格与模块滚动

在原简洁风格上增加 Codex、Cursor IDE、现代 Web 与二次元布局，风格与已有配色分别选择。设置支持布局缩略图、显式建议配色、即时预览与保存；重复点击当前设置入口保持预览，保存期间锁定草稿控件。旧 schema 1 文件缺少 `uiStyle` 时只在内存中补为 `simple`，未知值拒绝并保护原文件。

模块外壳改为窗口剩余空间中的 flex 布局，去除固定 650px iframe 高度、重复卡片边框和重复模块标题。宿主不测量或操作跨来源模块 DOM；业务文档的长内容由 iframe body 滚动。协议 1 新增可选 `uiStyle`，旧消息与旧包保持兼容。塔防助手 0.1.4、测试台 1.0.4 包含新样式，用户原有包选择不自动替换。

| 验证 | 本次实际结果 |
|---|---|
| 版本、类型、架构与自动化 | `npm run check` 通过；33 项版本、77 项前端、69 项 Python 测试通过，61 个源文件的架构检查通过 |
| 原生测试 | `cargo test --release --locked`：15 项通过，包含五种风格落盘重读、旧设置兼容和未知值保护 |
| 浏览器外观 | 查看五种风格工作台与设置缩略图，检查默认窗口和最小桌面尺寸 |
| 浏览器模块布局 | 显式模拟 HostAdapter，使用真实 App、PackageFrame、跨来源 iframe、MessageChannel、SDK 和共享 CSS；五种风格在 1180×800、860×620 下，宿主 html/body/main 均无纵向溢出，main overflow 为 hidden，iframe body 为 auto 且长内容可溢出；无宿主横向溢出 |
| 浏览器设置与协议 | 界面操作保存五种风格后模块收到对应值；切换期间实例 generation 保持；同页导航不取消预览，未保存离开恢复，保存后重载保持 |
| 五种原生启动 | 五份独立数据根分别预置五种风格，真实发布 EXE 均报告 frontendMounted、IPC、设置往返通过，保存后的 uiStyle 与预置值一致 |
| 模块运行 | 真实桌面模块 smoke 通过 `1.0.4 → 1.1.0 → 1.0.4`，新增页签、禁用拒绝、不兼容原件保留、过期会话拒绝与 UI 失败恢复通过 |
| 构建与正常启动 | 0.7.0 NSIS、61 文件便携目录和 ZIP 生成；默认用户数据根启动成功，窗口响应且日志记录 frontend.ready，没有本次启动 error |

浏览器回归夹具仅提供测试设置与目录，不使用真实 worker；其 DOM 尺寸和协议证据不冒充原生执行。当前浏览器工具无法向该跨来源 iframe 发送点击/键盘事件，因此未用其证明滚轮操作或点击计数器保留；原生模块执行由独立的桌面 smoke 验证。没有进行完整可访问性审计或干净机器安装验收。

证据位于忽略目录：`.local/ui-style-check.log`、`.local/ui-style-rust-tests.log`、`.local/ui-style-build.log`、`.local/ui-style-review/scroll-metrics.json`、`.local/ui-style-review/settings-flow.json`、`.local/ui-style-native/results.json`、`.local/module-smoke/20261020-204641-556-ac6cb709/module-smoke-result.json`。布局测试夹具及其操作步骤位于 `.local/ui-style-fixture/`，未引入生产组合根。

当前改动未提交或推送，没有发布 0.7.0 GitHub Release；本地产物如实标记工作区 dirty。旧 0.6.0 生成目录在 `.local/previous-builds/20261020-ui-styles/` 中保留。

## 2026-10-20：OpenDesk 0.6.0 改名、清理及打包启动

按用户要求，将当前应用名称、O 字母图标、窗口/托盘、应用标识、Python 包、worker、构建变量和发布产物统一为 OpenDesk。标识为 `net.nimda.opendesk`；运行与构建变量使用 `OPENDESK_*`。既有版本历史不重写，宿主追加 `0.6.0`、`core.workbench` 追加 `0.4.0`，自带塔防助手与测试台分别发布 `0.1.3`、`1.0.3`。

模块 protocol 1 保留既有消息标识；hostApi 1 的旧模块数据目录环境变量作为兼容别名指向同一个新目录，不创建旧目录。修正 PowerShell smoke 脚本清除及恢复环境变量的方法，避免将原本不存在的变量恢复为空字符串。

| 验证 | 本次实际结果 |
|---|---|
| 工具链 | Windows x64；Node 24.14.1、Python 3.12.10、Rust/Cargo 1.99.0、VS 2022/MSVC 14.44、Windows SDK 10.0.26100.0、WebView2 155.0.4283.62 |
| 版本、类型及边界 | `npm run check` 通过；33 项版本测试、63 项前端测试、69 项 Python 测试通过，60 个源文件的架构边界检查通过 |
| 原生测试 | `cargo test --release --locked`：12 项 Rust 测试通过 |
| 发布构建 | `npm run build` 通过，生成 `OpenDesk.exe`、`opendesk-worker.exe`、NSIS 安装器及完整便携目录 |
| 桌面 smoke | `frontendMounted`、`ipc`、`settingsRoundTrip` 为 true；后台启动、重启及停止通过，无残留测试 worker；脚本退出后数据目录覆盖变量不存在 |
| 模块 smoke | 真实页面及 worker 完成 `1.0.3 → 1.1.0 → 1.0.3`，验证新增页签、禁用拒绝执行、不兼容原件保留、旧会话拒绝、UI 失败恢复及独立模块不受影响 |
| 正常启动 | 实际打开 `dist/OpenDesk/OpenDesk.exe`，窗口标题 OpenDesk、窗口可响应；默认目录为 `%APPDATA%\net.nimda.opendesk`，日志记录 `frontend.ready`，本次启动无 error |
| 旧应用清理 | 已核对并删除旧 `net.nimda.nimdadesk` 的 Roaming 数据与 Local/WebView 缓存，以及本工程旧品牌的生成包、临时运行数据和原生构建产物；未发现旧品牌安装记录或持久环境变量 |

便携 ZIP 包含 61 个文件，文件名检查没有旧品牌、私有部署模块、虚拟环境或本机配置。Windows EXE 的 ProductName/FileDescription 为 OpenDesk，ProductVersion 为 `0.6.0`。本次生成产物位于 `dist/releases/0.6.0/`，附 `SHA256SUMS.txt` 和 `release-manifest.json`。

本机证据：`.local/check-opendesk-20261020.log`、`.local/rust-tests-opendesk-20261020.log`、`.local/build-opendesk-20261020.log`、`.local/smoke/20261020-195756-520/smoke-result.json`、`.local/module-smoke/20261020-195831-826-1db6901c/module-smoke-result.json`、`.local/launch-opendesk-20261020.json`、`.local/legacy-cleanup-20261020.json`。

上述验证与出包在源码提交前完成，产物来源如实保留构建时的工作区 dirty 状态。安装器已生成但未执行安装，未签名、上传或发布；后续源码提交和推送状态以 Git 历史与远端核验为准，不反向改写已生成产物的来源身份。

## 2026-10-19：v0.5.0 本地提交与交付门禁

用户已确认当前效果并明确授权打包、提交本地 Git。本轮提交范围是模块包框架、测试页签、外观改进及配套测试/文档，共65个文件；不含运行数据、游戏资源、截图、依赖、安装器或其他生成二进制。以下历史段落中的“未提交”描述各次实现验收当时的状态，后续提交以 Git 历史为准。

提交前重新执行 `npm run check`：33项版本测试、63项前端测试、69项Python测试通过，类型与架构检查通过；12项Rust测试及fmt/Clippy通过。待提交文件与忽略规则已复核，`git diff --check`通过。

交付流程从提交后的干净工作区构建宿主，版本页记录该提交。塔防助手0.1.2、测试台1.0.2沿用此前已验证的不可变包及原source身份，不为了改变dirty标记而重写同版本包。外部交付清单分别记录宿主提交、包的原始来源、版本和SHA-256，不能把二者冒充同一次构建。

最终安装器、便携ZIP、独立模块包与校验清单位于忽略入库的 `dist/releases` 中，实际打包与发布程序运行证据保存在 `.local/release-0.5.0`。安装器生成和本地提交不代表已安装、签名、上传GitHub Release或推送远端；本轮不执行这些操作。

## 2026-10-19：v0.5.0 配色细节复审与四套新外观

根据实际粉色预览复审区域层次、强调色、次级按钮、主题卡和窄窗口：减少粉色铺底，调整为低饱和莓粉；独立定义普通边框、控件边框和主按钮文字。新增海盐蓝、松石绿、暖砂岩、石墨夜，共七种实际配色及跟随系统选项。主题卡使用同源颜色变量展示微缩界面，保存按钮移至设置页标题旁；具体判断见 [外观与配色](appearance.md)。

| 验证 | 实际结果 |
|---|---|
| 源码与回归 | 33 项版本测试、63 项前端测试、69 项 Python 测试通过；类型与60源文件架构检查通过 |
| 原生设置 | 12 项 Rust 测试通过；主题保存/新store重读覆盖全部8种设置，未知主题保护保留；fmt/Clippy通过 |
| 颜色 | 正式工程 themes.css 的56组关键不透明色对通过设定的4.5文字/3控件阈值；这是指定色对检查，不是完整可访问性审计 |
| 浏览器 | 实际预览优化后的樱花与四种新增外观；860px内嵌正式预览采用两列，无名称挤出；Tab/空格成功从樱花切到海盐蓝 |
| 发布产物 | 0.5.0便携目录和31.88MiB NSIS安装器生成；未运行安装器 |
| 发布程序 | 隔离数据根预置 graphite，真实模块smoke和核心smoke均通过；两次实际启动及设置往返后仍保存graphite，无遗留测试worker |

实际模块链路验证了测试台 `1.0.2 → 1.1.0 → 1.0.2`、不兼容原件保留、加载失败恢复、旧token拒绝、开关与新增页签。协议1继续发送合法的基础light/dark；graphite回退dark，由契约测试明确覆盖，旧包不会因未知appearance拒绝握手。像素观感由浏览器截图验证，不能据此宣称所有原生窗口控件均已人工点验。

两份自带包为塔防助手0.1.2、测试台1.0.2。主题变量提取到themes.css，与预览和包构建共用，颜色文件已纳入模块缓存指纹。测试使用隔离目录，未改写用户旧包选择或正常外观配置；旧便携目录保留在 `dist/NimdaDesk-before-palettes-20261019-173355`。

本机证据（忽略入库）：

```text
.local/palette-verification/source-checks.log
.local/palette-verification/native-tests.log
.local/palette-verification/clippy.log
.local/palette-verification/release-build.log
.local/palette-verification/check-palettes.mjs
.local/palette-verification/report.json
.local/palette-verification/nimdadesk-palettes-sakura.png
.local/palette-verification/nimdadesk-palettes-graphite.png
.local/palette-verification/nimdadesk-palettes-narrow.png
.local/palette-verification/run-palette-smoke.ps1
.local/palette-verification/desktop-20261019-173642/module-smoke-result.json
.local/palette-verification/desktop-20261019-173642/smoke-result.json
```

未提交、推送、打标签或发布。没有运行干净机器安装/卸载与长期常驻验收。

## 2026-10-19：v0.4.0 樱花浅色外观

新增 NimdaClaw 原 `sakura`／「樱花浅色」配色：`#faf5f7` 背景、白色面板、`#e8d4dc` 边框、`#db2777` 强调色。保留 NimdaDesk 布局与字体，侧栏固定颜色改为主题变量。设置支持即时预览、明确保存，以及下次启动恢复。原参考来源及旧页签兼容行为见 README。

主题通信保留协议 1 的 `theme: light|dark`，可选 `appearance: sakura` 由新 SDK 识别，旧 SDK 继续使用浅色。新随附包升级为塔防助手 0.1.1、测试台 1.0.1；不覆盖旧包摘要，也不自动替换用户旧版本选择。

| 验证 | 实际结果 |
|---|---|
| 源码 | 33 项版本测试、56 项前端测试、69 项 Python 测试通过，类型与 60 源文件架构检查通过 |
| Rust | 12 项测试通过，包括四种主题保存后以新 store 读取、未知主题保留原件；fmt/Clippy 通过 |
| 浏览器预览 | 实际选择樱花浅色，检查侧栏/设置卡/面板/文字；切回深色正常；保存按钮在无宿主预览中继续禁用 |
| 发布构建 | 0.4.0 便携版及 NSIS 安装器生成成功；未运行安装器 |
| 隔离桌面验证 | 全新数据根预置 sakura，实际发布 EXE 完成模块 smoke 和核心 smoke；两次进程启动及设置往返后仍保存 sakura，退出后无测试 worker 遗留 |

模块 smoke 在这次主题设置下验证了 `1.0.1 → 1.1.0 → 1.0.1` 的真实 iframe/worker、旧 token 拒绝、不兼容原件保留、坏页面恢复、新页签和开关；没有以静态截图代替运行证明。浏览器截图展示外观，不宣称原生窗口所有控件已逐项人工点击。

本机证据（忽略入库）：

```text
.local/sakura-verification/source-checks.log
.local/sakura-verification/native-tests.log
.local/sakura-verification/clippy.log
.local/sakura-verification/release-build.log
.local/sakura-verification/settings-preview.png
.local/sakura-verification/run-sakura-smoke.ps1
.local/sakura-verification/desktop-20261019-171852/module-smoke-result.json
.local/sakura-verification/desktop-20261019-171852/smoke-result.json
.local/sakura-verification/desktop-20261019-171852/config/framework/settings.json
```

用户正常配置没有改为测试主题；默认仍跟随系统，用户可自行保存外观。旧便携目录保留于 `dist/NimdaDesk-before-sakura-20261019-171603`；旧默认压缩包保留于 `.local/sakura-verification/previous-bundled`，已安装旧版本不受影响。没有 Git 提交、推送、打标签或发布。

## 2026-10-19：v0.3.0 本地独立页签包与模块测试台

正式工程 `E:\Workspace\Fun\NimdaDesk` 已接入 `.ndpkg` 本地导入、独立前端/worker、版本选择、启停、失败原件保留与就绪前失败恢复。App 默认包含 `tower-assistant@0.1.0` 和 `test-lab@1.0.0`。本轮是基于 `327e3a0577f3ccbe2181d91806b96cf46d2f6562` 的未提交构建，来源如实标记 dirty；没有提交、推送、打标签或发布。

| 检查 | 实际结果 |
|---|---|
| 源码检查 | 类型、60 个源文件架构边界、33 项版本规则测试、54 项前端测试、69 项 Python 测试通过；无跳过 |
| Rust | 11 项测试通过；`cargo fmt --check` 和 `cargo clippy --locked --all-targets ... -- -D warnings` 通过 |
| 模块产物 | 两份自带包、四份明确标识的 fixture 生成；含 worker 的产物真实验证身份/回显/非法参数/退出 |
| 发布构建 | Vue、核心 worker、Tauri release、便携目录以及 31.88 MiB NSIS 安装器生成成功；未执行安装器安装 |
| 发布 EXE 核心 smoke | WebView/Vue 挂载、IPC、设置往返、参数错误后进程保留、worker 停止后重启均通过；退出码 0，无残留核心 worker |
| 发布 EXE 模块 smoke | 独立 iframe 身份确认和真实 MessageChannel→Tauri→冻结 worker 回显通过；见下方详细证据 |

模块测试使用全新隔离框架数据目录，从系统临时目录启动实际便携 EXE，清除源码 Python/worker 覆盖。测试先等待页面自身自动 echo，之后再做后端身份核对，不用界面上的版本文字替代执行证据。

- 实际前端与后台依次使用 `test-lab@1.0.0 → 1.1.0 → 1.0.0`，返回 marker 分别为 `v1-baseline → v1.1-enhanced → v1-baseline`；后台 PID 分别为 47172、42256、22372。
- 导入 `hostApi=99` 的 2.0.0 包被拒绝，原始文件仍存在，原活动实例不变。
- 导入合法但不发送 SDK hello 的 1.2.0 页面，真实等待页面超时后自动恢复 1.0.0；恢复 worker PID 56220，页面重新握手并成功 echo，失败原因保留。
- 切换 B 的过程中，独立 A（塔防助手）的 token 与 worker PID 保持不变。本次只启动 A 的身份握手，没有读取游戏或存档，也没有据此宣称 A 的全部业务操作完成验收。
- 旧版本 token、停用后的当前 token 均不能继续调用；等待父界面实际关闭旧 iframe 后，重新启用成功。
- 导入新 ID `test-extra@1.0.0`，选择并启用后，真实新页签与独立 worker PID 23384 成功回显。
- 关闭模块管理器后，从同一 registry 创建新管理器，精确版本选择与启用状态保持；这属于持久化配置重载验证，不冒充跨崩溃事务恢复。
- 最终退出码 0，按本次测试根下的精确路径检查，无残留模块 worker。

本机证据（忽略入库）：

```text
.local/module-implementation/source-checks.log
.local/module-implementation/native-tests.log
.local/module-implementation/clippy.log
.local/module-implementation/release-build-final.log
.local/module-smoke/20261019-170418-246-b0bc83b9/module-smoke-result.json
.local/module-smoke/20261019-170418-246-b0bc83b9/logs/framework.jsonl
.local/smoke/20261019-170447-527/smoke-result.json
```

真实验收曾暴露 Windows 解压后目录落位的暂态拒绝访问；同路径延迟 rename 探针成功且没有修改权限。现仅对同 store 目录 rename 的 Windows 5/32/33 错误进行最多 2 秒有界等待重试，保留路径/阶段/OS 错误上下文，目标存在时绝不覆盖。新增回归验证源和既有目标均保留；修复后的真实首次导入通过。另一轮 smoke 在界面尚未处理停用事件时立即启用导致超时，测试已改为等待真实 iframe 关闭确认，再执行下一步。

当前限制：UI 自动恢复只覆盖当前宿主会话内、就绪确认前的加载失败；不支持跨宿主崩溃的待确认选择事务或自动数据格式迁移。模块 smoke 通过宿主测试协调器调用真实导入入口并使用真实 WebView/worker，不包含手工点击系统文件选择器的验收。安装/卸载、干净机器、长期常驻及所有按钮的人工体验验收仍未执行。

## 2026-10-18：v0.2.1 Windows Git 来源识别修复

首次推送 `v0.2.0` 后，GitHub Actions 39134785704（迁移前运行 ID 39134785704） 在 Git 来源测试中失败：同一 Windows 目录的路径表示不同，被误判为未知仓库。本机复现了小写路径无法识别；改用 BigInt 文件系统目录身份比较，兼容大小写与短路径别名，同时保留嵌套源码目录的拒绝判断。应用升为 `0.2.1`，仅 `core.versioning` 升为 `0.1.1`，已推送的旧版本标签保持不变。

本次提交前，`npm run check` 通过：33 项版本测试（包含大小写路径回归）、41 项前端测试、类型及 43 个源文件架构边界检查；69 项 Python 测试中 68 通过、1 项因本机符号链接权限跳过。`npm run build:web` 与 `git diff --check` 通过。远端本次结果以该提交对应的 Actions 为准；本段记录不提前宣称推送后检查已通过。

推送后补充：提交 `8a097a2ab5e4d5030567a70ee5679d04f7f0e3aa` 的 main 检查（迁移前运行 ID 39135318788） 与 v0.2.1 标签检查（迁移前运行 ID 39135318627） 均已成功完成。浏览器版本页复核显示 `v0.2.1`、5 项功能、3 个应用版本，Git 短提交号 `8a097a2ab5e4` 与干净工作区标记一致；版本追踪功能为 `0.1.1`，按该功能筛选可见新增与修复两次更新。此结果对应上述提交，不代表未来提交的检查状态。

## 2026-10-18：v0.2.0 版本体系与 Git 交付准备

应用版本统一为 `0.2.0`，五项功能有各自的稳定 ID 与独立版本。`config/version.json` 生成 CHANGELOG，并同步 npm、Tauri 与 Cargo 的版本；构建时读取 Git 提交及 dirty 状态，客户端没有新增文件或命令执行能力。

| 检查 | 实际结果 |
|---|---|
| `npm run check` | 版本一致性、43 个源文件架构边界及类型检查通过；33 项版本工具测试、41 项前端测试通过；69 项 Python 测试中 68 通过、1 跳过 |
| 版本工具行为 | 临时工程内验证草稿准备、仅变更功能升级、重复/回退/非法版本拒绝、全文件预检、写入失败回滚、锁文件和 CHANGELOG 漂移检测 |
| Git 构建身份 | 临时 Git 工程验证 clean、未跟踪文件、已修改文件、无 Git 的源码目录及嵌套源码目录；未知来源不冒充某个提交 |
| `npm run build:web` | 生产前端构建通过，包含版本清单与构建时 Git 身份 |
| `npm run desktop:test` | NimdaDesk `0.2.0` 编译通过，2 项 Rust 测试通过 |
| 开发桌面 | Tauri 重新编译并启动 `0.2.0`，日志确认 `frontend.ready` 与 IPC 连接 |

正式浏览器预览的「版本与更新」页已实际验证：侧栏版本按钮进入页面，显示 `v0.2.0`、5 项功能、2 个应用版本、真实构建时 SHA 与未提交标记；按地图详情筛选后仅保留该功能的 1 次更新，选择全部恢复完整历史。截图为忽略入库的 `.local/version-page.png`、`.local/version-feature-history.png`。浏览器页面验证不等同于原生窗口按钮验收。

Python 跳过项仍是当前 Windows 账户缺少创建符号链接权限。此次未重跑安装器、完整 release 构建或干净机器安装；上一节之前的真实游戏/冻结 worker 证据保留在下方，不重复冒充本轮执行。

GitHub Actions 配置在主分支、应用标签和 PR 上执行版本、类型、边界、测试与前端构建，应用标签另核对清单版本。工作流只授予仓库读取权限，官方 Actions 依赖固定到提交；不上传游戏资源、存档或安装器。在本地验收完成时，远端运行尚待推送后触发，不能用本地结果代替远端结果。

本轮用户明确授权提交并推送当前源码与版本体系。暂存范围仅包含工程源码、配置、测试和文档；已复核 `.local/` 快照、游戏图标、依赖目录、生成产物和本机路径配置均未入库。最终提交及标签以 Git 历史和远端引用为准。

## 2026-10-18：对比图图标与对象详情

本轮新增游戏原生人物/灵物图标、地图物品名称与基础灵气、人物职业/工作/穿戴、灵物等级/品质/五行、前后位置与物品绑定详情。原有规划算法没有修改。

| 检查 | 实际结果 |
|---|---|
| `npm run check` | 类型与 41 个源文件的架构边界检查通过；33 项前端测试通过；69 项 Python 测试中 68 通过、1 跳过 |
| Python 跳过项 | Windows 当前账户无法创建符号链接；其余存档路径、图标白名单、资源大小和裁剪边界测试通过 |
| `npm run build:web`、`npm run build:worker` | 前端生产构建与含固定 Pillow 13.0.0 的 worker 目录包生成成功 |
| 源码及冻结 worker | 均从系统临时目录启动，清除 Python 源码路径覆盖；握手、读取最新存档、分析、分批图标读取和退出通过 |
| 图标读取 | 124 个不同的人物、灵物、装备图标全部命中，无占位警告；32/32/32/28 四批，冻结 worker 各批 0.620–0.835 秒，最大 290,182 字节，低于 8 秒/2 MiB 协议限制 |
| 开发版桌面 | 更新 worker 后 Tauri 自动重新编译启动；21:08:15 日志记录 `frontend.ready`，Vue 挂载和 IPC 连接成功 |

此次最新真实存档为 `save:ea3save.dat`，索引时间北京时间 **2026-10-18 20:57:17**，游戏内 49 年第 121 天 9:00。读取 44 人、88 件仓库灵物、34 件已摆灵物；结果为 **615.8 → 992.0**，5 台、3 处设施、2 人搬动，10 次灵物绑定变化、26 个有序步骤。人物装备按实际装备反向绑定校验，前后图分别按各自 `itemId` 显示，卸下后的台显示为空台。

游戏包与 8 个 `.dat` 文件在完整读取前后的 SHA-256 一致。冻结验收脚本、快照、PNG 图标缓存及报告留在忽略入库的 `.local/verify_tower_icons.py`、`.local/tower-inspection.json`、`.local/tower-analysis.json`、`.local/tower-visuals.json`、`.local/tower-icon-verification.json`。最新 `.local/tower-comparison.svg` 包含内嵌 PNG、人物名称、物品灵气和悬停详情，大小 1,243,066 字节；SVG 是静态图，点击详情在应用内使用。

Chrome 隔离回放页面使用正式 Vue 组件和以上真实快照，明确标注没有连接游戏/worker。已实际点击生成并验证图标、名称、灵气、人物与灵台选择、Enter/Space 键、双图同对象高亮、详情跳转、同格对象切换和关闭。详情展开前后地图面板均为 `1183×488`；关闭后详情与高亮均清除。截图为 `.local/tower-icons-comparison.png`、`.local/tower-person-details.png`、`.local/tower-spirit-details.png`。这项验收不等同于原生桌面 IPC 点击；本轮未重新执行原生窗口截图。历史开发日志有一条 ResizeObserver 通知警告，本轮增加仅在尺寸变化时更新布局，回放没有可见错误，未做浏览器控制台专项收集。

本轮未执行 NSIS 安装或完整发布构建，未提交或推送 Git。下面的首次模块验收使用当时较早的存档，结果保留为历史证据。

## 2026-10-18：塔防山贼助手

本轮在中文路径的 Windows 工程中验证，使用 Node 24.14.1、Python 3.13.9、项目固定 Rust 1.99.0。以下是本轮实际结果；后面的 2026-10-15 内容为原项目历史记录，不代表本轮重新执行过发布安装测试。

| 检查 | 实际结果 |
|---|---|
| `npm run doctor` | Node、Python、Rust、Cargo 均通过 |
| `npm run check` | 类型检查、38 个源文件的架构边界检查通过；27 项前端测试通过；54 项 Python 测试中 53 通过、1 跳过 |
| Python 跳过项 | 当前 Windows 账户无法创建实际符号链接；路径穿越及非法存档编号拒绝测试已通过 |
| `npm run desktop:test` | 2 项 Rust 测试通过 |
| `cargo fmt --check` | 通过 |
| `cargo clippy --locked --all-targets ... -- -D warnings` | 通过 |
| `npm run build:web`、`npm run build:worker` | Vue 生产构建和包含游戏模块的 Python 目录包生成成功 |
| 冻结 worker 验收 | 从系统临时目录启动，清除源码 Python 路径覆盖，依次完成握手、发现目录、读取、分析、退出；约 1.32 秒，最大响应 98,307 字节 |
| 开发版桌面启动 | Tauri 编译通过；实际日志记录 `frontend.ready`，Vue 挂载且 IPC 连接成功 |

真实存档使用游戏索引时间最新的 `save:ea3save.dat`，北京时间 2026-10-18 16:49:49。读取 94 件仓库灵物、33 件已摆灵物和 34 座现有置物台。规划结果为 **569.3 → 977.6**，搬动 **5 座置物台、3 处林地、2 人**；10 个不同实体、10 次搬动，另有 11 个台的灵物绑定变化，共 28 个有序步骤。

该存档的灵气达到匹配上界，移动数达到可独立证明的下界：16 格中已有 11 台，至少迁入 5 台，另有 5 个占格实体必须让位。未声称步行距离或换装次数最少。对全部步骤另行模拟验证了当步占位、解锁边界、设施所属范围、物品唯一性、库存守恒与仓库中间容量。

对 `package.nw` 与两个存档目录内全部 8 个 `.dat` 文件读取前后计算 SHA-256，全部一致。只读验收数据、报告和导出图保存在忽略入库的 `.local/tower-inspection.json`、`.local/tower-analysis.json`、`.local/tower-verification.json` 和 `.local/tower-comparison.svg`，没有改写游戏或存档。

浏览器已验证正式入口的无宿主提示与禁用操作，以及真实 SVG 对比图的完整显示。另用 `.local/tower-ui-verification.html` 加载正式 Vue 组件，并明确标记只回放已验证的真实 JSON、无游戏或 worker 连接；点击生成后显示上述指标和 28 步，选择第 12 步可定位地图、联动迁移箭头。此隔离页面不进入生产构建，也不代表桌面 IPC 点击验收。

地图适配修正后，单幅箭头视图在 `1183×425` 面板中显示 `425×425` SVG，默认无滚动溢出；放大后才滚动。截图记录为 `.local/tower-ui-verification.png` 和 `.local/tower-ui-arrow-verification.png`。SVG 生成及文件渲染已验证；导出按钮的实际下载调用被中断，未确认浏览器或 WebView 的下载落盘流程。

原生 Windows 窗口截图在重新选择窗口后仍报 `window capture timed out: timed out waiting on channel`，因此不能把桌面启动及 worker 验证写成实际点击按钮的端到端验证。本轮未运行 NSIS 安装、完整 release 构建或安装器验收；未提交、推送或发布。

## 2026-10-15：初始化历史记录

日期：2026-10-15。此文件记录实际执行证据，不能由源码存在推断运行成功。

## 环境

Windows 11 x64；Node 24.14.1；Python 3.12.14；Rust 1.99.0；Visual Studio 2022 C++ 工具链；WebView2 Runtime 155.0.4283.45。

## 已完成

- TypeScript / Vue 类型检查通过。
- 静态架构边界检查通过：前端 import、模块依赖、宿主访问集中化、Python AST、命令命名与 capabilities。
- 前端 13 项行为测试通过。
- Python worker 9 项真实子进程及边界测试通过。
- 前端生产构建通过；即使显式设置开发示例开关，生产产物也不包含示例页面。
- 浏览器预览：空工作台、设置主题、运行诊断、开发示例懒加载验证通过；浏览器模式不伪造桌面能力。

## 正式工程集成结果

在 `E:\Workspace\Fun\NimdaDesk` 执行：

| 检查 | 实际结果 |
|---|---|
| `npm run check` | 通过：类型、静态边界、13 项前端测试、9 项 Python 测试 |
| `cargo clippy --locked --all-targets ... -- -D warnings` | 通过，无警告 |
| `cargo test --locked ...` | 2 项 Rust 测试通过：设置持久化/未来版本保留、有界协议读帧 |
| `npm run build` | 前端、Python onedir、Tauri release、NSIS 和便携目录全部生成成功 |
| `scripts/smoke.ps1` | 真实发布 EXE 启动、WebView 挂载和 IPC 成功，设置往返保存成功 |

发布目录：`dist/NimdaDesk`，包含 58 个文件。安装器：`apps/framework/desktop/src-tauri/target/release/bundle/nsis/NimdaDesk_0.1.0_x64-setup.exe`。安装器已生成，本轮未执行安装或发布。

桌面 smoke 的本机证据：

```text
.local/smoke/20261015-162935-155/smoke-result.json
.local/smoke/20261015-162935-155/logs/framework.jsonl
```

该次测试关闭了 1420 开发服务器，清除了源码 Python/worker 路径覆盖，从系统临时目录启动便携版；结果为：

- `frontendMounted=true`，`ipc=true`，`settingsRoundTrip=true`。
- 打包 worker 首次 PID 13988，停止后重新启动 PID 27476；两次均返回 protocol v1 和 Python 3.12.14。
- 一个参数校验失败后，原 worker 仍保持运行，普通业务错误不会被误当成通信故障。
- 最终 `workerStopped=stopped`，宿主退出码 0；按便携版 worker 的精确路径复核，无残留进程。

启动与归属：Windows worker 以暂停状态创建，先加入本应用的 Job Object，再恢复初始线程，以覆盖 Python 虚拟环境启动器及其后续子进程。此实现使用独立进程治理，不构成权限沙箱。

打包检查：便携目录只允许本次清单中的文件和目录；遇到未知旧文件会在复制前失败，不删除未知文件，也不将其混入新包。窗口布局记忆插件未纳入首版，避免绕过框架设置的数据根与损坏保留规则。

## 后续独立验收

- 干净机器上的安装、卸载和 WebView2 引导。
- 托盘点击、热键冲突、多显示器/DPI与长期常驻。
- 宿主异常终止、系统注销/休眠等生命周期故障注入。
- 后续业务模块及外部 Agent/游戏能力。

版本库操作：初始化验证阶段未提交、推送或发布；后续本地提交以 Git 历史为准。
