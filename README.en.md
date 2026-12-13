<h1 align="center"><img src="assets/nanos.png" width="44" height="44" align="center" alt=""> Nanos Harness</h1>

<p align="center"><strong>Run a 35B model on a 16 GB laptop. Use it from your phone.</strong></p>
<p align="center">Created by <a href="https://github.com/JasminUlysses"><strong>JasminUlysses</strong></a> · Research preview</p>
<p align="center"><a href="README.md">中文</a> · <a href="evidence/devices.md">Device trials</a> · <a href="evidence/README.md">Methods</a> · <a href="evidence/recompute.py">Analysis script</a></p>

Nanos is a local AI assistant for Windows and Android. Import a compatible mixture-of-experts (MoE) model and Nanos plans weight reads around its layout and the memory available on your computer. Switching to another supported layout requires no user-written code.

In a LAN trial, the laptop shared **one model and zero workspaces**. An Android phone used the laptop’s Qwen4-35B-A3B for three turns. The computer received the authorized input and ran inference without a third-party model API.

![The laptop had 15.22 GiB of physical RAM. The two GGUF shards totalled 32.77 GiB. Each participating MoE layer selects eight of 256 experts per token. Dots illustrate counts only.](assets/experts-en.svg)

## What happens when the weights exceed RAM?

Qwen4 selects eight experts in each participating layer. **Nanos decides when to read their weights, where to keep them and when to release them.**

- **Plan from the file.** Nanos validates GGUF shards and tensor layouts, then estimates demand per layer. Once the router selects the experts, the native engine can start reading the other weights those experts need in the same layer.
- **Measure before keeping more.** The Windows engine can simulate up to six cache sizes using access metadata alone. When predicted savings justify a trial and memory permits, it briefly grows the real cache. It rolls back if the timing gain is too small or the slowest interval regresses too far.
- **Store evicted CPU data in spare VRAM.** An optional NVIDIA cache can hold expert data that leaves RAM. A hit brings it back to the CPU for computation. That lets us measure the benefit of avoiding file reads while keeping the same compute path.

## Three ways to investigate a log

**Read on the phone.** The Android reading swarm uses one small model to read overlapping passages in sequence and pool notes in groups of four. Follow-up questions can reuse the index. Nanos retrieves the original lines and tracks unread ranges. In one trial, two jobs had the same name. Job A7 reported success partway through but eventually timed out. B8 exited normally. [See the cold and warm trials](evidence/devices.md).

**Borrow just the model.** The phone retains control of the conversation and tools. It can send just the new message or an authorized context that may include history, attachments and tool results. No PC workspace needs to be shared.

**Delegate the task.** File access on the computer requires separate authorization. In a controlled trial the host wrote a file, then the connection dropped before the phone received confirmation. After reconnecting, the phone looked up the original task. The file changed once and recovery made no additional model calls. [See the recovery record](evidence/devices.md).

<p align="center"><img src="assets/windows-en.png" width="74%" alt="Windows new conversation screen"> <img src="assets/android-en.png" width="21%" alt="Android new conversation screen"></p>

Windows and Android support English and Simplified Chinese. Pick a language during setup or under **Settings → Appearance & motion**. Each device remembers its own preference and keeps chats and file names in their original language.

**Where data goes depends on the route.** Borrowing a model sends authorized input to the host. If either device uses an external API, the corresponding input reaches that provider. Downloads, search and online tools can make separate network requests. The executing device may keep history and action records.

## Did reading a third fewer bytes make decoding faster?

| One laptop | Observations | Trade-off |
| --- | --- | --- |
| VRAM cache alone, six pairs | **−31.87%** file bytes during decode and **+3.77%** decode throughput | The 95th percentile of stream gaps rose 1.46% |
| Host pool, threads, batching, read policy and VRAM together, five pairs | **+55.00%** decode throughput and **−27.13%** request time | Peak working set rose by about 1,142 MiB |
| Eight single-call follow-ups in a separate ten-turn trace | **98.05%** aggregate input reuse | Median wait for the first visible fragment was still **7.70 s** |

The first two rows are medians of paired changes on an early r88 candidate. Each output had 32 tokens and adaptive growth was disabled. A separate comparison at similar settings showed a 3.85% rate difference. A longer run with enhanced settings hit the memory stop after about 156 seconds. Sustained gains remain unverified.

## Check the numbers

This repository contains research notes, sanitized measurements and an offline script. The full application source, installers and weights are outside this research snapshot. Download and extract the repository, then run the following command from its root with Python 3.10 or later.

```shell
python evidence/recompute.py
```

The script reads local records without loading a model. Inspect the [paired data](evidence/pairs.csv), [turn timings](evidence/turns.csv) and [calculation methods](evidence/README.md).

## Author contributions

**JasminUlysses** created Nanos Harness, proposed automatic hardware adaptation for compatible MoE models at import, and helped test the application on Windows and Android devices. JasminUlysses also defined the criteria for expanding the expert cache based on available system memory and measured gains in generation speed.

AI coding tools assisted with implementation, debugging, analysis of the experimental results and documentation.
