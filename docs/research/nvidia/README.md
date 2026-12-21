# NVIDIA GPUs and systems for local LLM inference

**US research snapshot · December 18, 2026 · 47 configurations**

A 24 GiB RTX 5090 Laptop GPU can hold Qwen3-32B at Q4 with an 8K context and a small margin. For Llama 3.3 70B at Q4, the first question is whether the application can tolerate CPU offload. Keeping the weights and cache on one GPU takes about 44 GiB including the runtime allowance. The 32 GB desktop RTX 5090 still falls short.

[Interactive NVIDIA report](./report.html) · [Hardware guide](../../HARDWARE.md) · [Reproduce a run](../../REPRODUCE.md)

On GitHub, open the interactive report, choose **Download raw file**, then open the saved HTML in a browser. The calculator and charts work offline. Source links require a connection.

## Which hardware is worth testing first?

These priorities assume access to the project's MSI Raider reference laptop. They favor the least disruptive way to run a larger model for one user. Start with the answer quality your application requires, then compare the speed of configurations that meet it.

| Priority | Configuration | US price at survey | Reason to test it |
|---|---|---|---|
| 1 | Raider, 24 GiB VRAM + 64 GiB host RAM | No new purchase | Establish a local baseline. Measure offload before buying a second machine. |
| 2 | [DGX Spark](https://www.nvidia.com/en-us/products/workstations/dgx-spark/), 128 GB unified | [$6,950 system](https://marketplace.nvidia.com/en-us/enterprise/personal-ai-supercomputers/?superchip=GB10), orderable | Fits the 70B Q8 and GPT-OSS-120B examples below individually. Verify Linux on Arm support for the server and extensions. |
| 3 | [RTX PRO 5000 Blackwell](https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/), 72 GB ECC | [$11,000 card](https://www.bhphotovideo.com/c/buy/server-graphics-cards/ci/53619), in stock | For a compatible workstation running long 70B Q4 prompts. The 48 GB card cost $1,500 less and had the same rated 1,344 GB/s bandwidth and 300 W power. |
| 4 | RTX PRO 6000 Blackwell Max-Q, 96 GB ECC | [$16,300 card](https://www.bhphotovideo.com/c/buy/server-graphics-cards/ci/53619), promotional, in stock | Consider when the 72 GB card runs out of room for 70B Q8 or simultaneous sessions. Test the intended batch size. |

For a Windows on Arm target, the [MSI EdgeMesa X-005US](https://us-store.msi.com/Edge-AI-PCs) offered 128 GB unified memory at $7,499 and 300 GB/s, compared with 273 GB/s for DGX Spark. Check [how Windows allocates GPU memory](https://docs.nvidia.com/rtx-spark/rtx-spark-porting-guide/latest/uma/) before relying on the entire pool.

## How much memory does a model need?

The model calculator counts one copy of the weights, a key/value (KV) cache per active sequence and a configurable runtime allowance. Here each sequence has 8,192 tokens including input and output, the cache uses FP16, and the runtime allowance is 2 GiB. Totals are rounded after calculation.

| Weight file | Weights | KV for one user | Total for one | Total for four | One-user implications |
|---|---:|---:|---:|---:|---|
| [Qwen3-32B](https://huggingface.co/bartowski/Qwen_Qwen3-32B-GGUF) Q4_K_M | 18.4 GiB | 2.0 GiB | 22.4 GiB | 28.4 GiB | Tight on 24 GB |
| [Llama 3.3 70B](https://huggingface.co/bartowski/Llama-3.3-70B-Instruct-GGUF/blob/main/README.md) Q4_K_M | 39.6 GiB | 2.5 GiB | 44.1 GiB | 51.6 GiB | Tight on 48 GB |
| Llama 3.3 70B Q8_0 | 69.8 GiB | 2.5 GiB | 74.3 GiB | 81.8 GiB | Exceeds 72 GB |
| [GPT-OSS-120B](https://github.com/ggml-org/llama.cpp/blob/master/benches/dgx-spark/dgx-spark.md) MXFP4 | 59.0 GiB | 0.56 GiB | 61.6 GiB | 63.3 GiB | Fits on 72 GB dedicated, exceeds the 64 GB shared budget |

For full attention, cache bytes equal `2 × layers × KV heads × head width × bytes per element × tokens × users`. The factor of two covers keys and values. The GPT-OSS estimate conservatively provisions every layer for full context. [Windowed attention](https://huggingface.co/openai/gpt-oss-120b/blob/main/config.json) can reduce it. At 32K, one 70B Q4 session needs about 51.6 GiB, the same cache budget as four independent 8K sessions.

The calculator converts decimal weight-file sizes to GiB and approximates marketed memory in GB as GiB. It reserves 15% of unified memory for CPU and OS use. A margin below 10% of the available budget counts as tight. Display use, ECC, fragmentation and prompt processing can consume additional memory.

### Approximate parameter ceilings

For early planning, the **Parameter limits** tab reserves 15% of dedicated memory or 20% of unified memory, then divides the remainder by 0.56, 1.00 or 1.86 GiB per billion parameters. This shortcut replaces the detailed calculation above. It does not separately model context length or concurrency.

| Memory | Q4 | Q8 | BF16 |
|---|---:|---:|---:|
| 16 GB dedicated | 24.3B | 13.6B | 7.3B |
| 24 GB dedicated | 36.4B | 20.4B | 11.0B |
| 32 GB dedicated | 48.6B | 27.2B | 14.6B |
| 72 GB dedicated | 109.3B | 61.2B | 32.9B |
| 96 GB dedicated | 145.7B | 81.6B | 43.9B |
| 128 GB unified | 182.9B | 102.4B | 55.1B |

Use the actual model file when available. For a mixture of experts, budget for all stored weights even though the model activates only some experts per token.

## What the measurements show

**Project evidence.** In the [December 5 Raider Windows offload campaign](../../results/model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/README.md), both Ollama and LM Studio passed 21 of 27 GPT-OSS-120B checks. Both passed only 3 of 9 reasoning checks. Ollama delivered 26.68–26.99 output tokens/s across categories and LM Studio delivered 20.85–21.67. An application that needs stronger reasoning should test another model before optimizing these speeds.

**External evidence.** The [llama.cpp CUDA scoreboard](https://github.com/ggml-org/llama.cpp/discussions/15013) reports the following Llama 2 7B Q4_0 runs with Flash Attention. The order is by generation rate. Hosts, builds and power settings vary. The laptop figure represents the GPU class.

| GPU | Prompt processing, 512 tokens (tokens/s) | Generation, 128 tokens (tokens/s) |
|---|---:|---:|
| RTX 5090 desktop | 14,970 | 300.4 |
| RTX PRO 6000 Blackwell, unspecified power setting | 16,619 | 281.1 |
| RTX 5080 desktop | 9,488 | 184.7 |
| RTX 5070 Ti desktop | 8,420 | 182.4 |
| RTX 5090 Laptop | 7,642 | 158.1 |
| RTX 5060 Ti 16 GB | 4,196 | 93.5 |
| DGX Spark | 3,661 | 56.7 |

The 5070 Ti and 5080 both had 16 GB. The 5080 cost $700 more for roughly 1% higher generation speed in these submissions. Recheck prompt processing, sustained generation and time to first token on the intended model before paying that premium.

## Other deployment options

| Segment | Example and survey availability | Capacity and deployment constraint |
|---|---|---|
| [GeForce cards](https://www.nvidia.com/en-us/geforce/graphics-cards/compare/) | [Tracked](https://www.tomshardware.com/pc-components/gpus/lowest-gpu-prices-tracking) 5060 Ti 16 GB at $799. Tight supply for 5070 Ti at $1,399, 5080 at $2,099 and 5090 at $6,995. | Desktop 5090 has 32 GB and 1,792 GB/s. Include host, power supply and cooling costs. |
| [Laptop](https://www.nvidia.com/en-us/geforce/laptops/50-series/) | [Acer Predator Helios 18 AI](https://www.bhphotovideo.com/c/buy/nvidia-geforce-rtx-50-series-laptops/ci/60436/pn/2) at $4,500, in stock | The 5090 Laptop has 24 GB and 896 GB/s. Check the laptop's sustained power limit. |
| Embedded kit | [Jetson AGX Thor](https://marketplace.nvidia.com/en-us/enterprise/robotics-edge/?limit=30) at $5,499, orderable | 128 GB unified. [NVIDIA measured](https://developer.nvidia.com/embedded/jetson-benchmarks/) 4.7 tokens/s on Llama 3.3 70B for one user and 12.6 total for eight. |
| [DGX Station](https://www.nvidia.com/en-us/products/workstations/dgx-station/) | [Exxact GB300 tower](https://www.exxactcorp.com/Exxact-VWS-158270643-E158270643) from $104,830 | 252 GB HBM at 7,100 GB/s and 496 GB CPU memory at 396 GB/s. Placement determines bandwidth. |
| Server and rack | [HGX B200](https://store.supermicro.com/us_en/systems/gpu.html?stock=in_stock&system_applications=1766) from $455,927. [Vera Rubin NVL72](https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72/) by quote. | B200 has 180 GB per GPU across eight GPUs. Rubin has 288 GB per GPU across 72. Model sharding and interconnect costs matter. |

The survey uses December 14 GeForce price tracking and December 18 US listing observations, before tax and shipping. Prices and stock can change. The interactive report links each product to specifications and a listing or tracker. Power ratings cover the GPU or module. Measure the full host at the wall for operating cost.

For offload, keep host RAM and VRAM separate in the test record. For [multiple GPUs](https://github.com/ggml-org/llama.cpp/blob/master/docs/multi-gpu.md), record the layer split and per-device peak allocation. Reproduce the same artifact, prompts, context and concurrency on each candidate before comparing throughput. These estimates cover inference only.
