# Windows scheduling study | Nanos Harness 1.2

JasminUlysses, 14 December 2026. [Technical report 1.2](https://doi.org/10.5281/zenodo.25172886) · [中文](README.zh.md) · [Project](https://github.com/JasminUlysses/nanos-harness) · [Upstream at the tested revision](https://github.com/ewhacc/tandem.cpp/tree/6bf15136c20b06490b2b4073669fcb0521132b56).

**The same 6,636 output tokens took 45.67 seconds less.** On a 16 GB laptop, the Nanos desktop client ran Qwen4-35B-A3B with the same two GGUF files and the same compute settings. Each complete answer matched the [upstream version](https://github.com/ewhacc/tandem.cpp/tree/6bf15136c20b06490b2b4073669fcb0521132b56) byte for byte.

| Task | Tokens | Upstream tok/s | Nanos tok/s | Total time saved |
|---|---:|---:|---:|---:|
| Chinese article | 1,520 | 30.03 | **33.94** | 11.54 s |
| Python tutorial | 3,657 | 18.99 | **20.67** | 20.36 s |
| Math derivation | 1,459 | 15.92 | **17.89** | 13.76 s |
| **Pooled** | **6,636** | **19.82** | **21.88** | **45.67 s** |

Total request time fell from **362.29 to 316.62 seconds**. The modified Windows backend interleaves row blocks across experts, overlaps forward computation with reverse page touches, and issues prefetch hints for whole matrices during prompt processing. The model still selects eight of 256 experts per layer. The computation uses the original quantization.

In a second experiment, four process launches rotated the task order. **All 16 answers averaged above 15 tokens/s** and pooled decode reached **19.81 tokens/s**. Available RAM stayed at or above 2,510 MiB in the recorded samples. The first 64 tokens pooled at 14.92 tokens/s. [Windows r89 Preview 1](https://github.com/JasminUlysses/nanos-harness/releases/tag/v1.0.89-preview.1) now includes the scheduler evaluated here.

## Recompute the results

Run `python recompute.py` in this folder with Python 3.9 or later. The standard-library script reads only the files beside it. It recomputes statistics from recorded runs. A fresh benchmark would also require the host integration, experimental engine and checkpoint. The archive contains measurements and analysis code.

## Data dictionary

- `runs.csv` lists the content tasks in execution order. Each run starts a fresh process. The two channels use different timing events. All elapsed values in ms are relative to the start of a request. Minimum available physical RAM and free video memory include loading and warm-up when present. The working-set ceiling limits the engine process, not total system use.
- `arrivals.csv` holds relative arrival times of individual token IDs on the direct completion channel for paired controls, validation and the long probe. The last column is a space-separated list in ms. Content and actual output IDs are excluded.
- `settings.csv` identifies the original binary (tb) or incremental Windows experiments (wx1 to wx3). Upload target is the fraction of misses proposed for upload before frequency admission. Prefill CPU denotes the share of eligible prefill misses requested for CPU work. Both shares are targets. Actual allocation varies.
- `counters.csv` contains final periodic snapshots. Grouping 40 layer calls approximates a step. Counter windows include warm-up and can miss the final fraction of a second. CPU job time includes prefill. Flag wait, host work and synchronization overlap.
- `prompts.json` contains the synthetic user tasks. Direct completions share a system message of "Reasoning effort is set to off." and an empty thought block after the assistant marker. The desktop client sends a user message to its own local server with reasoning disabled. No private text is included.

## Timing and equality

For a direct completion, received counts streamed token IDs. Steps are received minus one. First and last are the arrival times of those IDs. End is the last measured arrival. The output digest is SHA-256 of the ordered returned IDs encoded as signed little-endian 32-bit integers. Runs 16 and 17 returned 255 IDs for the Chinese item despite 256 server tokens. Run 21 returned 1020 of 1024. Retokenizing each received text reproduced the server count. We kept only measured intervals. The three incomplete ID lists are outside both exact-output pairs.

For a natural desktop answer, received counts nonempty text callbacks. Usage comes from the server. Steps use usage minus the first and terminal tokens. End includes stream finalization. The digest is SHA-256 over UTF-8 bytes of the complete concatenated text, with no normalization. Compare hashes only within one channel. No raw IDs, full answers or application logs are required by the script. The digests support comparing recorded results, not independent regeneration of the withheld text.

Pooled decode speed equals the total steps divided by the sum of last minus first, in seconds. It excludes prompt processing. Full request times include prompt processing and exclude process launch. Every validation window contains 64 received IDs and 63 intervals. Adjacent windows overlap.

## Protocol

Ryzen 9 8940HX, 15.22 GiB usable physical memory, RTX 5070 Laptop GPU with 8 GiB nominal VRAM, local SSD, Windows x64. One sequence, 8192-token context, greedy sampling, seed 100, no tools, no speculation. The two original Qwen4-35B-A3B UD-Q4_K_M GGUF shards total 35,184,587,040 bytes. The tested CUDA build used native CPU instructions, MSVC 14.44 and CUDA 13.1.115, targeting 120a-real. The engine job ran below normal priority with a 54% processor-time limit. Available memory was sampled approximately every 35 ms with a 1536 MiB floor and an earlier abort margin. The file cache was not purged.

The main comparison uses 12 compute threads, prompt and microbatch sizes of 512, CPU MoE with 99 layers requested on the GPU, automatic expert cache sizing with 1050 MiB margin, no RAM prompt cache and no context checkpoints. Expert upload target was 0.25. Prefill CPU was 0.60. Both paths used decayed-frequency admission. Each direct run started with the same ten-token warm-up. The desktop comparison had no separate warm-up. We did not pool the two channels.

## Run map

- 01-03 identified an automatic policy probe around step 256. Run 02 also pinned seven threads. Run 03 fixed upload share.
- 04-10 screened synchronous Windows hints (mode 1), forward page touches (3), and interleaved computation with reverse touches (4). Both phases of row-block allocation interleave when interleave is 3. Down-first prioritizes the down projections. Run 08 also changed frequency decay and stride.
- 11-14 tested prompt touches (prefill mode 1), whole-span prefetch hints (2) and a prompt-sensitive admission variant (13). The 14/12 comparison uses the same parameter settings on original and modified engines. Run 12 supplied the selected candidate. Prompt-based changes were dropped.
- 15, 16 and 17 use three task rotations. The fourth rotation, 20, was added after a stream returned one fewer ID. All four are retained. Run 18 controls for run 15 with identical order and working-set cap. Run 19 measures short requests. Run 21 is a single long completion. Run 22 hit an output cap of 320. The client rejected that incomplete response, so it has no row.
- 23 and 24 compare an empty start with a preloaded list built from a prior task set. The latter slowed loading and changed two answer streams. It is disabled.
- 25 and 26 use the released Nanos desktop ProviderHub class with the modified and upstream engines, respectively. The independent harness measures the application callbacks, not screen paint. Each synthetic task has a 4096-token output allowance. All three stopped naturally. The final desktop integration check is a separate functional observation.

No crossed ordering of the engine pair, independent host replication, statistical significance test or answer-quality benchmark was performed. The results describe these runs, not a universal performance guarantee.


## Application integration

The isolated r89 Windows worker used its registered model workflow, shard verification, process guard and native request path. See integration.csv for reported decode rate and measured memory. The enabled and disabled runs used the same synthetic three-paragraph river question but generated different lengths. They verify route selection. The matched desktop comparison in runs.csv uses the released provider client and keeps the engine settings fixed.
