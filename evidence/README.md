# Measurement notes

[Project overview](../README.en.md) · [中文首页](../README.md) · [Python analysis](recompute.py)

## What the files represent

[Pairs](pairs.csv) contains 64 rows from 32 historical comparisons. Group by `study`, `pair` and `prompt`, then compare `side` B against A. [Turns](turns.csv) contains a separate ten-turn conversation measured through the Windows worker. Both extracts omit input text, answer text, device identities and local paths.

The Windows machine used a Ryzen 9 8940HX, 15.22 GiB of RAM and an RTX 5070 Laptop GPU with 8 GB of VRAM. The two Qwen4-35B-A3B UD-Q4_K_M GGUF shards totalled 35,184,587,040 bytes. Nanos added a native pager to the [llama.cpp codebase](https://github.com/ggml-org/llama.cpp/tree/88405c1afe4557e6e90e078650d94d61a3a568aa). The paired results compare Nanos configurations on this machine.

<a id="vram"></a>

## Which processor handles a cache hit?

Windows keeps the CPU operator fixed. On eviction from the host pool, eligible weight slices can enter a bounded upload queue. A later request consumes the VRAM entry, copies the bytes back to RAM and runs the CPU operator. A miss goes to the GGUF file. This direction differs from [Tideway](https://arxiv.org/html/2611.14848v1), which preserves selected GPU evictions in RAM, and the [llama.cpp GPU cache](https://github.com/ggml-org/llama.cpp/blob/88405c1afe4557e6e90e078650d94d61a3a568aa/docs/moe-cache.md), which can execute hits on the device.

The six `88-vram` pairs isolate the transfer path. The paired median fell 31.87% for file bytes read during decode and rose 3.77% for decode throughput. These counters measure requested file reads. They do not measure physical SSD traffic.

<a id="growth"></a>

## When does a larger cache get to stay?

[Cache simulation](https://www.usenix.org/conference/atc17/technical-sessions/presentation/waldspurger), [expert trace replay](https://github.com/Helldez/BigMoeOnEdge/blob/main/docs/cache-sizing.md) and [elastic expert memory](https://arxiv.org/abs/2608.16157) have precedents. Nanos connects a byte estimate to an admission decision and then times the result.

1. Track keys, sizes and recency for up to six capacities, without duplicating weights. Compare predicted file bytes missed every four decode steps.
2. A growth trial needs a stable choice, at least 10% estimated savings, exposed waits above 10% of the window and enough work and memory to cover the cost. The start must be below the ceiling.
3. After four qualifying windows at the new target, the mean duration must beat the smoothed baseline by more than 3%. The worst window must stay within 110% of the baseline worst. Failure sends the target back to the starting pool and freezes further growth. Pressure can veto the trial separately.

An earlier r86 record observed a move from 1,536 to 1,664 MiB and back. The five `88-package` pairs below measure a fixed configuration with adaptive growth off. The SHA-256 of the internal r86 acceptance record is `c72a81b769e0d11fac17aeb772da00f72ce101ca224c8b9cdbd9cfff63aa70c4`.

[Android checkpoint and memory measurements](devices.md#checkpoints) cover the phone's separate execution path.

## Two different questions

The r88 fixed trials used an 8,192-token window, one sequence, four readers, 12 prefill threads, temperature zero and seed 100. Online adaptation was disabled. Processes were restarted between runs and the OS file cache was left intact. Both arms used CPU computation.

| Setting | `88-package` A | `88-package` B | `88-vram` A | `88-vram` B |
| --- | ---: | ---: | ---: | ---: |
| Host expert pool, MiB | 1,536 | 2,560 | 2,560 | 2,560 |
| Decode threads | 12 | 6 | 6 | 6 |
| Batch and microbatch | 256 | 512 | 512 | 512 |
| Same-layer requests, slot reuse and bounded scan | off | on | on | on |
| VRAM cache, MiB | 0 | 3,072 | 0 | 3,072 |

The first comparison changes the configuration as a whole. The second isolates the extra cache. The five prompt types were Chinese explanation, C++ completion, number translation, a math derivation and log summarization. The sixth VRAM pair repeats the first prompt in reverse order. Counting each input once gives +3.79% decode throughput.

## Reading the output

From the repository root, run `python evidence/recompute.py`. Each percentage is the median across pairs of `100 × (B / A − 1)` for that metric. For example, the five `88-package` changes in decode rate were +54.37%, +55.17%, +58.75%, +55.00% and +47.47%. The middle value after sorting is +55.00%. The script uses unrounded numbers.

| Study | Pairs | Comparison | Median decode change |
| --- | ---: | --- | ---: |
| `87-package` | 5 | r86 baseline to r87 combined settings | +52.17% |
| `87-vram` | 6 | VRAM off to on, 24 positions per result, two prompts per process | +6.63% |
| `88-vs86` | 5 | Baseline engine revisions under the same guard | +1.47% |
| `88-vs87` | 5 | Enhanced configurations, matching digests on the two tracked native libraries | +3.85% |
| `88-package` | 5 | Standard to combined | +55.00% |
| `88-vram` | 6 | Combined host settings, VRAM off to on | +3.77% |

The script also prints a cross-block comparison. The two blocks ran at different times with uncontrolled order. That exploratory number cannot isolate the effect of a single change. The 3.85% comparison illustrates variation without establishing a statistical noise threshold.

- `decode_tps` uses the engine's predicted rate. `first_ms` and `wall_ms` start with the server ready. `gap95_ms` is a percentile within each stream.
- `decode_read_bytes` and `prefill_read_bytes` are pager counters. The Windows process read counter in the conversation file covers more activity. Neither measurement establishes physical disk traffic.
- `rss_peak_mib` measures peak working set. `process_private_peak_mib` measures peak private commit. The analysis reports median differences in MiB. These counters overlap and must not be added. In `88-package` private commit rose by 4,391 MiB.
- `tokens_sha256` and `scores_sha256` describe output IDs and logged probability records including the top two alternatives. The script checks that the recorded digests agree within pairs covering 976 output positions. The CSVs contain no raw arrays from which to regenerate these hashes. The optional `--archives` mode is for the original private archives only.
- In the separate conversation, turn 1 was cold and turn 3 involved two inference calls. For turns 2 and 4–10, sum `cached` and divide by the sum of `input`. The result is 10,095 / 10,296. The median of `first_s` across those eight turns is 7.6955 seconds. The timer spans the outer turn. Worker counters refer to the last call within it.

## Build boundaries

The paired r88 trials used an early enhanced native library with SHA-256 prefix `1c75c173f6cd`. A later internal build used `9f53f479cd1a`. The conversation used worker `f40c2bfe50b7` before a log parsing change produced `889af75c1a91`. These measurements describe the sampled builds. Hardware, prompts and trials overlap across studies.

A separate sustained run stopped at 156.4 seconds with 3,198.56 MiB available, below the 3,200 MiB experiment threshold. That incomplete run is outside the paired CSV. The public extracts support arithmetic checks on completed trials only.
