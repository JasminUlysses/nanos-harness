# Nanos Harness for Windows

## 隐私与权限

**本机与联网。** 本地推理在本机处理输入。下载模型、安装插件或运行时、使用联网工具和外部服务会产生网络请求。选择 API 时，服务商会收到构成该次请求的内容，可能包括消息、历史、项目规则、记忆、附件、工具结果和图片。更换模型或整理历史时，相关上下文可能发送给选定的服务商。使用前请核对服务商、工作区和授权范围。

**电脑操作。** 模型可能读取目标应用的界面文字、窗口信息和截图。在云端模型参与的任务中，获准的内容可能随请求发送给服务商。后台操作也可能改动真实数据。使用系统键鼠时可能占用前台。可停止任务，在设置中关闭电脑操作或撤销应用授权。停止后，已经执行的操作或已经发出的请求仍可能生效。

**工具和插件。** 审阅模式会对需要授权的动作提出请求。完全访问会减少或跳过审批。文件工具、命令、联网服务和第三方插件有各自的执行边界。命令沙箱不覆盖整个应用。请仅启用可信插件。第三方模型、插件及服务商按各自的条款处理数据。

**配对设备。** 设备按授权共享模型或工作区。接收方可保留任务和执行记录，使用外部模型时也可能转发相应输入。在一台设备删除记录不会删除其他副本。

**本机留存。** 本机可能保存配置、凭据、会话、附件、任务、变更记录及模型请求记录。普通模式默认使用 `%USERPROFILE%\.nanos\desktop-r88`，便携模式使用程序旁的 `Data`。浏览器组件、日志和部分电脑操作授权还可能位于 `%LOCALAPPDATA%\Nanos`。退出后再备份或移除资料。不要公开整个资料目录。原始诊断文件可能含对话正文、路径或其他敏感信息，分享前请逐项检查。

## Privacy and permissions

**Local and online processing.** Local inference processes inputs on your machine. Model downloads, plugin and runtime installation, online tools and external services can use the network. API providers receive the content of each request. This can include messages, history, project rules, memory, attachments, tool results and images. Switching models or summarizing history may send relevant context to the selected provider. Review the provider, workspace and access scope.

**Computer Use.** A model may receive window details, visible text and screenshots of the target app. With a cloud model, approved material may be sent to its provider. Background actions can change real data. System input can use the foreground. Stop a task, revoke app access or turn off Computer Use in settings. Actions already dispatched or requests already sent may still take effect.

**Tools and plugins.** Review mode prompts for actions requiring approval. Full access can bypass prompts. File tools, commands, network services and plugins have different boundaries. The command sandbox does not cover the entire app. Enable only trusted plugins. Third-party models, plugins and services have their own data practices.

**Paired devices.** Sharing a model or workspace requires permission. The other device may retain tasks and records or send authorized inputs to its own provider. Deletion on one device leaves other copies intact.

**Local records.** Settings, credentials, chats, attachments, tasks, changes and request records can persist on the machine. The normal profile defaults to `%USERPROFILE%\.nanos\desktop-r88`. Portable mode uses the adjacent `Data` folder. WebView data, logs and some desktop permissions may also reside in `%LOCALAPPDATA%\Nanos`. Exit before backing up or removing data. Keep profiles private. Review diagnostic files before sharing, particularly raw records containing prompts, paths and sensitive information.

## Windows 1.0

**更新和余额**　默认在启动后向 GitHub 查询公开的版本信息，自动查询间隔至少 24 小时。可在「关于 Nanos」关闭。检查不提交会话、工作区、凭据或设备标识。仅在你选择下载时获取 ZIP，保存到资料目录的 Updates 文件夹。查看模型列表或账户时，已启用且使用受支持官方地址的账户会向对应服务商查询余额。余额只在本次运行中缓存。回滚使用本地对话记录和文件快照，保留原对话，不重放外部操作。

**配置与请求记录**　启用自动安装时，首次调用依赖工具可下载固定版本的 Node.js、npm 及 DeepSeek 组件。自动源失败时可转至 npmmirror。可在设置的配置页关闭自动安装或指定来源。命令沙箱默认断网，单次互联网访问需要单独批准。插件和电脑操作另行管理。电脑操作的临时工作区使用本机用户目录，连接关闭时清理。便携版的授权记录仍保存在 Data。

新模型请求诊断只保留角色、计量、类别、标识与摘要指纹，不保存提示正文、工具参数或截图。使用中每小时检查，清理超过 14 天、5000 条或 256 MiB 预算的新记录。在设置的配置页清理请求记录也会移除旧版的请求诊断。对话历史、变更、插件和任务记录独立管理。

**Updates and balances**　By default, Nanos checks public release information on GitHub after launch at most once every 24 hours. Turn it off in About Nanos. Checks omit chats, workspace data, credentials and device IDs. Requested ZIPs go to Updates under the profile. Viewing the model picker or accounts can query balances on enabled, supported official endpoints. Balances are cached in memory only. Rollback uses local chat records and file snapshots, retains the original chat and never replays external actions.

**Configuration and request records**　Automatic setup may download pinned Node.js, npm and DeepSeek components on first use. Automatic selection can fall back to npmmirror. Disable automatic setup or select the source under Settings, Configuration. Sandboxed commands are offline by default. Internet access requires separate approval for each command. Plugins and Computer Use have separate controls. Computer Use uses disposable local scratch space, cleaned up on disconnection. Portable consent records stay in Data.

New request diagnostics contain roles, counts, categories, identifiers and fingerprints. They omit prompt bodies, tool arguments and screenshots. Hourly checks during use trim new records over 14 days, 5,000 entries or 256 MiB. Clearing request records in Configuration also removes earlier request diagnostics. Chats, changes, plugin and task records have separate lifecycles.
