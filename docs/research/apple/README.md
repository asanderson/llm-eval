# Apple GPUs and Mac systems for local LLM inference

**US research snapshot · December 20, 2026 · 21 desktop and 7 laptop configurations**

For one person running Llama 3.3 70B at Q4, the **64 GB Mac mini M5 Pro** was the lowest-priced Mac in the survey with comfortable room at 8K context. For the Q8 version or GPT-OSS-120B, start with the **128 GB Mac Studio M5 Max**. The cheaper 96 GB M3 Ultra is a close call for long conversations.

[Interactive Apple report](./report.html) · [Contributing hardware measurements](../../HARDWARE_PARTICIPATION.md) · [Experimental methodology](../../METHODOLOGY.md)

On GitHub, open the interactive report and choose **Download raw file**. Open the saved HTML in a browser to filter all 28 configurations, change precision and context, and explore the benchmark charts. The calculations work offline. Links to the underlying sources require a connection.

## Six Macs for larger models

Each configuration below fits either target individually at 8K under the assumptions in the next section. The ranking favors headroom for one user, then considers purchase cost, reported stock, portability and bandwidth. Each price covers a complete computer before tax and shipping. The memory is shared by the CPU, GPU and macOS. GPU core counts refer to the listed chip variant.

| Rank | Mac and GPU cores | Memory · bandwidth | SSD | US price and stock at survey | Why choose it |
|---:|---|---|---:|---|---|
| 1 | Studio M5 Max, 40 | 128 GB · 614 GB/s | 512 GB | [$5,099](https://www.bhphotovideo.com/c/buy/mac-studio/ci/52937), backorder | Room for longer prompts or additional sessions. Budget for model storage. |
| 2 | Studio M3 Ultra, 60 | 96 GB · 819 GB/s | 1 TB | [$4,599](https://www.bhphotovideo.com/c/buy/mac-studio/ci/52937/pn/2), in stock | Lower price, more storage and less memory headroom. |
| 3 | MacBook Pro 16″ M5 Max, 40 | 128 GB · 614 GB/s | 2 TB | [$6,999](https://www.bhphotovideo.com/c/product/1957098-REG/apple_mbp_m5p_155_16_macbook_pro_m5.html/overview), in stock | Portable large-model testing. Check sustained power and thermals. |
| 4 | Studio M3 Ultra, 60 | 256 GB · 819 GB/s | 1 TB | [$8,499](https://www.bhphotovideo.com/c/buy/mac-studio/ci/52937/pn/2), in stock | Lower-cost 256 GB option for larger weight files. |
| 5 | Studio M5 Ultra, 80 | 256 GB · 1,200 GB/s | 1 TB | [$10,799](https://www.bhphotovideo.com/c/buy/mac-studio/ci/52937/pn/2), coming soon | Higher bandwidth. The 64-core option was $1,300 less with the same bandwidth. |
| 6 | Studio M3 Ultra, 80 | 512 GB · 819 GB/s | 4 TB | [$15,719](https://www.apple.com/shop/product/g1cedll/a/Refurbished-Mac-Studio-Apple-M3-Ultra-chip-with-32%E2%80%91Core-CPU-and-80%E2%80%91Core-GPU), limited refurbished stock | Largest pool at a discount. Availability depends on the individual listing. |

Apple also listed a [512 GB M5 Ultra with 80 GPU cores](https://www.apple.com/shop/buy-mac/mac-studio/m5-ultra-chip-36-core-cpu-80-core-gpu-512gb-memory-1tb-storage). The survey found a $22,299 [retail listing](https://www.bhphotovideo.com/c/buy/mac-studio/ci/52937/pn/2) with a 1 TB SSD marked coming soon. An Apple configuration option alone does not establish a delivery date. Backorder means the retailer showed temporarily out of stock.

### When a smaller Mac is enough

| Workload | Example system and US listing | Trade-off |
|---|---|---|
| Small models and Metal compatibility | [Mac mini M6, 16 GB, $899 base](https://www.apple.com/newsroom/2026/08/apple-unveils-a-more-powerful-mac-mini-featuring-the-all-new-m6-and-m5-pro/) | Allow for macOS and other applications before allocating a large cache. |
| Qwen3-32B Q4 at 8K | [Mac mini M6, 32 GB, $1,399](https://www.bhphotovideo.com/c/buy/mac/ci/52975) or [MacBook Air M5, 32 GB, $1,549](https://www.bhphotovideo.com/c/product/1957237-REG/apple_mba_m5_28_13_macbook_air_m5.html) | Estimated 22.4 GiB against a 27.2 GiB budget. Both were in stock. |
| Llama 3.3 70B Q4 at 8K | [Mac mini M5 Pro, 64 GB, $2,699](https://www.bhphotovideo.com/c/buy/mac/ci/52975/pn/2) or [Studio M5 Max, 64 GB, $3,499](https://www.bhphotovideo.com/c/buy/mac/ci/52975) | Both were in stock. The Studio doubles nominal bandwidth from 307 to 614 GB/s. Measure the speedup on the intended model. |

The full survey also covers the iMac, MacBook Neo, other MacBook Pro configurations and earlier Mac Studio models. Check Apple's [mini](https://www.apple.com/mac-mini/specs/), [Studio](https://www.apple.com/mac-studio/specs/), [previous Studio](https://support.apple.com/en-us/122211) and [MacBook Pro](https://www.apple.com/macbook-pro/liquid-retina-xdr-display/specs/) specifications before comparing variants.

## How much can the GPU use?

Count unified memory once. In **Model fit**, reserve 15% of the nominal pool for macOS and CPU use. Compare the remaining 85% with the actual weight file, one key/value cache per concurrent user and a 2 GiB runtime allowance. The calculator approximates advertised GB as GiB for capacity and converts decimal GGUF file sizes to GiB. A margin below 10% of budget is tight. Check the engine's allocation limit, memory pressure and swap during the run.

| File and format | 1 user at 8K | 1 user at 32K or 4 at 8K | Smallest surveyed pool that clears the 8K estimate |
|---|---:|---:|---:|
| [Qwen3-32B](https://huggingface.co/bartowski/Qwen_Qwen3-32B-GGUF) Q4_K_M | 22.4 GiB | 28.4 GiB | 32 GB |
| [Llama 3.3 70B](https://huggingface.co/bartowski/Llama-3.3-70B-Instruct-GGUF/blob/main/README.md) Q4_K_M | 44.1 GiB | 51.6 GiB | 64 GB |
| Llama 3.3 70B Q8_0 | 74.3 GiB | 81.8 GiB | 96 GB, tight |
| [GPT-OSS-120B](https://github.com/ggml-org/llama.cpp/blob/master/benches/dgx-spark/dgx-spark.md) MXFP4 | 61.6 GiB | 63.3 GiB | 96 GB |

**Why the 96 GB decision is close.** Llama 70B Q8 needs about 69.8 GiB for weights. The FP16 cache grows from 2.5 GiB at 8,192 total tokens to 10 GiB at 32,768. Including buffers, the longer conversation exceeds the 81.6 GiB planning budget by about 0.2 GiB. Test a smaller cache or use 128 GB. The GPT-OSS figures conservatively assume full attention throughout. Its [sliding windows](https://huggingface.co/openai/gpt-oss-120b/blob/main/config.json) can reduce cache use.

**Parameter limits** gives a separate first estimate when the model file is unknown. Reserve 20% of memory for all overhead, then divide the remainder by 0.56, 1.00 or 1.86 GiB per billion parameters. Do not apply both reserves to the same calculation.

| Unified memory | Q4 | Q8 | BF16 |
|---|---:|---:|---:|
| 32 GB | 45.7B | 25.6B | 13.8B |
| 64 GB | 91.4B | 51.2B | 27.5B |
| 96 GB | 137.1B | 76.8B | 41.3B |
| 128 GB | 182.9B | 102.4B | 55.1B |
| 256 GB | 365.7B | 204.8B | 110.1B |
| 512 GB | 731.4B | 409.6B | 220.2B |

These figures estimate resident inference weights. Actual file sizes, context, engine limits and concurrent requests determine usable capacity. Training has additional memory costs.

## What the measurements show

The [llama.cpp Metal community table](https://github.com/ggml-org/llama.cpp/discussions/4167) reports Llama 2 7B Q4_0 results for 512 prompt and 128 generated tokens. Hosts, builds and settings vary. Each row represents a chip class. The measurements give a starting point for replication on a specific Mac.

| GPU | Prompt tokens/s | Generated tokens/s |
|---|---:|---:|
| M5 Ultra, 80 cores | 4,945 | 179.1 |
| M5 Max, 40 cores | 3,220 | 119.9 |
| M3 Ultra, 60 cores | 1,073 | 88.4 |
| M5 Pro, 16 cores | 1,340 | 67.6 |
| M6, 12 cores | 989 | 35.7 |
| M5, 10 cores | 723 | 31.9 |

Longer prompts changed results in an [oMLX submission](https://omlx.ai/benchmarks/performance/r8zj8266) on a 96 GB M3 Ultra. GPT-OSS-120B MXFP4-Q8 generation fell from 77.5 tokens/s at 4K to 59.8 at 32K. In a separate [M5 Max Studio test](https://tbreak.com/mac-studio-m5-max-review-local-ai/), Ollama generated 75.65 tokens/s on GPT-OSS-120B at about 106 W sustained at the outlet. Use the same engine, artifact and context to compare energy per answer across machines.

These third-party measurements are outside the project's [measured rankings](../../RANKINGS.md). For a reference run, pin the GGUF and llama.cpp build, record Metal offload, context, warmup, wall power and swap, and score the same answers first. Evaluate [MLX-LM](https://github.com/ml-explore/mlx-lm) separately when the model representation differs.
