# 一个桌面，两个光标

[English](README.md)　[Zenodo 条目](https://zenodo.org/records/25276656)　[英文 PDF](https://zenodo.org/records/25276656/files/Nanos-Computer-Use-v1.0.pdf?download=1)　[配套 ZIP](https://zenodo.org/records/25276656/files/Nanos-Computer-Use-Evidence-v1.0.zip?download=1)

在前台窗口按住鼠标拖动时，能不能让助手在失焦窗口里完成另一次拖动？早期方案在静止指针下连续切换了 15 次 Blender 视角，但要求用户暂时别动鼠标。我们把后续实验的条件改成了前台指针持续运动。

[AgentMouse](https://github.com/Mint-hfut/AgentMouse) 已有独立指针，[DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/computer-use/cua-windows/README.md) 已支持窗口输入和拖动，[ZenCrop](https://github.com/melody0709/zencrop/blob/master/doc/thumbnail_scaling_hiding_technology_en.md) 也记录了用屏幕边缘一个像素维持窗口绘制的做法。报告第 2 页列出六类先例。这里重点验证 Nanos 如何让光标落点、目标窗口收到的输入和前台的实际操作相互印证。

## 两个窗口分别记录了什么

| 实验 | 结果 |
|---|---|
| AI 光标到位 | 24 个目标上，光标图层中心、按下和松开坐标全部与目标一致。另两次在移动中改变窗口位置或标题，均返回目标过期，窗口没有收到点击。 |
| 失焦窗口 | 两个 VS Code 窗口共用一条输入队列，文字只进入指定文档。另一个窗口的截图裁片和操作前一致，活动窗口与焦点恢复原状。 |
| 前台持续运动 | 120 次原生调用期间，前台共收到 1,815 条移动事件。每次调用覆盖 4 至 35 个不同位置，后续结果核对时间另计。 |
| 页面完全被遮住 | 三段连续试验中，Edge 本机页面收到 1,713 次输入。1,711 次取得完整验证，另外两次核对中断，网页各收到一次输入，未自动重发。 |

在 Windows 11 的最终一组执行实验中，测试程序驱动前台鼠标。Nanos 按预定步骤操作 Blender、画图、Edge、PowerPoint、Word、Excel、文件资源管理器和 VS Code，20 项任务通过 19 项。未通过的一项是画图画布落笔。去掉 Edge 本机测试页的 6 项后为 13/14。这组成绩衡量指定动作的执行能力。

## 模型自己决定操作时

在另一个实验里，DeepSeek Flash 在同一台电脑上分别使用 DSH 0.3.0-rc.2 和 Nanos。每题每侧一次，最多 8 次模型请求。这里的无干扰完成要求任务通过，且没有观察到测试窗口抢前台或原本静止的指针发生移动。

| 35 组配对任务 | DSH | Nanos |
|---|---:|---:|
| 完成任务 | 27 | 34 |
| 无干扰完成 | 8 | 32 |
| 双方都完成的 27 题中，无干扰完成 | 8 | 25 |
| 模型请求 | 169 | 131 |
| 扣除缓存命中后的输入 token | 57,324 | 34,021 |

这些数字来自不同阶段的 Windows 研究构建。报告分别说明了各组的任务、计时和评分方法。

## 复算与引用

解压[配套数据](https://zenodo.org/records/25276656/files/Nanos-Computer-Use-Evidence-v1.0.zip?download=1)，在解压目录用 Python 3.10 或更高版本运行 `python audit.py`。脚本离线读取已记录的数据。窗口截图裁片在 `desktop/views`，可与逐项判定表对照。

JasminUlysses. (2026). *Nanos Computer Use: Design and Evaluation of Concurrent Human and Agent Interaction with Background Windows on a Single Windows Desktop* (Version 1.0). Zenodo. [https://doi.org/10.5281/zenodo.25276656](https://doi.org/10.5281/zenodo.25276656)
