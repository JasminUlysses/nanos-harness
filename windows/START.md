# Nanos Harness 1.1.0 for Windows

## 快速开始

1. 从 [Windows 下载页](https://github.com/JasminUlysses/nanos-harness/releases/tag/v1.1.0) 下载 [x64 ZIP](https://github.com/JasminUlysses/nanos-harness/releases/download/v1.1.0/Nanos-Harness-1.1.0-Windows-x64.zip) 和 [SHA256SUMS.txt](https://github.com/JasminUlysses/nanos-harness/releases/download/v1.1.0/SHA256SUMS.txt)。此包未签名。核对后完整解压，打开 Nanos.exe。
2. 在模型中心添加服务商或导入 GGUF。分片模型请把所有分片放在一起，选择第一片。模型权重单独获取。
3. 新对话选择聊天或工作。发出首条消息后类型固定。访问项目文件、调用插件或操作桌面时选工作。
4. 在设置的配置页安装工作区工具，或首次使用时自动准备。展开安装选项可选目录、切换官方源与镜像、诊断或重装。离线安装可用同版本已安装机器工具目录中的 downloads 和 cache 两个文件夹。无需复制用户资料。
5. 开启电脑操作前选用能理解图像并调用工具的模型。部分窗口需要前台，必要时会提示借用鼠标。用户输入可以接管。操作未获确认时先观察结果。

[安装工具](../assets/tools-zh.png)　[重新安装工具](../assets/tools-ready.png)

## 更新、余额与回滚

- 在「设置 → 关于 Nanos」检查更新、选择预览版或关闭启动检查。默认最多每天查询一次。点击下载后自动核对 SHA-256，打开文件夹即可找到 ZIP。退出旧版，另解压到新目录。
- 使用官方 DeepSeek 或 OpenRouter 账户时，打开模型菜单可查看余额，在账户页可手动刷新。账户需允许余额查询。
- 右键提问回到发送前，右键回答保留这一轮。可选对话、文件或两者一起恢复。对话保留原分支，继续发送前可撤销回滚。文件恢复覆盖已核实的本地写入和编辑，遇到冲突会保护现有文件。命令、插件、远端及电脑操作的结果保留。

## 支持范围与已知限制

| 项目 | 范围 |
|---|---|
| 系统 | Windows 11 x64，WebView2，VC++ x64。本地可写盘优先。 |
| 推理 | API 与受支持的 GGUF。CPU 为基础路径，Vulkan 依赖驱动，增强版需要 AVX2。 |
| CUDA | 单张计算能力 12.0 的 NVIDIA 显卡，NVML，AVX-512，至少 16 个逻辑处理器。具体启用还取决于资源、供电和模型布局。 |
| 多词元预测 | 有兼容预测头的 MoE，自动优化和混合计算，自动硬件与层数。窗口 1024 至 8192。 |
| 扩展 | MCP、Cordis 的受支持子集。外部插件要求有效上下文至少 250,000。电脑操作另行按视觉和工具能力判断。 |
| 互联 | 默认仅局域网，按设备分别授权模型和任务。Android 仍为 r88 预览。公网中继不在首发支持范围。 |

云盘可作工作区。断网、磁盘不足或同一文件已被另一人修改时，先确认差异再写入。窗口最小化、停止更新或需要前台输入时，后台操作可能不可用。系统对话框遮住借用提示时不会发生鼠标操作。外部 MCP 服务需要网络可达。历史性能数字对应首页所列实验版本。

## 升级与回退

关闭原程序，保留原程序目录和完整资料备份。普通模式沿用 %USERPROFILE%\.nanos\desktop-r88。便携模式通过 Start-Portable.cmd 启动，使用本目录 Data。沿用便携资料时先退出，再复制原 Data 到新目录。请勿同时打开同一资料目录。

首次升级会在资料目录的 Backups 中保存 before-1.0.zip，包含主要会话、设置、模型引用和本机加密凭据。实际工作文件、模型和插件安装目录需另行备份。升级失败时先保留现状，退出 1.0，再用原版打开原资料备份。需从快照取回内容时，解压到单独目录，核对后恢复对应文件。请使用原 Windows 用户。

## English

Under Settings, About Nanos, check for updates, include preview releases or turn off the daily startup check. Downloaded ZIPs are checked against SHA-256. Quit the old version and extract the new one separately.

The model picker shows balances for supported official DeepSeek and OpenRouter accounts. Refresh from account settings if the account permits balance queries.

Right-click a prompt to return to its draft or a reply to keep that turn. Restore the chat, files or both. The original chat remains available. Undo before sending another message. File rollback covers verified local file edits and creations. Conflicting edits are protected. Commands, plugins, remote work and desktop actions stay in effect.

Download the [unsigned Windows x64 ZIP](https://github.com/JasminUlysses/nanos-harness/releases/download/v1.1.0/Nanos-Harness-1.1.0-Windows-x64.zip) and [SHA256SUMS.txt](https://github.com/JasminUlysses/nanos-harness/releases/download/v1.1.0/SHA256SUMS.txt). Compare the digest, extract the complete folder and run Nanos.exe. Pick an API provider or import the first GGUF shard with its siblings present. Choose Chat or Work before the first message. Work supports files, plugins and Computer Use.

[Configuration](../assets/tools-en.png)

Windows 11 x64, WebView2 and the VC++ x64 runtime are the target. CPU, Vulkan and AVX2 enhanced inference depend on hardware and driver support. The CUDA build targets a single NVIDIA compute capability 12.0 adapter, NVML, AVX-512 and at least 16 logical processors. Power and memory checks apply. Multi-token prediction needs a supported prediction head, automatic scheduling, hybrid inference and a 1,024 to 8,192 token window.

Use Settings, Configuration to install or repair tools. Setup can use the official registry, a mirror or a folder containing downloads and cache copied from a matching installation. External MCP and Cordis plugins require a supported host and a window of at least 250,000 tokens. Computer Use needs a compatible vision model. Some applications stop updating or require foreground input. Check uncertain results before repeating actions. A covered mouse notice prevents input. Device sharing defaults to LAN. Android is a preview. Public relay operation is outside the first release scope.

Quit the old app before upgrading. Back up the profile, workspace files and models. Normal mode uses %USERPROFILE%\.nanos\desktop-r88. Start-Portable.cmd uses Data beside the program. Copy Data while the app is closed to continue a portable profile. Keep a separate copy of the original installation. The upgrade snapshot in Backups/before-1.0.zip contains core state, model references and encrypted credentials, not the weights or workspace. For rollback, quit, save the current state separately and restore the old profile using the original Windows account. Never overwrite newer work without comparing it.

[License](LICENSE-WINDOWS.md)　[Privacy](PRIVACY.md)　[Third parties](THIRD_PARTY.md)　[Feedback](../SECURITY.md)
