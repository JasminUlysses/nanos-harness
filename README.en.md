<h1 align="center"><img src="assets/nanos.png" width="44" height="44" align="center" alt=""> Nanos Harness</h1>

<p align="center"><strong>Run GPT-OSS-20B on a phone and Qwen4-35B-A3B on a 16 GB laptop.</strong></p>
<p align="center">Created by <a href="https://github.com/JasminUlysses"><strong>JasminUlysses</strong></a></p>
<p align="center"><a href="README.md">中文</a> · <a href="https://github.com/JasminUlysses/nanos-harness/releases/tag/v1.0.89-preview.1">Windows r89</a> · <a href="https://github.com/JasminUlysses/nanos-harness/releases/tag/v1.0.88-preview.1">Android r88</a> · <a href="https://zenodo.org/records/25172886">Technical report 1.2</a> · <a href="evidence/devices.md">Device trials</a> · <a href="evidence/README.md">Methods</a> · <a href="evidence/recompute.py">Analysis script</a></p>

Nanos is a local AI assistant for Windows and Android. Give it a workspace to investigate logs, check source passages or draft edits for review. With local model weights and files, inference needs no third-party API.

<p align="center"><img src="assets/windows-en.png" width="74%" alt="Windows new conversation screen"> <img src="assets/android-en.png" width="21%" alt="Android new conversation screen"></p>

## Same three answers, 45.67 seconds sooner

On a 16 GB laptop, Nanos ran **32.77 GiB** of Qwen4-35B-A3B weights locally. A Chinese article, a Python tutorial and a math derivation totaled **6,636 output tokens**. All three answers matched upstream tandem.cpp byte for byte. The new Windows read schedule raised pooled decode throughput from **19.82 to 21.88 tokens/s** and cut total request time from 362.29 to 316.62 seconds.

Across four separate launches with rotating task order, **all 16 validation answers averaged over 15 tokens/s**. Pooled decoding reached 19.81 tokens/s, with at least 2,510 MiB of RAM available in the samples. [Read the r89 study and check the numbers](evidence/windows/README.md).

## How little memory can a phone use to run a 20B model?

A Pixel 10 Pro read **11.28 GiB** of GPT-OSS-20B weights from local flash. On one short prompt, the inference process peaked at **902.7 MiB** and generated the same 16 token IDs as a run that peaked at 4,431.7 MiB. A separate 3,880-token prompt nearly filled the 4K window with a peak of **1.63 GiB**. [See the phone measurements](evidence/devices.md#android-20b).

With little RAM, the engine streams the output matrix in blocks and keeps only a few experts. It computes whichever expert arrives first, then sums the results in router order. More RAM raised decoding from 1.02 to 3.17 tokens/s on that prompt. These figures cover the early native engine process. The app and OS need additional memory.

## From model import to expert paging

When you import a compatible mixture-of-experts (MoE) model, Nanos inspects its GGUF shards and tensor layout to plan reads and caching around the available memory. Switching supported models takes no user-written code. This is the Qwen4-35B-A3B configuration we measured.

![The laptop had 15.22 GiB of physical RAM. The two GGUF shards totalled 32.77 GiB. Each participating MoE layer selects eight of 256 experts per token. Dots illustrate counts only.](assets/experts-en.svg)

In the earlier CPU study on the same laptop, tuning the host pool, threads, batch size, read policy and VRAM together yielded **55% faster decoding** and **27% less request time** at the median across five short paired trials. Those trials used fixed settings. Adaptive growth was evaluated separately. [See the methods](evidence/README.md).

## How Nanos keeps computation moving

**Read from the opposite end.** Building on tandem.cpp’s hybrid execution, Nanos interleaves row blocks across experts. Helpers touch pages from the far end while compute threads move forward. Prompt processing uses whole-matrix prefetch hints. All selected experts keep their original precision.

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

**[Windows x64 · r89 Preview 1](https://github.com/JasminUlysses/nanos-harness/releases/tag/v1.0.89-preview.1)** Extract the entire ZIP and open `Nanos.exe`. This preview includes the CUDA expert scheduling described above. Plug in the laptop and check **Settings → Inference & output → Advanced**. When acceleration is active, model details show `CUDA + CPU`. [Hardware and setup](https://github.com/JasminUlysses/nanos-harness/releases/tag/v1.0.89-preview.1)

**[Android · r88 Preview 1](https://github.com/JasminUlysses/nanos-harness/releases/tag/v1.0.88-preview.1)** Install the APK. On a compatible ARM64 phone, download GPT-OSS-20B from Model Center to work locally.

On either platform, switch languages under **Settings → Appearance & motion**.

Model weights are separate downloads. Borrowing a model sends authorized content to the paired host. External APIs receive the inputs routed to them. Shared context can include history, attachments and tool results. Downloads, search and online tools may also use the network.

This repository publishes research notes, sanitized measurements and an offline analysis script. Application source remains private. Run `python evidence/recompute.py` from the repository root with Python 3.10 or newer to check the [paired trials](evidence/pairs.csv) and [ten-turn trace](evidence/turns.csv). Measurements refer to the historical builds identified in the trial notes.

## Author contributions

**JasminUlysses** created Nanos Harness, proposed automatic device adaptation for compatible MoE models, defined when to grow the cache based on available memory and generation speed, and helped test both platforms on physical devices. AI coding tools assisted with implementation, debugging, analysis and writing.

## Cite the report

JasminUlysses. (2026). *Nanos Harness - Expert paging and evidence reuse on personal devices* (Version 1.2). Zenodo. [https://doi.org/10.5281/zenodo.25172886](https://doi.org/10.5281/zenodo.25172886)

[Version 1.1 and the original experiments](https://doi.org/10.5281/zenodo.25162382)
