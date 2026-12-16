# One Desktop, Two Cursors

[中文](README.zh.md)　[Zenodo record](https://zenodo.org/records/25276656)　[Report PDF](https://zenodo.org/records/25276656/files/Nanos-Computer-Use-v1.0.pdf?download=1)　[Evidence ZIP](https://zenodo.org/records/25276656/files/Nanos-Computer-Use-Evidence-v1.0.zip?download=1)

Can an assistant finish a drag in an unfocused window while another drag is in progress? An early approach switched Blender views 15 times in 15 attempts by aligning the target under a stationary pointer. It depended on the user leaving the mouse alone. For the next experiment, we kept the foreground pointer in motion.

[AgentMouse](https://github.com/Mint-hfut/AgentMouse) already provides an independent pointer. [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/computer-use/cua-windows/README.md) supports window input and dragging. [ZenCrop](https://github.com/melody0709/zencrop/blob/master/doc/thumbnail_scaling_hiding_technology_en.md) documents a one-pixel overlap to keep a displaced window drawing. Page 2 covers six areas of prior work. Our experiments link the Nanos cursor's destination to the input received by the target and the activity recorded in the foreground.

## What the two windows recorded

| Experiment | Result |
|---|---|
| Cursor arrival | The cursor anchor, button down and button up matched all 24 targets exactly. Two more trials changed the window position or title during travel. Both returned a stale-target signal and the client received no click. |
| Unfocused editors | Two VS Code windows shared an input queue. Only the selected document received the text. The other editor's image crop matched byte for byte and its active and focused window identities were restored. |
| Foreground motion | The foreground client recorded 1,815 motion events inside 120 native calls. Each call spanned 4 to 35 distinct positions, excluding the later independent checks. |
| Covered browser | Across three runs, a local page in Edge received 1,713 inputs. Verification completed for 1,711. Two checks ended early, but the page received each input once and neither was automatically repeated. |

In the final Windows 11 execution study, a test client moved the foreground pointer. Nanos followed predefined steps in Blender, Paint, Edge, PowerPoint, Word, Excel, File Explorer and VS Code. It passed 19 of 20 tasks. The missing result was a stroke on the Paint canvas. Excluding six local Edge tasks leaves 13 of 14. This study measured execution of prescribed actions.

## When the model chose the actions

A separate experiment gave DeepSeek Flash the same 35 tasks on the same computer with DSH 0.3.0-rc.2 and Nanos. Each side had one attempt and up to eight model requests per task. An undisturbed completion required a passing result with no observed activation of the test window or movement of the initially stationary pointer.

| Paired tasks | DSH | Nanos |
|---|---:|---:|
| Completed | 27 | 34 |
| Undisturbed completions | 8 | 32 |
| Undisturbed among the 27 shared successes | 8 | 25 |
| Model requests | 169 | 131 |
| Uncached input tokens | 57,324 | 34,021 |

These measurements come from successive Windows research builds. The report documents the timing and scoring rules for each experiment.

## Recompute and cite

Extract the [evidence archive](https://zenodo.org/records/25276656/files/Nanos-Computer-Use-Evidence-v1.0.zip?download=1) and run `python audit.py` in that directory with Python 3.10 or newer. The script analyzes the recorded data offline. The crops in `desktop/views` support a separate visual review of the per-task judgments.

JasminUlysses. (2026). *Nanos Computer Use: Design and Evaluation of Concurrent Human and Agent Interaction with Background Windows on a Single Windows Desktop* (Version 1.0). Zenodo. [https://doi.org/10.5281/zenodo.25276656](https://doi.org/10.5281/zenodo.25276656)
