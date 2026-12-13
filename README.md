<h1 align="center"><img src="assets/nanos.png" width="44" height="44" align="center" alt=""> Nanos Harness</h1>

<p align="center"><strong>在手机上跑 GPT-OSS-20B，在 16 GB 笔记本上跑 Qwen4-35B-A3B。</strong></p>
<p align="center">项目作者 <a href="https://github.com/JasminUlysses"><strong>JasminUlysses</strong></a> · r88 Preview 1</p>
<p align="center"><a href="README.en.md">English</a> · <a href="https://github.com/JasminUlysses/nanos-harness/releases">版本发布</a> · <a href="evidence/devices.md">双端实测</a> · <a href="evidence/README.md">实验方法</a> · <a href="evidence/recompute.py">复算脚本</a></p>

Nanos 让你用自己的设备运行 AI 助手。把文件放进工作区，就能让它查日志、核对原文、提出修改建议。选用本地模型时，推理无需第三方 API。

<p align="center"><img src="assets/windows.png" width="74%" alt="Windows 新对话界面"> <img src="assets/android.png" width="21%" alt="Android 新对话界面"></p>

## 在手机上用 GPT-OSS-20B 工作

在兼容的 ARM64 手机上，从模型中心下载约 11.28 GiB 的 MXFP4 权重，就能独立运行 GPT-OSS-20B。专用引擎按需载入专家，提前读取下一层可能用到的权重，追问时复用已有上下文。

在 Pixel 10 Pro 的一次本地生成中，**推理进程的峰值内存约为 4.15 GiB**，另需为系统和应用留出内存。[查看手机实测](evidence/devices.md#android-20b)

## 让比内存大的模型跑起来

在一台 16 GB 笔记本上，Nanos 跑通了权重达 **32.77 GiB** 的 Qwen4-35B-A3B。导入兼容的 MoE 模型时，Nanos 会识别 GGUF 分片和张量布局，自动安排专家读取与缓存。换模型无需逐个改代码。

![实测笔记本有 15.22 GiB 物理内存，两个模型分片共 32.77 GiB。每个参与计算的 MoE 层每次选 256 个专家中的 8 个，亮点仅示意数量。](assets/experts-zh.svg)

模型决定用哪些专家，Nanos 决定把权重放在哪里。Windows 端能同时估算多达六种缓存容量的收益，也能让闲置的 NVIDIA 显存暂存被换出的专家，命中后交回 CPU 计算。

在同一台电脑的五组短测中，联合调整缓存、线程和读页策略后，相比标准配置，**生成速度提升中位数为 55%，请求耗时下降 27%**，代价是使用更多内存。[查看对照配置和 32 组配对数据](evidence/README.md)

## 阅读蜂群 · 实验性

两项任务都叫 `refresh`，其中一项先报告成功，后来却超时了。让手机读一份长日志，它能找出两项任务各自的结局吗？

Nanos 让同一个小模型轮流读相互重叠的片段，将每四份笔记合并一层。追问时复用索引，按任务编号取回原文，对照早期记录和最后一次回执。负责阅读的工人只能读，不能执行命令。

在 Pixel 10 Pro 的 Gemini Nano 实测中，蜂群找回了 **A7 超时、B8 正常退出**。这次追问从 19 次调用缩减到 6 次，耗时从 10.70 秒降至 5.96 秒。首次建索引需要额外时间。[查看完整过程](evidence/devices.md#reading-swarm)

## 手机借用电脑，权限分开给

- **只借模型。** 实测里，电脑分享了 **1 个模型、0 个工作区**。手机通过局域网用电脑上的 Qwen4 连续对话三轮，工具仍由手机控制。
- **交给电脑执行。** 单独授权工作区后，电脑可以处理文件。一次断线测试中，手机重连后取回了原任务结果，文件只写了一次。[查看互联实测](evidence/devices.md)

## 开始使用

Windows x64 ZIP 和 Android APK 在 [GitHub Releases](https://github.com/JasminUlysses/nanos-harness/releases) 分发。Windows 解压后打开 `Nanos.exe`。两端都可以在模型中心选择模型，在**设置 → 外观与动效**切换简体中文和英文。

模型权重另行获取。借用电脑时，获准内容会发给配对设备。使用外部 API 时，服务商会收到相应输入。发送上下文可能包含历史、附件和工具结果。下载、搜索和联网工具也会访问网络。

本仓库公开研究材料、脱敏数据和复算脚本，应用源码暂未公开。用 Python 3.10 或更高版本在仓库根目录运行 `python evidence/recompute.py`，即可离线复算[配对实验](evidence/pairs.csv)与[十轮对话](evidence/turns.csv)。以上数字来自各自注明的历史构建。

## 作者贡献

**JasminUlysses** 发起了 Nanos Harness，提出让兼容的 MoE 模型自动适配设备，制定了按生成速度和系统余量调整缓存的标准，并参与双端实机验收。AI 编程工具协助了实现、调试、实验分析和文档撰写。
