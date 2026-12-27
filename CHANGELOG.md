# Nanos Harness 1.1.0 for Windows

[更新说明与下载 / Release notes and downloads](https://github.com/JasminUlysses/nanos-harness/releases/tag/v1.1.0)

# Nanos Harness 1.0.1 for Windows

[Windows x64](https://github.com/JasminUlysses/nanos-harness/releases/tag/v1.0.101)

- Nanos now keeps earlier tool results when you continue after attaching a file, provided the permissions and destination still match. The context breakdown reflects the reported input total.
- Malformed DeepSeek tool calls no longer appear as raw markup in replies. Nanos asks the model to correct the response.
- Fixed a false takeover alert when Nanos moved the pointer at the end of the mouse handoff countdown.
- Improved cursor motion on high refresh rate displays and made edge lighting more even. In supported fields, the cursor moves into place and follows the text as a caret. Reduce motion skips the animation.

- 修复了添加附件后继续对话时可能丢失先前工具结果的问题。历史结果仍按权限和发送目标隔离。上下文用量的分项估算已校正。
- 修复了 DeepSeek 偶尔把工具调用标记显示在回复里的问题。格式异常时，Nanos 会请模型重新给出有效回复。
- 修复了鼠标借用倒计时结束时，Nanos 把自己的移动误判为用户接管的问题。
- 改善高刷新率屏幕上的光标流畅度和边缘光效。在支持的输入框中，光标会先到达输入位置，再变成插入符并跟随文字。开启「减少动态效果」可跳过动画。

# Nanos Harness 1.0

Windows x64. Android remains on the r88 preview.

- Chat and Work keep their own tool scopes. Model-specific context budgets, reasoning controls, compression and recovery are integrated into conversations.
- Computer Use combines background input, grouped actions, visible feedback and explicit handover when a foreground mouse is needed.
- Compatible MoE models use automatic scheduling. CUDA and multi-token prediction depend on the processor, GPU, model and available resources.
- Install, diagnose or reinstall tools in Configuration. Request diagnostics omit conversation bodies and images.
- Check GitHub for Windows updates at startup or on request. Select previews, skip a release or download a ZIP with SHA-256 verification.
- View supported DeepSeek and OpenRouter balances in the model picker and account settings.
- Right-click a prompt or reply to restore chat history, verified local file edits or both. Undo a rollback before continuing.

Windows x64 首发。Android 继续使用 r88 预览版。

- 聊天和工作分别管理工具权限。按模型配置上下文、思考强度、压缩和续做。
- 电脑操作支持后台输入、批量行动和可视反馈，必要时提示借用鼠标。
- 兼容的 MoE 模型自动调度。CUDA 和多词元预测按硬件、模型与可用资源启用。
- 在配置页安装、检查或重新安装工具。请求诊断不记录对话正文和图片。
- 启动时自动检查 Windows 更新，也可以手动检查、跳过版本、选择预览版或下载并校验 ZIP。
- 在模型菜单和账户设置中查看受支持的 DeepSeek 和 OpenRouter 账户余额。
- 右键提问或回答可以回滚对话、已核实的本地文件改动，或同时回滚两者。继续发送前可以撤销回滚。

[Quick start](windows/START.md)　[Support](SECURITY.md)　[Research and citations](README.en.md)
