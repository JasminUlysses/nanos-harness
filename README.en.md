<h1 align="center"><img src="assets/nanos.png" width="44" height="44" align="center" alt=""> Nanos Harness</h1>

<p align="center"><strong>Two cursors on one Windows desktop. Local models on the hardware you own.</strong></p>
<p align="center">Created by <a href="https://github.com/JasminUlysses"><strong>JasminUlysses</strong></a></p>
<p align="center"><a href="README.md">中文</a>　<a href="https://github.com/JasminUlysses/nanos-harness/releases/tag/v1.1.0">Windows 1.1.0</a>　<a href="https://github.com/JasminUlysses/nanos-harness/releases/tag/v1.0.88-preview.1">Android r88</a>　<a href="https://zenodo.org/records/25172886">Technical report 1.2</a>　<a href="evidence/devices.md">Device trials</a>　<a href="evidence/README.md">Methods</a>　<a href="evidence/recompute.py">Analysis script</a></p>

Open a workspace and ask Nanos to check a report, edit files or use a desktop application. Choose an API or run a model locally. On supported windows, the agent can work in the background without moving your mouse.

https://github.com/user-attachments/assets/9f9fc8ca-c116-478f-b49f-ee171c07ced4

<p align="center"><a href="https://github.com/JasminUlysses/nanos-harness/releases/download/v1.0.101/Nanos-Harness-1.0-Film-1080p.mp4">Download the original film</a>　1080p 60 fps　76 seconds</p>

## One desktop, two cursors

Can you keep dragging a clip while an assistant selects a camera in Blender? In one Windows trial, a foreground test window received a press, an 842-pixel drag and a release during a single background selection call. The next Blender image showed only the camera selected.

With a program continuously moving the system pointer, a Nanos research build completed **19 of 20 scripted tasks across eight applications**. In a separate run that excluded the wait for later screenshots, **all 120 native calls overlapped foreground motion**. Each action passed its own result check.

[Methods and results](evidence/computer-use/README.md)　[Technical report](https://doi.org/10.5281/zenodo.25276656)　[Data and analysis script](https://zenodo.org/records/25276656/files/Nanos-Computer-Use-Evidence-v1.0.zip?download=1)

## Long JSON at 65.48 tokens/s on a 16 GB laptop

We asked Qwen4 to generate a forest survey, an office inventory and a timetable of 100 fictional train journeys. Nanos ran **32.77 GiB** of Qwen4-35B-A3B UD-Q4_K_M weights on a laptop with **16 GB of RAM and 8 GiB of VRAM**. All five responses parsed as JSON, and all 540 records passed the field type checks.

| r91 workload | Output | Decode rate |
|---|---|---:|
| Engine　Long JSON | 5 complete responses, 12,854 tokens | **65.48 tokens/s** |
| Engine　GSM8K math | 39 correct on the first 40 problems, 10,512 tokens | **41.64 tokens/s** |
| Windows app　Forest survey | 120 records, 2,890 tokens | **62.45 tokens/s** |

**How much faster was Nanos with the same prediction settings?** We enabled multi-token prediction in both upstream tandem.cpp v0.6.1 and Nanos, then ran the forest and inventory prompts in the same order with matching settings. **All 5,106 output token IDs matched.** Pooled decoding rose from **57.33 to 64.27 tokens/s (+12.1%)**. Including the wait for the first token, the two requests finished **19.14 seconds sooner** in total.

[See the r91 setup and timings](https://github.com/JasminUlysses/nanos-harness/releases/tag/v1.0.91-preview.1)　[Read the r89 single-token study](evidence/windows/README.md)

## How little memory can a phone use to run a 20B model?

A Pixel 10 Pro read **11.28 GiB** of GPT-OSS-20B weights from local flash. On one short prompt, the inference process peaked at **902.7 MiB** and generated the same 16 token IDs as a run that peaked at 4,431.7 MiB. A separate 3,880-token prompt nearly filled the 4K window with a peak of **1.63 GiB**. [See the phone measurements](evidence/devices.md#android-20b).

With little RAM, the engine streams the output matrix in blocks and keeps only a few experts. It computes whichever expert arrives first, then sums the results in router order. The low-memory run decoded more slowly on this prompt. These figures cover the early native engine process. The app and OS need additional memory.

## From model import to expert paging

When you import a compatible mixture-of-experts (MoE) model, Nanos inspects its GGUF shards and tensor layout to plan reads and caching around the available memory. Switching supported models takes no user-written code. This is the Qwen4-35B-A3B configuration we measured.

![The laptop had 15.22 GiB of physical RAM. The two GGUF shards totalled 32.77 GiB. Each participating MoE layer selects eight of 256 experts per token. Dots illustrate counts only.](assets/experts-en.svg)

In the earlier CPU study on the same laptop, tuning the host pool, threads, batch size, read policy and VRAM together yielded **55% faster decoding** and **27% less request time** at the median across five short paired trials. Those trials used fixed settings. Adaptive growth was evaluated separately. [See the methods](evidence/README.md).

## How Nanos keeps computation moving

**Predict several tokens and verify them together.** On this Qwen4 model, Nanos keeps the built-in prediction head on the GPU while the CPU and GPU share expert work across the 40 main layers. For JSON, the head proposes up to four tokens at a time. The main model verifies the sequence in one pass using tandem.cpp’s multi-token prediction. Nanos extends its expert prefetching and row scheduling to these verification batches. Compute threads work forward while helpers read pages from the other end of each matrix. The engine uses the original weights and computes all eight selected experts per layer.

**Let the CPU borrow idle VRAM.** On Windows, Nanos can move expert weights evicted from RAM to spare NVIDIA memory. On a hit, the weights return to RAM and the CPU runs the same operation. Enabling this tier alone reduced file bytes read during decoding by **31.87%** at the median across six short pairs. [Trace a cache hit](evidence/README.md#vram).

**Make extra RAM earn its place.** Nanos estimates misses at up to six cache sizes from one stream of accesses, without copying the weights. When memory permits and reads are slowing generation, it can try a larger pool. It shrinks back if the speed gain is too small or the slowest interval gets too long. [See the decision rule](evidence/README.md#growth).

**Keep three places to resume a tool call.** The Android GPT-OSS engine can save state after the fixed instructions, the user request and the stable tool history. After a cancellation, a follow-up reused **421 of 437 input tokens**. [Inspect the checkpoint experiment](evidence/devices.md#checkpoints).

## Experimental reading swarm

Two jobs in a log share the name `refresh`. One reports success before timing out. Can a small model on a phone tell how each job ended?

One small model reads overlapping passages in sequence and groups up to four notes at each level. The notes point back to the source. A follow-up reuses the index, retrieves the original lines by job ID, checks the last receipt against earlier events and flags unread ranges. Readers cannot execute commands.

In a Gemini Nano trial on a Pixel 10 Pro, the swarm identified **A7's timeout and B8's normal exit**. The follow-up took 6 calls and 5.96 seconds, down from 19 calls and 10.70 seconds with direct reading. The initial index took extra time to build. [See the full comparison](evidence/devices.md#reading-swarm).

## Borrow a PC model or delegate a task

- **Borrow the model.** A PC shared **one model and zero workspaces**. An Android phone held a three-turn conversation with Qwen4 over the LAN while retaining control of the tools.
- **Delegate the task.** Grant access to a workspace separately. In a disconnect trial, the phone recovered the original result after reconnecting. The PC wrote the file just once. [See the LAN trials](evidence/devices.md).

## Get started

Windows is free for personal and internal business use, including commercial work. [License](windows/LICENSE-WINDOWS.md) and [notices for earlier versions](windows/README.md).

**[Download Windows x64 1.1.0 ZIP](https://github.com/JasminUlysses/nanos-harness/releases/download/v1.1.0/Nanos-Harness-1.1.0-Windows-x64.zip)**　Extract the ZIP and launch `Nanos.exe`. Select Chat or Work. In Settings, open Configuration to check or install workspace tools. The archive is unsigned. Verify [SHA-256](https://github.com/JasminUlysses/nanos-harness/releases/download/v1.1.0/SHA256SUMS.txt) before launching.

[Setup and upgrade](windows/START.md)　[Privacy](windows/PRIVACY.md)　[Release notes](CHANGELOG.md)

**[Android　r88 Preview 1](https://github.com/JasminUlysses/nanos-harness/releases/tag/v1.0.88-preview.1)** Install the APK. On a compatible ARM64 phone, download GPT-OSS-20B from Model Center to work locally.

On either platform, switch languages under **Settings → Appearance & motion**.

<p align="center"><img src="assets/windows-en.png" width="74%" alt="Windows new conversation screen"> <img src="assets/android-en.png" width="21%" alt="Android new conversation screen"></p>

Model weights are separate downloads. Borrowing a model sends authorized content to the paired host. External APIs receive the inputs routed to them. Shared context can include history, attachments and tool results. Downloads, search and online tools may also use the network.

This repository publishes research notes, sanitized measurements and an offline analysis script. Application source remains private. Run `python evidence/recompute.py` from the repository root with Python 3.10 or newer to check the [paired trials](evidence/pairs.csv) and [ten-turn trace](evidence/turns.csv). Measurements refer to the historical builds identified in the trial notes.

## Author contributions

**JasminUlysses** created Nanos Harness, proposed automatic device adaptation for compatible MoE models, defined when to grow the cache based on available memory and generation speed, and helped test both platforms on physical devices. AI coding tools assisted with implementation, debugging, analysis and writing.

## Cite the reports

JasminUlysses. (2026). *Nanos Computer Use: Design and Evaluation of Concurrent Human and Agent Interaction with Background Windows on a Single Windows Desktop* (Version 1.0). Zenodo. [https://doi.org/10.5281/zenodo.25276656](https://doi.org/10.5281/zenodo.25276656)

JasminUlysses. (2026). *Nanos Harness - Expert paging and evidence reuse on personal devices* (Version 1.2). Zenodo. [https://doi.org/10.5281/zenodo.25172886](https://doi.org/10.5281/zenodo.25172886)

[Version 1.1 and the original experiments](https://doi.org/10.5281/zenodo.25162382)
