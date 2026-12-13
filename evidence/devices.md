# 双端实测 · Device trials

[中文首页](../README.md) · [English overview](../README.en.md) · [Windows measurements](README.md)

以下记录来自不同版本、不同任务。表格只保留测量值和结果，省略了原始消息、设备标识与任务编号。Windows 复算脚本只处理另附的两份 CSV。

These summaries come from separate builds and tasks. Raw messages, device identifiers and task IDs are omitted. The Windows analysis script operates on the two accompanying CSVs only.

<a id="android-20b"></a>

## 手机独立推理 · GPT-OSS-20B on Android

### 从 16 个词元到接近 4K · Native engine measurements

Pixel 10 Pro 使用同一份 11.28 GiB 的 GPT-OSS-20B MXFP4 权重。每个档位使用同一个 5 词元输入。五个档位生成的 16 个词元编号完全一致，也与同题 FP32 对照一致。首个输出来自提示处理，解码速度只统计其余 15 步。

On a Pixel 10 Pro, five cache budgets used the same 11.28 GiB GPT-OSS-20B MXFP4 file and five-token input. All five returned the same 16 token IDs as the FP32 control on this example. The first output comes from prompt processing. Rates cover the next 15 steps.

| 预算 / Budget (MiB) | 专家槽 / Slots | 进程峰值 / Peak RSS (MiB) | 解码 / Tokens per second |
| ---: | ---: | ---: | ---: |
| 950 | 16 | 902.7 | 1.02 |
| 1,200 | 36 | 1,155.3 | 1.05 |
| 1,700 | 75 | 1,647.7 | 1.38 |
| 3,500 | 171 | 3,434.5 | 2.20 |
| 4,500 | 250 | 4,431.7 | 3.17 |

另一次接近 4K 上限的测试输入了 3,880 个词元，运行 362.6 秒，达到生成长度上限。推理进程的系统峰值和引擎记录均为 1,668.4 MiB（1.63 GiB）。以上是早期命令行引擎记录，手机系统和应用界面另占内存。

A separate near-4K run processed 3,880 input tokens and reached its generation limit in 362.6 s. Both the engine and OS reported a high-water mark of 1,668.4 MiB (1.63 GiB) for the inference process. These are historical native runs. The UI and OS use additional memory.

### 另一组负载 · Separate r85 requests

Pixel 10 Pro 在 Android 17 上直接运行 GPT-OSS-20B MXFP4。模型文件为 12,109,566,624 字节，采用 4,096 词元窗口，专用引擎预算为 4,500 MiB。下表记录 r85 基线引擎的三次请求。前两次与 USB 传输重叠，第三次单独复测。三次输入均为 49 个词元。

A Pixel 10 Pro running Android 17 used the 12,109,566,624-byte GPT-OSS-20B MXFP4 file locally. The r85 baseline engine used a 4,096-token window and a 4,500 MiB budget. Each prompt had 49 tokens. USB transfers overlapped the first two requests. The last request ran separately.

| 记录 / Run | 生成词元 / Output tokens | 请求时间 / Request time | 进程峰值 / Peak RSS |
| --- | ---: | ---: | ---: |
| 1 | 64 | 40.797 s | 4,251.6 MiB |
| 2 | 64 | 36.390 s | 4,251.5 MiB |
| 3 | 80 | 46.299 s | 4,252.8 MiB |

峰值来自推理进程自身的 `VmHWM`，不含界面进程和系统。表中时间包含提示词处理。这组数据记录的是历史原生推理，工具执行、完整对话和 r88 预览包的速度均未在这里计时。

Peak RSS comes from the inference process's `VmHWM` and excludes the UI process and OS. Elapsed time includes prompt processing. These historical native runs do not time tool execution, full chats or the r88 preview APK.

<a id="checkpoints"></a>

## 取消之后接着算 · Reusing a prefix after cancellation

在 Android r79 的 GPT-OSS 测试中，模型正处理一段 1,202 词元的输入时收到取消请求。下一轮输入 437 个词元，沿用上一个有效的工具历史快照，复用 421 个。另一次 FP32 检查对比三种位置恢复后的输出向量与从头计算的结果，记录的差异位数为零。

An Android r79 run cancelled prefill on a 1,202-token input. The next request reused 421 of 437 input tokens from a valid turn checkpoint. A separate FP32 fixture compared restored output vectors against cold evaluation at each of the three boundaries and logged zero differing bits.

[FreeToken](https://arxiv.org/html/2608.16157v1) describes semantic checkpoints. [SGLang](https://github.com/sgl-project/sglang/blob/main/docs/docs/advanced_features/hybrid_cache_checkpoints.mdx) documents checkpoints at request ends and forks. Nanos maps three Harmony message boundaries into one prefill pass and copies only the sliding-window state, leaving the valid full-attention prefix in place.

## 只借模型 · Borrowing a model

Android 和 Windows 位于同一局域网。电脑提供一个 Qwen4-35B-A3B 模型，共享的工作区数量为零。第三轮回答找回了第一轮的四位测试值。表中最后一列是手机端记录的整轮耗时。

The PC shared one local model and no workspaces. The phone recovered a four-digit test value in the third turn. The model load timer on the host covers only one portion of the total elapsed time.

| 轮次 / Turn | 电脑加载 / Host load | 输入 / Input tokens | 复用 / Cached | 手机耗时 / Phone elapsed |
| --- | ---: | ---: | ---: | ---: |
| 1 | 2,048 ms | 54 | 0 | 16,561 ms |
| 2 | 1 ms | 77 | 56 | 7,802 ms |
| 3 | 1 ms | 102 | 79 | 9,803 ms |

## 写完后断线 · Losing confirmation after a write

另一次 r88 局域网试验使用受控模型服务和一个隔离工作区。电脑完成写入后，手机在收到最终回执前断线。重连查询匹配原任务，文件变更共一次，恢复过程新增模型调用零次。撤权后原入口拒绝新请求。

A separate LAN trial used a controlled model endpoint and one isolated workspace. The phone missed the final acknowledgement. Looking up the original task after reconnecting recovered the result with one recorded change and zero extra model calls. Revocation blocked further use of that route. These observations cover one failure sequence.

<a id="reading-swarm"></a>

## 实验性阅读蜂群 · Experimental reading swarm

早期 Pixel 10 Pro 试验使用系统 Gemini Nano 和同一份合成长日志。分层阅读首次生成 15 份局部笔记，调用 5 次合并笔记。后两次追问复用了这些结果。下表统计全部调用和耗时，每种情况各观察一次。

An earlier Pixel 10 Pro trial used the system Gemini Nano model and a synthetic log. The first question required 15 local reads and five pooling calls. The next two questions reused those notes. Cells show all calls and elapsed time for single observations.

| 问题 / Question | 直接翻阅 / Direct | 分层回读 / Indexed |
| --- | ---: | ---: |
| 首次定位 A7 超时 / Locate A7 timeout, cold | 19 · 12.56 s | 25 · 38.21 s |
| 追问跨段关系 / Link two passages, warm | 19 · 11.83 s | 8 · 6.51 s |
| 区分两项同名任务 / Separate A7 and B8, warm | 19 · 10.70 s | 6 · 5.96 s |
| 修改材料并反转结果 / Edit and reverse outcomes | 19 · 14.88 s | 14 · 24.15 s |

同名任务一题中，直接翻阅误把中途的成功当成最终结果，还漏掉了 B8。分层回读找出了两个结果。另做的四次完整聊天中有一次仍漏掉 B8。首次建索引和内容改变后的耗时也可能高于直接翻阅。

On the two-job question, direct reading mistook an intermediate success for the final outcome and missed B8. Indexed reading recovered both outcomes. In four separate end-to-end chats, one still missed B8. Cold indexing and edits also took longer than direct reading here.

## 记录来源 · Record identifiers

下列 SHA-256 对应内部原始记录。它们用于识别版本。原始记录不随此仓库分发。

These SHA-256 digests identify the underlying internal records. The original records are outside this repository.

| Record | SHA-256 |
| --- | --- |
| P3 Android memory budgets | `d651456fafecc9929a666d21dd65611d4cb80fee9b904d8ea94d402e36c58c93` |
| Near-4K Android run | `a856e5a701198e335c732c19b8637342a90ed8df81e2b2ec121a35d2d1c0e972` |
| Android r79 checkpoints | `99ddf5392f1548c0c2ca5ea01306241eba5f422cf7048d628d72b21b006ff4e8` |
| r85 Android native inference | `3bff9974ee4ee42c06cd903922d2f2a7ab3c3651fc030a9bfe612bd79e913dbc` |
| r88 LAN trials | `ddb75b60bd822918f39d1148d2bad2c3eb1022b285fe5c375de0ed0628c9b08f` |
| Android reader, build 62 trial in the builds 62–63 report | `86a942ad63bd956dacd75156401840e6fa9d276a881b69b4200321f505da6563` |
