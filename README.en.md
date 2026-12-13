<h1 align="center"><img src="assets/nanos.png" width="44" height="44" align="center" alt=""> Nanos Harness</h1>

<p align="center"><strong>Run GPT-OSS-20B on a phone and Qwen4-35B-A3B on a 16 GB laptop.</strong></p>
<p align="center">Created by <a href="https://github.com/JasminUlysses"><strong>JasminUlysses</strong></a> · r88 Preview 1</p>
<p align="center"><a href="README.md">中文</a> · <a href="https://github.com/JasminUlysses/nanos-harness/releases">Releases</a> · <a href="evidence/devices.md">Device trials</a> · <a href="evidence/README.md">Methods</a> · <a href="evidence/recompute.py">Analysis script</a></p>

Nanos is a local AI assistant for Windows and Android. Give it a workspace to investigate logs, check source passages or draft edits for review. With local model weights and files, inference needs no third-party API.

<p align="center"><img src="assets/windows-en.png" width="74%" alt="Windows new conversation screen"> <img src="assets/android-en.png" width="21%" alt="Android new conversation screen"></p>

## Put GPT-OSS-20B to work on a phone

On a compatible ARM64 phone, download the 11.28 GiB MXFP4 weights from Model Center. The phone can then run GPT-OSS-20B on its own. A dedicated engine loads experts on demand, prefetches likely candidates for the next layer and reuses context across turns.

In one Pixel 10 Pro run, **the inference process peaked at 4.15 GiB of resident memory**. The app and operating system need additional memory. [See the phone measurements](evidence/devices.md#android-20b).

## Run a model larger than RAM

A 16 GB laptop ran Qwen4-35B-A3B with **32.77 GiB of weights**. When you import a compatible mixture-of-experts (MoE) model, Nanos inspects the GGUF shards and tensor layout to plan reads and caching. You can switch models without writing model-specific code.

![The laptop had 15.22 GiB of physical RAM. The two GGUF shards totalled 32.77 GiB. Each participating MoE layer selects eight of 256 experts per token. Dots illustrate counts only.](assets/experts-en.svg)

The model picks the experts. Nanos decides where to keep their weights. On Windows, it can estimate the benefit of up to six cache sizes at once. It can also park evicted experts in spare NVIDIA VRAM and return them to the CPU for computation on a hit.

Across five short paired trials on the same laptop, tuning the cache, threads and read policy together yielded **55% faster decoding and 27% less request time** at the median, using more memory than the standard configuration. [Inspect the settings and all 32 pairs](evidence/README.md).

## Experimental reading swarm

Two jobs in a log share the name `refresh`. One reports success before timing out. Can a small model on a phone tell how each job ended?

One model reads overlapping passages in sequence and groups up to four notes at each level. Follow-up questions reuse the index. Nanos retrieves the original lines by job ID and compares earlier events with the final receipt. The readers have no permission to run commands.

In a Gemini Nano trial on a Pixel 10 Pro, the swarm identified **A7's timeout and B8's normal exit**. The follow-up took 6 calls and 5.96 seconds, down from 19 calls and 10.70 seconds with direct reading. The initial index took extra time to build. [See the full comparison](evidence/devices.md#reading-swarm).

## Borrow a PC model or delegate a task

- **Borrow the model.** A PC shared **one model and zero workspaces**. An Android phone held a three-turn conversation with Qwen4 over the LAN while retaining control of the tools.
- **Delegate the task.** Grant access to a workspace separately. In a disconnect trial, the phone recovered the original result after reconnecting. The PC wrote the file just once. [See the LAN trials](evidence/devices.md).

## Get started

Choose the Windows x64 ZIP or Android APK under [GitHub Releases](https://github.com/JasminUlysses/nanos-harness/releases). On Windows, extract the folder and open `Nanos.exe`. On either platform, choose a model in Model Center and switch between English and Simplified Chinese under **Settings → Appearance & motion**.

Model weights are separate downloads. Borrowing a model sends authorized content to the paired host. External APIs receive the inputs routed to them. Shared context can include history, attachments and tool results. Downloads, search and online tools may also use the network.

This repository publishes research notes, sanitized measurements and an offline analysis script. Application source remains private. Run `python evidence/recompute.py` from the repository root with Python 3.10 or newer to check the [paired trials](evidence/pairs.csv) and [ten-turn trace](evidence/turns.csv). Measurements refer to the historical builds identified in the trial notes.

## Author contributions

**JasminUlysses** created Nanos Harness, proposed automatic device adaptation for compatible MoE models, defined when to grow the cache based on available memory and generation speed, and helped test both platforms on physical devices. AI coding tools assisted with implementation, debugging, analysis and writing.
