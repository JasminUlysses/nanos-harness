# 双端实测 · Device trials

[中文首页](../README.md) · [English overview](../README.en.md) · [Windows measurements](README.md)

以下记录来自不同版本、不同任务。表格只保留测量值和结果，省略了原始消息、设备标识与任务编号。Windows 复算脚本只处理另附的两份 CSV。

These summaries come from separate builds and tasks. Raw messages, device identifiers and task IDs are omitted. The Windows analysis script operates on the two accompanying CSVs only.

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

## 阅读蜂群 · Reading on the phone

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
| r88 LAN trials | `ddb75b60bd822918f39d1148d2bad2c3eb1022b285fe5c375de0ed0628c9b08f` |
| Android reader, build 62 trial in the builds 62–63 report | `86a942ad63bd956dacd75156401840e6fa9d276a881b69b4200321f505da6563` |
