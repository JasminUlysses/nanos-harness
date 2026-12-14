<h1 align="center"><img src="assets/nanos.png" width="44" height="44" align="center" alt=""> Nanos Harness</h1>

<p align="center"><strong>在手机上跑 GPT-OSS-20B，在 16 GB 笔记本上跑 Qwen4-35B-A3B。</strong></p>
<p align="center">项目作者 <a href="https://github.com/JasminUlysses"><strong>JasminUlysses</strong></a></p>
<p align="center"><a href="README.en.md">English</a> · <a href="https://github.com/JasminUlysses/nanos-harness/releases/tag/v1.0.89-preview.1">Windows r89</a> · <a href="https://github.com/JasminUlysses/nanos-harness/releases/tag/v1.0.88-preview.1">Android r88</a> · <a href="https://zenodo.org/records/25172886">英文技术报告 1.2</a> · <a href="evidence/devices.md">双端实测</a> · <a href="evidence/README.md">实验方法</a> · <a href="evidence/recompute.py">复算脚本</a></p>

Nanos 让你用自己的设备运行 AI 助手。把文件放进工作区，就能让它查日志、核对原文、提出修改建议。选用本地模型时，推理无需第三方 API。

<p align="center"><img src="assets/windows.png" width="74%" alt="Windows 新对话界面"> <img src="assets/android.png" width="21%" alt="Android 新对话界面"></p>

## 在 16 GB 笔记本上，三篇回答逐字相同，少等 45.67 秒

Nanos 在本地运行 **32.77 GiB** 的 Qwen4-35B-A3B 权重。中文科普、Python 教程和数学推导共生成 **6,636 个词元**，三篇正文与原版 tandem.cpp 逐字相同。新的 Windows 专家读取调度把合并解码速度从 **19.82 提到 21.88 token/s**，总耗时从 362.29 秒降到 316.62 秒。

另一次实测轮换四道题的顺序，四次启动的 **16 条回答均超过 15 token/s**，合并 19.81，最低可用内存 2,510 MiB。[查看 r89 研究记录和复算方法](evidence/windows/README.zh.md)

## 在手机上跑 20B，内存能省到哪一步？

Pixel 10 Pro 从本机闪存读取 **11.28 GiB** 的 GPT-OSS-20B 权重。同一道短题，推理进程峰值只有 **902.7 MiB** 时，生成的 16 个词元与峰值 4,431.7 MiB 的那次逐个相同。另一次输入 3,880 个词元，接近 4K 上下文上限，峰值约 **1.63 GiB**。[查看手机实测](evidence/devices.md#android-20b)

内存紧时，引擎把输出矩阵分块读取，只缓存少量专家。哪个专家先读完就先算，最后仍按模型指定的顺序求和。两档的解码速度分别为 1.02 和 3.17 词元/秒。以上是早期原生引擎的进程数据，系统和应用另占内存。

## 导入模型，自动安排专家读取

导入兼容的混合专家模型（MoE）时，Nanos 识别 GGUF 分片和张量布局，按设备余量安排读取和缓存。用户换模型无需逐个改代码。下图是 Qwen4-35B-A3B 的实测配置。

![实测笔记本有 15.22 GiB 物理内存，两个模型分片共 32.77 GiB。每个参与计算的 MoE 层每次选 256 个专家中的 8 个，亮点仅示意数量。](assets/experts-zh.svg)

**早期 CPU 对照。** 在同一台笔记本上，联合调整内存池、线程、批量、读页和显存缓存后，五组短测的解码速度提升中位数为 **55%**，请求耗时下降 **27%**。这组对照使用固定配置，动态扩容另行验证。[查看实验方法](evidence/README.md)

## Nanos 怎样让模型少等数据？

**从矩阵两端同时推进。** r89 在 tandem.cpp 混合执行的基础上，让计算线程从头处理，辅助线程从尾部提前触页。读题时再按整块矩阵预读。模型仍然使用原来的精度和全部选中专家。

**用显存缓存 CPU 刚换出的专家。** Windows 将内存里刚换出的专家权重暂存到 NVIDIA 显存。下一次命中，权重回到内存，仍由 CPU 计算。只切换这一层缓存，六组短测中解码阶段的文件读取量下降了 **31.87%**（配对中位数）。[看数据怎样流动](evidence/README.md#vram)

**实测提速，再决定是否保留额外内存。** Nanos 用同一串访问记录估算最多六种缓存容量的收益，无需复制六份权重。有可用内存、生成又确实被读取拖慢时，才试着扩容。实测提速不够或最慢一段拖得太久，就退回原档。[看扩容与回退规则](evidence/README.md#growth)

**给工具调用留下三个恢复点。** 手机上的 GPT-OSS 引擎可在固定指令、用户问题和稳定的工具历史之后分别保存状态。中途取消后，即使最后一段作废，早先的计算仍能用。一次实测中，下一轮 **437 个输入词元中复用了 421 个**。[看恢复记录](evidence/devices.md#checkpoints)

## 阅读蜂群 · 实验性

两项任务都叫 `refresh`，其中一项先报告成功，后来却超时了。让手机读一份长日志，它能找出两项任务各自的结局吗？

同一个小模型轮流读相互重叠的片段，每四份笔记合并一层。笔记只用来找位置。追问时，Nanos 复用索引，按编号取回原句，对照早期记录和最后一次回执，并标出还没读到的部分。阅读工人没有执行命令的权限。

在 Pixel 10 Pro 的 Gemini Nano 实测中，蜂群找回了 **A7 超时、B8 正常退出**。这次追问从 19 次调用缩减到 6 次，耗时从 10.70 秒降至 5.96 秒。首次建索引需要额外时间。[查看完整过程](evidence/devices.md#reading-swarm)

## 手机借用电脑，权限分开给

- **只借模型。** 实测里，电脑分享了 **1 个模型、0 个工作区**。手机通过局域网用电脑上的 Qwen4 连续对话三轮，工具仍由手机控制。
- **交给电脑执行。** 单独授权工作区后，电脑可以处理文件。一次断线测试中，手机重连后取回了原任务结果，文件只写了一次。[查看互联实测](evidence/devices.md)

## 开始使用

**[Windows x64 · r89 Preview 1](https://github.com/JasminUlysses/nanos-harness/releases/tag/v1.0.89-preview.1)**　完整解压 ZIP，打开 `Nanos.exe`。这版已集成上文的 CUDA 专家加速。接通电源，在「设置 → 推理与输出 → 高级设置」中查看加速选项。兼容的模型和设备启用后，模型详情会显示 `CUDA + CPU`。[硬件条件与配置](https://github.com/JasminUlysses/nanos-harness/releases/tag/v1.0.89-preview.1)

**[Android · r88 Preview 1](https://github.com/JasminUlysses/nanos-harness/releases/tag/v1.0.88-preview.1)**　安装 APK。在兼容的 ARM64 手机上，可以从模型中心下载 GPT-OSS-20B，直接在手机上使用。

两端均可在**设置 → 外观与动效**切换语言。

模型权重另行获取。借用电脑时，获准内容会发给配对设备。使用外部 API 时，服务商会收到相应输入。发送上下文可能包含历史、附件和工具结果。下载、搜索和联网工具也会访问网络。

本仓库公开研究材料、脱敏数据和复算脚本，应用源码暂未公开。用 Python 3.10 或更高版本在仓库根目录运行 `python evidence/recompute.py`，即可离线复算[配对实验](evidence/pairs.csv)与[十轮对话](evidence/turns.csv)。以上数字来自各自注明的历史构建。

## 作者贡献

**JasminUlysses** 发起了 Nanos Harness，提出让兼容的 MoE 模型自动适配设备，制定了按生成速度和系统余量调整缓存的标准，并参与双端实机验收。AI 编程工具协助了实现、调试、实验分析和文档撰写。

## 引用技术报告

JasminUlysses. (2026). *Nanos Harness - Expert paging and evidence reuse on personal devices* (Version 1.2). Zenodo. [https://doi.org/10.5281/zenodo.25172886](https://doi.org/10.5281/zenodo.25172886)

[查看 1.1 版及早期实验](https://doi.org/10.5281/zenodo.25162382)
