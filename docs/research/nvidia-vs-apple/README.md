# NVIDIA vs. Apple GPUs and systems for local LLM inference

**US research snapshot · December 20, 2026 · 80 configurations**

For a researcher who already has the project's 24 GiB Raider, the **128 GB Mac Studio M5 Max** adds the most useful capacity for a single user at the surveyed prices. Choose **DGX Spark** if the experiment requires Linux and CUDA on Arm. For concurrent requests, the faster choice depends on whether the model stays in GPU memory.

[Interactive comparison](./report.html) · [Reference hardware](../../HARDWARE.md) · [Experiment methodology](../../METHODOLOGY.md) · [Measured project rankings](../../RANKINGS.md)

On GitHub, open the comparison, choose **Download raw file** and open the HTML locally. The charts and calculator work offline. Under **Specs & prices**, select **Whole computers** to exclude standalone cards, kits and servers. Product and price links open the research sources.

## Ranked additions to the Raider

The target is one user running either Llama 3.3 70B Q8_0 or GPT-OSS-120B MXFP4 at 8K context. First require enough memory for each workload separately. Then consider observed speed, complete system cost, software coverage and availability. The ranking prioritizes a second platform and room for larger models. It gives higher priority to the measured 80-core M5 Ultra than a cost-first ranking would.

| Rank | Complete system | GPU-accessible memory · bandwidth | US price and survey status | Deciding factor |
|---:|---|---|---|---|
| 1 | [Mac Studio M5 Max](https://www.apple.com/mac-studio/specs/), 40 GPU cores | 128 GB shared · 614 GB/s | [$5,099](https://www.bhphotovideo.com/c/buy/mac-studio/ci/52937), backorder | Room to extend context and evaluate Metal and MLX. Includes only 512 GB storage. |
| 2 | [Mac Studio M3 Ultra](https://support.apple.com/en-us/122211), 60 GPU cores | 96 GB shared · 819 GB/s | [$4,599](https://www.bhphotovideo.com/c/buy/mac-studio/ci/52937/pn/2), in stock | Lower entry price. A 32K 70B Q8 session strains this budget. |
| 3 | [Mac Studio M5 Ultra](https://www.apple.com/mac-studio/specs/), 80 GPU cores | 256 GB shared · 1,200 GB/s | [$10,799](https://www.bhphotovideo.com/c/buy/mac-studio/ci/52937/pn/2), coming soon | Larger files and the fastest measured Mac in the comparison below. |
| 4 | [NVIDIA DGX Spark](https://www.nvidia.com/en-us/products/workstations/dgx-spark/) | 128 GB shared · 273 GB/s | [$6,950](https://marketplace.nvidia.com/en-us/enterprise/personal-ai-supercomputers/?superchip=GB10), orderable | Compact Linux CUDA host with a 4 TB SSD. Verify Arm compatibility. |
| 5 | Mac Studio M3 Ultra, 60 GPU cores | 256 GB shared · 819 GB/s | [$8,499](https://www.bhphotovideo.com/c/buy/mac-studio/ci/52937/pn/2), in stock | Saves $2,300 against the ranked 256 GB M5 Ultra if capacity matters most. |
| 6 | ABS Ryzen 9 with [RTX PRO 6000 Max-Q](https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/) | 96 GB dedicated · 1,792 GB/s | [$22,999](https://www.newegg.com/AI-Workstation/EventSaleStore/ID-2711), orderable | High concurrent throughput and 128 GB separate host RAM. Moves up for x86 CUDA serving. |
| 7 | [MSI EdgeMesa X-005US](https://docs.nvidia.com/rtx-spark/rtx-spark-porting-guide/latest/overview.html) | 128 GB shared · 300 GB/s | [$7,500](https://us-store.msi.com/Edge-AI-PCs), orderable | Windows on Arm with RTX Spark N1X. Check GPU memory allocation and runtime support. |

**Storage changes the price comparison.** Matching the Spark's 4 TB SSD lifts the [128 GB M5 Max](https://www.apple.com/shop/buy-mac/mac-studio/m5-max-chip-18-core-cpu-40-core-gpu-128gb-memory-4tb-storage) to a [surveyed $6,899](https://www.bhphotovideo.com/c/buy/mac/ci/52975/pn/2). The gap falls from $1,851 to $51. At that point the software stack and workload matter more than the purchase price.

The survey combines 47 NVIDIA entries including the reference laptop, five additional NVIDIA towers and 28 Macs. US prices exclude tax and shipping. Desktop GeForce prices use a [December 14 tracker](https://www.tomshardware.com/pc-components/gpus/lowest-gpu-prices-tracking). Other NVIDIA listings are from December 18 with selected updates on December 20. Mac and tower listings are from December 20. Backorder indicates temporary unavailability. Check current stock, shipping dates and any seller documentation requirements before purchase.

## When speed reverses the order

[PriceZen's llama.cpp comparison](https://pricezen.com/us/en/articles/guides/mac-studio-m5-ultra-for-ai/) used the same GPT-OSS file and build for the 4K prompt test. The 27B test used 1K prompts. Rates are tokens per second. Read down a column to compare systems. The last column sums eight simultaneous responses.

| GPU or system | GPT-OSS-120B prompt | GPT-OSS-120B generation | Qwen3.8-27B, one user | Qwen3.8-27B, eight total |
|---|---:|---:|---:|---:|
| RTX PRO 6000 Max-Q | 5,909 | **212** | 64.1 | 186 |
| B200 | 3,875 | 199 | **71.8** | 160 |
| H200 NVL | 3,135 | 183 | 65.2 | 128 |
| M5 Ultra, 80 GPU cores, 256 GB | 2,915 | 131 | 39.0 | 73.1 |
| DGX Spark | 1,577 | 56.9 | 13.2 | 52.5 |
| RTX 5090 desktop, 32 GB | 186 | 34.7 | 70.3 | **213** |

The desktop 5090 led the eight-user 27B test. The larger 120B file forced expert weights into host memory on that card. The M5 Ultra then generated about 3.8 times as many tokens per second as the desktop 5090. The [32 GB desktop GPU](https://www.nvidia.com/en-us/geforce/graphics-cards/compare/) differs from the [24 GB laptop GPU](https://www.nvidia.com/en-us/geforce/laptops/50-series/) in the project's reference machine. Server accelerators in the table provide context for throughput. Their host and deployment costs fall outside the desktop ranking.

Another [ComputerBase test](https://www.computerbase.de/artikel/pc-systeme/msi-edgemesa-n-ai-nvidia-rtx-spark-test.100328/seite-2) compared a 128 GB M5 Max MacBook Pro with a 128 GB EdgeMesa using llama-bench b11370, 2,048 prompt tokens and 128 generated tokens. EdgeMesa processed GPT-OSS-120B prompts slightly faster (2,064 vs. 1,976 tokens/s), while the Mac generated faster (109.4 vs. 63.4 tokens/s). Test prompt ingestion separately for document-heavy workloads.

## Why parameter count alone can mislead

A discrete NVIDIA GPU has its own VRAM. The Raider's 64 GiB of CPU RAM allows offload, but adding it to 24 GiB of VRAM overstates the capacity available at GPU bandwidth. Apple silicon, DGX Spark and EdgeMesa share one memory pool with the OS. Check engine-specific allocation limits. The [GB300 DGX Station](https://www.nvidia.com/en-us/products/workstations/dgx-station/) has two distinct bandwidth tiers, 252 GB of HBM plus 496 GB of coherent CPU memory.

| Representative configuration | Budget for model, cache and buffers | Approx. Q4 / Q8 / BF16 parameter ceilings |
|---|---:|---:|
| Raider, 24 GiB dedicated | 24.0 GiB | 36.4B / 20.4B / 11.0B |
| RTX 5090 desktop, 32 GB dedicated | 32.0 GiB | 48.6B / 27.2B / 14.6B |
| Mac mini M5 Pro, 64 GB shared | 54.4 GiB | 91.4B / 51.2B / 27.5B |
| Mac Studio M3 Ultra, 96 GB shared | 81.6 GiB | 137.1B / 76.8B / 41.3B |
| RTX PRO 6000, 96 GB dedicated | 96.0 GiB | 145.7B / 81.6B / 43.9B |
| M5 Max, Spark or EdgeMesa, 128 GB shared | 108.8 GiB | 182.9B / 102.4B / 55.1B |
| Mac Studio Ultra, 256 GB shared | 217.6 GiB | 365.7B / 204.8B / 110.1B |

**Model fit** treats advertised capacity in GB as approximate GiB and reserves 15% of shared memory for the OS and CPU. At 8,192 tokens, one user, FP16 cache and 2 GiB of buffers, [Llama 3.3 70B](https://huggingface.co/bartowski/Llama-3.3-70B-Instruct-GGUF/blob/main/README.md) needs about 44.1 GiB at Q4_K_M or 74.3 GiB at Q8_0. At 32K the latter grows to 81.8 GiB. [GPT-OSS-120B MXFP4](https://github.com/ggml-org/llama.cpp/blob/master/benches/dgx-spark/dgx-spark.md) needs about 61.6 GiB at 8K with a conservative full cache. The larger model fits in less memory here because the weights use different formats.

**Parameter limits** is an independent shortcut when the weight file is unknown. Reserve 15% of dedicated or 20% of shared memory for all overhead and divide the remainder by 0.56, 1.00 or 1.86 GiB per billion parameters. Actual files, cache and runtime allocations take precedence. A successful load alone says little about answer quality or serving speed.

## What to reproduce in llm-eval

The [Raider Windows campaign](../../results/model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/README.md) recorded GPT-OSS-120B output rates of 26.68–26.99 tokens/s in Ollama and 20.85–21.67 in LM Studio. Both passed 21 of 27 checks, including only three of nine reasoning checks. The campaign used different prompts and servers from the third-party tests above. Its results provide a starting point for a repeatable comparison.

1. Establish a quality threshold on held-out prompts. Pin weights, template, runtime revision, decoding settings, context, concurrency and power mode. Follow the [hardware participation guide](../../HARDWARE_PARTICIPATION.md) for a new platform.
2. Compare the same GGUF on llama.cpp Metal and CUDA. Record CPU offload, GPU allocation, memory pressure, swap, errors and completed requests. Repeat at 8K and 32K with one and four users.
3. Among configurations that meet the quality threshold, compare time to first token, generation speed, total throughput, tail latency and wall energy per successful answer. Measure full systems at the outlet. A GPU power rating and a Mac's full-system maximum cover different components.
4. Evaluate [MLX-LM](https://github.com/ml-explore/mlx-lm) and optimized CUDA servers separately when they require different formats or kernels. Publish measured runs separately from this research survey.
