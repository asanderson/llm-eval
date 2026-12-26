# Candidate models from Ollama, Hugging Face and LM Studio

Review of 2026-11-23. Until this review, candidates reached the experiments two ways: the [nightly LiveBench discovery](MODEL_DISCOVERY.md), which raises LiveBench-scored models published by an allowlisted Hugging Face organization, and, for decision models, Ollama's launch post of 2026-09-29. This review also read the [Ollama library](https://ollama.com/library) (with its [decision-model search](https://ollama.com/search?q=decision)), [Hugging Face](https://huggingface.co/models) (its API, by organization and by name) and [LM Studio's model catalog](https://lmstudio.ai/models).

[Find and qualify a model or agent harness for specific hardware](CANDIDATE_QUALIFICATION.md).

Nothing here was measured when the review was written; the note below says what has been measured since. Weight sizes are the catalog's planning arithmetic on the parameter count that Hugging Face publishes (GiB = 2^30 bytes, weights only, about 4.9 bits per weight for Q4_K_M and 8.5 for Q8_0), compared with the MSI Raider's 24 GiB of VRAM and 63.4 GiB of RAM (51 GiB in the WSL2 guest); KV cache, activations and loader peaks come on top. A US model is one whose developer and base models are all from organizations headquartered in the United States ([model origins](MODELS.md#model-origins)). A candidate still needs the catalog's review before it runs: license file, a pinned artifact, engine support and measured fit ([what the status means](MODELS.md#what-the-status-means)).

**Since the review (2026-11-24).** Inkling 2 Mini and Muse Glimmer 30B are in the [catalog](MODELS.md) as `inkling2-mini-26b` and `muse-glimmer-30b`, so that they can be measured, and their publishers' organizations (`thinkingmachines`, `meta-models`) are on the discovery allowlist. The catalog counts the language model of Muse Glimmer alone (27.9B parameters, 27.61 GiB at Q8_0): its GGUF files leave out the 1.9B perception encoder, which the 29.8B of the tables below includes. Two decision models turned out not to run on the Raider: Ollama publishes `pplx-decider-flash` and `autotrust-jev` for its MLX runner only, like `strands-decider`, and `ollama pull` refuses both on Linux ([decision models](#decision-models)). Their case templates were removed. Apart from those two rows, the two sentences that counted the templates, the MLX note in step 1 of [repeating the review](#repeating-the-review), the note of 2026-12-03 and the measurements of 2026-11-24, the text below is the review as written on 2026-11-23.

**Since the review (2026-12-03).** Qwen4 35B-A3B (`qwen4-35b-moe`), MedGemma 2 26B-A4B (`medgemma2-26b-moe`) and MedGemma 2 E4B (`medgemma2-e4b`) are in the [catalog](MODELS.md). They were reviewed with the other new repositories that the [nightly model pin check](MODELS.md#nightly-model-pin-check) listed or was about to list. The others are recorded with the reason in [`catalog/model-discovery.json`](../catalog/model-discovery.json).

**Since the review (2026-12-20).** Muse Glimmer 1.5 30B, Meta's successor to Muse Glimmer 30B (published 2026-12-10 under `meta-models`, Apache 2.0), is in the [catalog](MODELS.md) as `muse-glimmer15-30b`. The nightly [model pin check](MODELS.md#nightly-model-pin-check) had listed its eight repositories as new; the seven precision builds and drafters are recorded as rejected in [`catalog/model-discovery.json`](../catalog/model-discovery.json). Like 1.0, it counts as its 27.9B language model (27.61 GiB planning weights at Q8_0). Ollama 0.40.25, the pinned version, adds `muse-glimmer-1.5:30b`, whose model layer is the publisher's INT4 Q4_K GGUF file (15.69 GB) with a 1.66 GB projector and a 1.88 GB DFlash-2 drafter. LM Studio's catalog lists it as `meta/muse-glimmer-1.5`. On 2026-12-23 it [ran in categorization, summarization, visual analysis and hardware fit](results/README.md#muse-glimmer-15-30b-on-five-platforms-windows-and-wsl2-2026-12-23) on Windows and in WSL2, and on 2026-12-24 [on ik_llama.cpp `4b410dc` and KoboldCpp 1.127.1](results/README.md#muse-glimmer-15-30b-on-newer-ik_llamacpp-and-koboldcpp-windows-and-wsl2-2026-12-24).

**Since the review (2026-12-24).** Nemotron-Labs Cascade 3 30B-A3B, NVIDIA's coding-agent model of 2026-12-18, is in the [catalog](MODELS.md) as `nemotron-cascade3-30b`. It has the architecture of Nemotron 3 Nano 30B, whose base model it was trained from (OpenMDW-1.1; a US model). The other new repositories that the nightly [model pin check](MODELS.md#nightly-model-pin-check) listed that day are recorded with the reason in [`catalog/model-discovery.json`](../catalog/model-discovery.json). One of them may become a candidate: NVIDIA's Dory 2.0 4B, a small model that repeats a block of layers one to four times per token, waits for engine support. On that day it was an open pull request in [llama.cpp](https://github.com/ggml-org/llama.cpp/pull/32766) and in [vLLM](https://github.com/vllm-project/vllm/pull/69214); the check lists it again after 2027-01-31.

**Measured on 2026-11-24, in WSL2.**

- *Hardware fit* ([results](results/README.md#hardware-fit-of-muse-glimmer-30b-and-inkling-2-mini-in-wsl2-of-2026-11-24)). Both models stay inside VRAM at 4 bits. Inkling 2 Mini at IQ4_NL passes 27 of 27 smoke checks on LM Studio 0.4.28+2 and on KoboldCpp 1.125.1; Ollama 0.40.17 cannot load it. Muse Glimmer 30B at KQuant Q4_K_M passes 24 of 27 on Ollama and LM Studio and 18 of 27 on KoboldCpp.
- *Decision models* ([results](results/README.md#decision-models-in-wsl2-of-2026-11-24)). The ten case templates, nine models of the table below with `tev1` at both sizes, choose the right category in six of six decisions (two prompts, three times each) on Ollama 0.40.16, at 12 ms (`d1`) to 0.3 to 0.5 s (`clef`) per decision. The 2B sizes of `d1` and `d1-omni` and the multilingual `laya` were not run.
- *Model offloading and legal models.* Not measured yet for any model this review found.

**Measured on 2026-12-05, on Windows.**

- *Decision models* ([results](results/README.md#decision-models-on-windows-2026-12-05)). All fourteen case templates, the ten above and `d3` and `kev` at 4B and 9B, choose the right category in six of six decisions on Ollama 0.40.21, at 15 ms (`d1-omni`) to 0.47 s (`clef`) per decision. `d3` and `kev` take 27 to 61 ms. `clef` and `clef-flash` ran with only 4 of 65 and 10 of 33 layers on the GPU.

## Why these models were missing

**Only two decision models.** The decision-models experiment (then `llm-routing`) was written on 2026-10-08 from Ollama's [launch post](https://ollama.com/blog/ollama-now-supports-jev-style-decision-models), which named three models: `nimble` (9B, Bespoke Labs), `tev1` (4B, Together AI) and `tev1:0.8b`. Case templates were written for `nimble` and `tev1` only, and no source the repository reads lists decision models since: LiveBench does not score them, so the nightly discovery never raises one. On 2026-11-23 Ollama's library lists twelve official decision models ([table below](#decision-models)); nine have case templates (`tev1` one for each of its two sizes). The other three (`strands-decider`, `pplx-decider-flash` and `autotrust-jev`) run only with MLX on Apple silicon.

**Mistral.** The catalog has two Mistral AI models. Mistral Small 3.1 24B was added from the LiveBench review as a bf16 capacity test. It was measured on every harness on Windows and in WSL2 and passes 6 of 27 checks at 2.2 to 2.9 output tokens per second, so it never reaches a top-five table. Mistral 5 Nano Preview (95.2B parameters, 6.7B active, jointly pretrained with NVIDIA) was added on 2026-12-18 from the 2026-12-16 LiveBench discovery as a conditional offloading candidate; its sibling Mistral 5 Flash Preview (422B, 24B active) was rejected as too large. Other newer Mistral releases did not enter the catalog: the nightly discovery raises only models that LiveBench scores and matches them by name, which date-coded Mistral ids escape (they are listed for a manual look instead), and Mistral Large 4 (1T parameters, 52B active) was rejected as too large on 2026-11-10. Mistral AI is headquartered in Paris, so no Mistral model is a US model.

**Thinking Machines Lab.** Its open-weight models on Hugging Face (organization `thinkingmachines`, all Apache 2.0) are Inkling (952B, 2026-07-14), Inkling Small (266B, 2026-07-27), Inkling 2 Small (594B, 2026-11-04) and Inkling 2 Mini (26.4B with 5.4B active, 2026-11-17). Inkling and Inkling 2 Small are far beyond 87 GiB of VRAM and RAM at any precision; Inkling Small needs about 62 GiB even at 2 bits per weight. Inkling 2 Mini appeared after the catalog's last review of 2026-11-08, and `thinkingmachines` is not an organization the discovery allowlists. It is the strongest new US candidate for hardware fit.

**Beam, Muse and Ornith.**

- *Beam* is Reflection AI's (New York) Beam 1.0: 501B parameters, 23B active, Apache 2.0, on Hugging Face as [`reflection/Beam-1.0-501B-A23B`](https://huggingface.co/reflection/Beam-1.0-501B-A23B) since 2026-10-07. Ollama offers only `beam:cloud` and LM Studio only its cloud. Even at 2 bits per weight it needs about 117 GiB, so it cannot run on the Raider; a hosted deployment would be a hosted arm, which the local experiments do not use.
- *Muse* is Meta's: [Muse Glimmer 30B](https://huggingface.co/meta-models/Muse-Glimmer-30B) (29.8B, Apache 2.0, 2026-08-09; Ollama `muse-glimmer:30b`; in LM Studio's catalog) and Muse Spark Open (816B, 42B active, Muse Model License with limited commercial terms), which Ollama and LM Studio serve only from their clouds. Muse Glimmer is published under `meta-models`, not under `meta-llama`, the Meta organization the discovery allowlists, so it was never matched. It is a US model that fits in VRAM at 4 bits.
- *Ornith* is Ornith AI's (formerly DeepReinforce) Ornith-1.5 family: 9B, 35B-A3B, 122B and 397B, MIT license, on Hugging Face under [`ornith-ai`](https://huggingface.co/ornith-ai) from 2026-08-18 to 2026-10-20, and on Ollama as `ornith-1.5`. Ornith-1.5-35B-A3B has exactly the parameter count of Qwen3.5-35B-A3B (35,951,822,704) and Ornith-1.5-122B that of Qwen3.5-122B-A10B (125,086,497,008), and every Ornith-1.5 model card says the family extends Ornith-1.0, which was developed on top of Qwen3.5 and Gemma4 (the cards' structured `base_model` field is empty). The Qwen base makes it a non-US model whatever the developer's headquarters, which were not verified.

## Hardware fit

Models whose weights fit in 24 GiB of VRAM with room for the KV cache.

| Model | Developer | US model | Parameters | Q4_K_M | Q8_0 | License | Where |
|---|---|---|---:|---:|---:|---|---|
| Inkling 2 Mini | Thinking Machines Lab | yes | 26.4B (5.4B active) | 15.1 GiB | 26.1 GiB | Apache 2.0 | [Hugging Face](https://huggingface.co/thinkingmachines/Inkling-2-Mini) (GGUF from unsloth, ggml-org, lmstudio-community and bartowski) · Ollama `inkling-2-mini` · LM Studio |
| Muse Glimmer 30B | Meta | yes | 29.8B | 17.0 GiB | 29.5 GiB | Apache 2.0 | [Hugging Face](https://huggingface.co/meta-models/Muse-Glimmer-30B) (GGUF in `meta-models/Muse-Glimmer-30B-GGUF`) · Ollama `muse-glimmer:30b` · LM Studio |
| Muse Glimmer 1.5 30B (catalogued) | Meta | yes | 29.8B | 14.6 GiB (INT4 Q4_K; 16.2 GiB with the projector) | 27.6 GiB (unsloth Q8_0) | Apache 2.0 | [Hugging Face](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) (GGUF in `meta-models/Muse-Glimmer-1.5-30B-GGUF`) · Ollama `muse-glimmer-1.5:30b` · LM Studio |
| Nemotron 3 Nano 30B (catalogued) | NVIDIA | yes | 31.6B (3B active) | 18.0 GiB | 31.2 GiB | NVIDIA Nemotron Open Model License | [Hugging Face](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16) · LM Studio |
| Nemotron-Labs Cascade 3 30B-A3B (catalogued) | NVIDIA | yes | 31.6B (3B active) | 23.0 GiB (Q4_K_S 20.9 GiB) | 31.3 GiB | OpenMDW-1.1 | [Hugging Face](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B) (GGUF from [bartowski](https://huggingface.co/bartowski/Nemotron-Labs-Cascade-3-30B-A3B-GGUF); file sizes) |
| gpt-oss-20b (catalogued control) | OpenAI | yes | 20.9B | 11.9 GiB | 20.7 GiB | Apache 2.0 | [Hugging Face](https://huggingface.co/openai/gpt-oss-20b) · LM Studio |
| Gemma 4 26B A4B and 31B (catalogued) | Google | yes | 25.8B and 31.3B | 14.7 and 17.8 GiB | 25.5 and 30.9 GiB | Apache 2.0 | [Hugging Face](https://huggingface.co/google/gemma-4-26B-A4B-it) · LM Studio |
| Ornith-1.5-35B-A3B | Ornith AI | no | 36.0B (3B active) | 20.5 GiB | 35.6 GiB | MIT | [Hugging Face](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B) (GGUF in `ornith-ai/Ornith-1.5-35B-A3B-GGUF`) · Ollama `ornith-1.5:35b` |
| Ornith-1.5-9B | Ornith AI | no | 9.7B | 5.5 GiB | 9.6 GiB | MIT | [Hugging Face](https://huggingface.co/ornith-ai/Ornith-1.5-9B) · Ollama `ornith-1.5:9b` |
| Devstral Small 2 24B | Mistral AI | no | 24.0B | 13.7 GiB | 23.8 GiB | Apache 2.0 | [Hugging Face](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) · Ollama `devstral-small-2` · LM Studio |
| Magistral Small 24B, Ministral 3 (3B, 8B, 14B) | Mistral AI | no | 24B; 3B to 14B | – | – | Apache 2.0 | Ollama `magistral`, `ministral-3` · LM Studio |

LM Studio's catalog also lists US models whose parameter counts were not read for this review: Granite 4.1 (3B, 8B, 30B; IBM), Olmo 3 (7B, 32B; Ai2), Rnj-1 8B (Essential AI), LFM2-24B-A2B (Liquid AI) and Nemotron 3 Nano Omni 30B (NVIDIA). Their base models have to be checked before they count as US models.

## Model offloading

Models whose weights exceed 24 GiB of VRAM but fit in VRAM and RAM together.

| Model | Developer | US model | Precision and weights | Note |
|---|---|---|---|---|
| Inkling 2 Mini | Thinking Machines Lab | yes | Q8_0 26.1 GiB; BF16 49.2 GiB | The same model as in hardware fit: a precision comparison across the VRAM boundary |
| Muse Glimmer 30B | Meta | yes | Q8_0 29.5 GiB; BF16 55.5 GiB | BF16 exceeds the 51 GiB WSL2 guest |
| Ornith-1.5-35B-A3B | Ornith AI | no | Q8_0 35.6 GiB | 3B active: a sparse split like Qwen3.5 35B A3B, which leads the WSL2 offload ranking |
| Mistral Small 4 119B | Mistral AI | no | Q3 at about 3.9 bits 54.2 GiB; Q4_K_M 68.1 GiB | [Hugging Face](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603), Apache 2.0; native Windows only: it exceeds the WSL2 guest |
| Nemotron 3 Super 120B, Nemotron 3.5 Super VL 120B, gpt-oss-120b, Laguna S 2.1 118B (catalogued, conditional) | NVIDIA, OpenAI, Poolside | yes | see the [catalog](MODELS.md) | Already catalogued; not yet measured |
| Ornith-1.5-122B | Ornith AI | no | Q3 at about 3.9 bits 56.8 GiB; Q4_K_M 71.4 GiB | [Hugging Face](https://huggingface.co/ornith-ai/Ornith-1.5-122B), MIT, 125.1B parameters; native Windows only: it exceeds the WSL2 guest |
| Inkling Small | Thinking Machines Lab | yes | 61.9 GiB at 2 bits only | [Hugging Face](https://huggingface.co/thinkingmachines/Inkling-Small), Apache 2.0, 266.0B parameters; native Windows only, and a 2-bit quantization is a quality risk of its own |

## Decision models

Official decision models of the Ollama library on 2026-11-23, and `d3` and `kev`, recorded on 2026-12-05. The harness serves decision models through Ollama's SystemOne endpoint (`/v1/systemone`) and, since 2026-12-15, through that of llama.cpp (all fourteen measured models) and ik_llama.cpp (`nimble` and `nimble-v3` only; results on [Windows](results/README.md#decision-models-on-llamacpp-and-ik_llamacpp-windows-2026-12-15) and in [WSL2](results/README.md#decision-models-in-wsl2-on-llamacpp-ik_llamacpp-and-ollama-2026-12-23)), and the pinned Ollama 0.40.25 meets every minimum version listed. LM Studio's catalog lists no decision model. Each runnable model has a case template in the [decision models experiment](../experiments/decision-models/README.md#decision-models-and-case-templates).

| Ollama tag | Developer | Base model | Sizes | License | US model | Note |
|---|---|---|---|---|---|---|
| `nimble` | Bespoke Labs | Qwen3.5-9B | 9B | Apache 2.0 | no | Measured on Windows and WSL2 (6 of 6 decisions) |
| `tev1` | Together AI | Qwen3.5 | 4B, 0.8B | not stated on its page | no | Both sizes measured on Windows and WSL2 (6 of 6 decisions) |
| `nimble-v3` | Bespoke Labs | Qwen3.5-9B | 9B | CC BY-NC 4.0, noncommercial use only | no | Ollama 0.40.4 or later |
| `pplx-decider` | Perplexity | Qwen3.8-27B | 27B | Apache 2.0 | no | Text, JSON and images |
| `pplx-decider-flash` | Perplexity | Qwen3.5-4B | 4B | Apache 2.0 | no | Distilled from `pplx-decider`. MLX on Apple silicon only (all five tags on 2026-11-24): not runnable on the Raider, so no template |
| `clef` | Cloudflare | Qwen3.8-27B | 27B | Apache 2.0 | no | Also served from Ollama's cloud (`clef:cloud`) |
| `clef-flash` | Cloudflare | Qwen3.5-9B | 9B | Apache 2.0 | no | |
| `d1` | Liquid AI | LFM2.5-VL-3B (3B tag), LFM3-VL-2B (2B tag) | 3B, 2B | LFM Open License v1.0 | yes | With `d1-omni`, the only US decision models in the library. The base of the 2B tag is named on its [Hugging Face card](https://huggingface.co/LiquidAI/d1-2B) |
| `d1-omni` | Liquid AI | LFM2.5-Encoder-350M (600M tag), LFM3-Omni-2B (2B tag) | 600M, 2B | LFM Open License v1.0 | yes | Images and short English speech too. The base of the 2B tag is named on its [Hugging Face card](https://huggingface.co/LiquidAI/d1-Omni-2B) |
| `autotrust-jev` | AutoTrust | Qwen3.5-9B, Qwen3.8-27B, Qwen3.5-35B-A3B | 9B, 27B-VL, 35B | Apache 2.0 | no | Bases from the Hugging Face cards of AutoTrust's decider models. MLX on Apple silicon only (all eleven tags on 2026-11-24): not runnable on the Raider, so no template |
| `laya` | Convai Innovations | ModernBERT-large (421M), mmBERT-base (322M multilingual) | 421M; 322M multilingual | Apache 2.0 | no | Ollama 0.40.0 or later; an encoder with no text generation. ModernBERT comes from Answer.AI and LightOn of France |
| `strands-decider` | Strands Agents | Qwen3.5-2B-Base | 2B | Apache 2.0 | no | MLX on Apple silicon only: not runnable on the Raider, so no template |
| `d3` | vLLM Semantic Router | Qwen3.5-4B (4B), Qwen3.5-9B (9B) | 2B, 4B, 9B, 27B | Apache 2.0 | no | Text, structured state and still images; Ollama 0.40.9 or later. Outside Apple silicon its tags select Q8_0 files. Bases from the GGUF metadata of the 4B and 9B `q8_0` tags, which have templates |
| `kev` | Jared Palmer | Qwen3.5-4B-Base (4B), Qwen3.5-9B-Base (9B) | 0.8B, 4B, 9B, 27B | Apache 2.0 | no | Text only. The default tag (9B, NVFP4) and the `mlx` tags need the MLX runner; the 4B and 9B `q8_0` tags run with llama.cpp and have templates. Bases from their GGUF metadata; the page says that the 0.8B, 4B and 9B weights merge the publisher's adapters with Qwen3.5 bases and that 27B is its full checkpoint |

Community uploads with a decision tag (for example `aminroudaki/decisio-v3` and `nsru/winit`) are not official listings and were not reviewed.

## Legal models

The legal models experiment serves its roles with models from the same catalog; its published runs use `kimi-linear-48b` (Moonshot AI), which is not a US model. US models that the offload and hardware-fit runs measured or that this review found (Nemotron 3 Nano 30B, the Gemma 4 models, gpt-oss-20b, Inkling 2 Mini, Muse Glimmer 30B) are the candidates for a US-only legal run.

## Embedding models

Review of 2026-12-04 for the [embedding models experiment](../experiments/embedding-models/README.md): text embedding models with open weights and a GGUF file. Nothing in this table has been measured for publication. A size is the size of the file that Hugging Face or the Ollama library lists. The first five rows have an [example case](../experiments/embedding-models/README.md#local-model-campaigns) and an entry in [`catalog/model-origins.json`](../catalog/model-origins.json).

| Model | Developer | Base model | Parameters | Dimensions | Context (tokens) | GGUF file and size | License | US model | Note |
|---|---|---|---|---|---|---|---|---|---|
| [EmbeddingGemma 2](https://huggingface.co/google/embeddinggemma-2) | Google | Gemma 4 architecture | 270M (text path) | 768 | 8,192 | [ggml-org](https://huggingface.co/ggml-org/embeddinggemma-2-GGUF) Q8_0, 0.310 GB | Apache 2.0 | yes | Ollama tag `embeddinggemma-2:270m-q8_0-text`. Its card says to run it in bfloat16 or float32, never float16. Architecture `gemma-embedding2`: support in KoboldCpp 1.126 and LM Studio 0.4.29 is unverified |
| [nomic-embed-text v1.5](https://huggingface.co/nomic-ai/nomic-embed-text-v1.5) | Nomic AI | none listed | 137M | 768 | 2,048 in the GGUF (8,192 on the card) | [official](https://huggingface.co/nomic-ai/nomic-embed-text-v1.5-GGUF) Q8_0, 0.146 GB | Apache 2.0 | yes | Example case on all three servers: the oldest and best supported encoder here |
| [Granite Embedding 311M multilingual R2](https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2) | IBM | none named; ModernBERT architecture | 312M | 768 | 32,768 | [community](https://huggingface.co/mykor/granite-embedding-311m-multilingual-r2-GGUF) Q8_0, 0.347 GB | Apache 2.0 | yes | No prefix. Its card says Ollama does not support ModernBERT models; untested on Ollama 0.40.21 |
| [LFM2.5-Embedding-350M](https://huggingface.co/LiquidAI/LFM2.5-Embedding-350M) | Liquid AI | LFM2.5-350M-Base | 354M | 1,024 | 512 | [official](https://huggingface.co/LiquidAI/LFM2.5-Embedding-350M-GGUF) Q8_0, 0.379 GB | LFM Open License v1.0 | yes | Commercial use only below a revenue of 10 million dollars a year. Not in the Ollama library |
| [llama-nemotron-embed-1b-v2](https://huggingface.co/nvidia/llama-nemotron-embed-1b-v2) | NVIDIA | Llama 3.2 1B (Meta) | 1.24B | 2,048 | 8,192 | [community](https://huggingface.co/mykor/llama-nemotron-embed-1b-v2-GGUF) Q8_0, 1.321 GB | NVIDIA Open Model License with the Llama 3.2 Community License | yes | Bidirectional attention with mean pooling; the community conversion is unverified |
| EmbeddingGemma 300m | Google | Gemma 3 | 303M | 768 | 2,048 | Ollama tag `embeddinggemma:300m-qat-q8_0`, 338 MB | Gemma terms | yes | Gated on Hugging Face; the Ollama tag is not. Predecessor of EmbeddingGemma 2 |
| [nomic-embed-text v2 MoE](https://huggingface.co/nomic-ai/nomic-embed-text-v2-moe) | Nomic AI | XLM-RoBERTa base (Meta) | 475M (305M active) | 768 | 512 | [official](https://huggingface.co/nomic-ai/nomic-embed-text-v2-moe-GGUF) Q8_0, 0.512 GB | Apache 2.0 | yes | Architecture `nomic-bert-moe`: KoboldCpp support unverified |
| [Granite Embedding English R2](https://huggingface.co/ibm-granite/granite-embedding-english-r2) | IBM | none named; ModernBERT architecture | 149M | 768 | 8,192 | [community](https://huggingface.co/mradermacher/granite-embedding-english-r2-GGUF) Q8_0, 0.160 GB | Apache 2.0 | yes | English only |
| [harrier-oss-v1-270m](https://huggingface.co/microsoft/harrier-oss-v1-270m) | Microsoft | Gemma 3 270M (Google), by its entry in the MTEB repository | 268M | 640 | 32,768 | community only, 0.292 to 0.300 GB at Q8_0 | MIT | yes | Needs last-token pooling, which neither community GGUF records |
| [Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) | Alibaba (Qwen) | Qwen3-0.6B-Base | 0.6B | 1,024 | 32K | [official](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B-GGUF) Q8_0, 0.639 GB | Apache 2.0 | no | Last-token pooling and an instruction on queries only. Also 4B and 8B |
| [voyage-4-nano](https://huggingface.co/MongoDB/voyage-4-nano-GGUF) | Voyage AI (MongoDB) | Qwen 3 (Alibaba) | 346M | 2,048 | 32,000 | official Q8_0, 0.374 GB | Apache 2.0 | no | Needs llama.cpp b11729 or newer and Ollama 0.40.7 or newer |
| Nemotron-3-Embed-1B | NVIDIA | Ministral 3 3B (Mistral AI) | 1.14B | 2,048 | 32,768 | community only, 1.220 GB at Q8_0 | OpenMDW-1.1 | no | NVIDIA lists PyTorch and vLLM as its runtimes |
| snowflake-arctic-embed-l-v2.0 | Snowflake | bge-m3-retromae (BAAI) | 568M | 1,024 | 8,192 | Ollama tag `snowflake-arctic-embed2`, 1.2 GB | Apache 2.0 | no | |
| bge-m3 | BAAI | XLM-RoBERTa large (Meta) | 567M | 1,024 | 8,192 | Ollama tag `bge-m3`, 1.2 GB | MIT | no | |

No open text embedding weights were found from OpenAI, Cohere (nothing after 2023), Meta, Salesforce (nothing after the noncommercial SFR-Embedding-2_R) or Mistral AI (its 2026 embedder is multimodal). LM Studio's web catalog lists no embedding model, so each one is loaded there from a GGUF file. Scores on the model cards use different benchmarks and versions and are not compared here.

## Code generation

Review of 2026-12-09, repeated on 2026-12-23, for the [code generation experiment](../experiments/code-generation/README.md), by the owner's rule: the most appropriate models by published benchmarks, independent ones first, each measured on all five harnesses. It replaces the list of 2026-12-07, which named models built for code without reading a benchmark. The review has [its own page](candidates/code-generation.md), with the sources that were read, the rules, the models left out and the open questions; [`model-evidence.json`](../experiments/code-generation/model-evidence.json) records every score of these files with the address and the SHA-256 of the file or page it came from. The [matrix](../experiments/code-generation/matrix.json) names the same 16 files. The second lookup read the newest LiveBench release and every file listing, with [`scripts/code_generation_evidence.py`](../scripts/code_generation_evidence.py): Muse Glimmer 1.5 and Mistral 5 Nano entered the list and Qwen3-Coder-30B-A3B left it. The owner then added Granite 4.2 8B.

Nothing in this table has been measured in this experiment. A score is that of the published model as its evaluator ran it, not of the quantized file, and scores of different sources or releases cannot be ranked together. Sizes and licences are those of the repositories on Hugging Face on 2026-12-23, at the commit that the [review](candidates/code-generation.md) used; none of them is gated. The lock decides the tier of a case, not this table. The first row of each tier is its primary file, which has an example case on every harness; every row has an entry in [`catalog/model-origins.json`](../catalog/model-origins.json).

| Tier | Model | Developer | Parameters | GGUF file and size | License | US model | Evidence and note |
|---|---|---|---|---|---|---|---|
| small | [Qwen2.5-Coder-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) | Alibaba (Qwen) | 7.6B | [bartowski](https://huggingface.co/bartowski/Qwen2.5-Coder-7B-Instruct-GGUF) Q4_K_M, 4,683,074,336 bytes (4.36 GiB) | Apache 2.0 | no | BigCodeBench 48.8 and 40.4; Aider code editing 57.9. No thinking phase |
| small | [Granite 4.2 8B](https://huggingface.co/ibm-granite/granite-4.2-8b) | IBM | 8.8B | [publisher's](https://huggingface.co/ibm-granite/granite-4.2-8b-GGUF) Q4_K_M, 5,347,917,952 bytes (4.98 GiB) | Apache 2.0 | yes | SciCode 31.5 on its Artificial Analysis page. Added by the owner on 2026-12-23. Thinks by default |
| small | [Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B) | Alibaba (Qwen) | about 9B | [bartowski](https://huggingface.co/bartowski/Qwen_Qwen3.5-9B-GGUF) Q4_K_M, 6,169,341,984 bytes (5.75 GiB) | Apache 2.0 | no | SciCode 29.5 on its Artificial Analysis page. Thinks by default |
| medium | [Qwen2.5-Coder-14B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct) | Alibaba (Qwen) | 14.8B | [bartowski](https://huggingface.co/bartowski/Qwen2.5-Coder-14B-Instruct-GGUF) Q4_K_M, 8,988,111,072 bytes (8.37 GiB) | Apache 2.0 | no | BigCodeBench 56.7 and 48.2, first of its size class; Aider code editing 69.2. No thinking phase |
| medium | [Phi-4](https://huggingface.co/microsoft/phi-4) | Microsoft | 14.7B | [bartowski](https://huggingface.co/bartowski/phi-4-GGUF) Q4_K_M, 9,053,114,816 bytes (8.43 GiB) | MIT | yes | BigCodeBench 55.4 and 45.5, second of its size class. No thinking phase |
| medium | [Phi-4-reasoning-plus](https://huggingface.co/microsoft/Phi-4-reasoning-plus) | Microsoft | 14.66B | [bartowski](https://huggingface.co/bartowski/microsoft_Phi-4-reasoning-plus-GGUF) Q4_K_M, 9,053,116,416 bytes (8.43 GiB) | MIT | yes | LiveBench Coding 60.59 (release 2025-04-25). Always reasons: 0 of 27 checks passed on Ollama and LM Studio in the offloading runs, at a 2,048-token cap |
| large | [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) | Alibaba (Qwen) | 27.3B | [unsloth](https://huggingface.co/unsloth/Qwen3.8-27B-GGUF) UD-Q4_K_XL, 17,659,407,264 bytes (16.45 GiB) | Apache 2.0 | no | LiveBench 2.0 Coding 69.3 (release 2026-11-06). Hardware fit measured the file of an earlier commit inside VRAM on all five harnesses. Thinks by default |
| large | [Muse Glimmer 1.5](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) | Meta | 30B | [publisher's](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF) INT4-Q4_K, 15,686,273,440 bytes (14.61 GiB) | Apache 2.0 with a usage policy | yes | LiveBench 2.0 Coding 55.6 (release 2026-12-16). Reasons before it answers. Catalogued as `muse-glimmer15-30b` |
| large | [Inkling 2 Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | Thinking Machines Lab | 26.4B (3.4B active, 5.4B effective for a token) | [ggml-org](https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF) IQ4_NL, 17,627,940,768 bytes (16.42 GiB) | Apache 2.0; the card links the publisher's use policy | yes | LiveBench 2.0 Coding 46.4 (release 2026-12-16). Measured inside VRAM on all five harnesses. Reasons before it answers |
| large | [Qwen2.5-Coder-32B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct) | Alibaba (Qwen) | 32.8B | [bartowski](https://huggingface.co/bartowski/Qwen2.5-Coder-32B-Instruct-GGUF) IQ4_XS, 17,693,154,272 bytes (16.48 GiB) | Apache 2.0 | no | BigCodeBench 58.0 and 49.0, first of the models up to 34B; Aider code editing 71.4. Its Q4_K_M file leaves no room for the cache |
| xlarge | [Mistral 5 Nano](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) | Mistral AI | 95B (7B active) | [ggml-org](https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF) MXFP4, 53,382,640,032 bytes (49.72 GiB) | Modified MIT with a revenue limit | no | LiveBench 2.0 Coding 61.5 (release 2026-12-16), the best of the open-weight models that the rules of the review let into a tier. Needs engine versions of mid-December 2026 or later. Reasons before it answers. Catalogued as `mistral5-nano-95b` |
| xlarge | [Qwen4 35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | Alibaba (Qwen) | 35B (3B active), 56.8B stored with its n-gram table | [bartowski](https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF) Q4_K_M, 37,308,182,816 bytes (34.75 GiB) | Apache 2.0 | no | LiveBench 2.0 Coding 53.1 (release 2026-12-16; 77.8 in the release before). Ran in model offloading on all five harnesses. Thinks by default |
| xlarge | Qwen3.8-27B, as above | Alibaba (Qwen) | 27.3B | unsloth Q8_0, 29,047,086,048 bytes (27.05 GiB), pinned | Apache 2.0 | no | The `large` primary at 8 bits. Catalogued as `qwen38-27b` |
| xlarge | [gpt-oss-120b](https://huggingface.co/openai/gpt-oss-120b) | OpenAI | 117B (5.1B active) | [ggml-org](https://huggingface.co/ggml-org/gpt-oss-120b-GGUF) MXFP4, 63,387,346,208 bytes (59.03 GiB) | Apache 2.0 with a usage policy | yes | LiveBench Coding 60.21 (2026-01-08 table); Aider polyglot 41.8. Ran in model offloading on all five harnesses. Always reasons. Keeps its place by the owner's exception |
| 2xlarge | [MiniMax-M2.5](https://huggingface.co/MiniMaxAI/MiniMax-M2.5) | MiniMax | 229B (10B active) | [unsloth](https://huggingface.co/unsloth/MiniMax-M2.5-GGUF) UD-Q3_K_XL in four parts, 101,296,670,304 bytes (94.34 GiB) | The publisher's own, with prohibited uses | no | LiveBench Coding 70.70 and Agentic Coding 51.67 (2026-01-08 table). Always reasons. Above the installed memory. Split into parts: not on LM Studio |
| 2xlarge | [Devstral 2 123B](https://huggingface.co/mistralai/Devstral-2-123B-Instruct-2512) | Mistral AI | 123B | [bartowski](https://huggingface.co/bartowski/mistralai_Devstral-2-123B-Instruct-2512-GGUF) Q5_K_M in three parts, 88,317,329,056 bytes (82.25 GiB) | Modified MIT with a revenue limit | no | LiveBench Coding 66.79 and Agentic Coding 43.33 (2026-01-08 table). Dense: expect well under one output token per second. Split into parts: not on LM Studio |

Left out, with the evidence and the reason, on [the review's page](candidates/code-generation.md#left-out): Gemma 4 31B, whose 4-bit files leave no room for its cache and whose newest LiveBench Coding score is the lowest of its release; the dense 32B models at Q4_K_M; Qwen3-Coder-30B-A3B and Devstral Small 2, whose only independent scores are of a lower class than those of the files in their tiers; the candidates that the review put before the owner and the owner did not choose (Nemotron Nano 9B V2 and Falcon-H1R-7B for `small`; Nemotron 3.5 Super VL 120B, Qwen3-Next-80B-A3B, GLM-4.6V and Qwen3-Coder-Next for `xlarge`); models of more than 250 billion parameters, of which a file just above the memory of the machine holds fewer than 3 bits per weight; the models of the list of 2026-12-07 without an independent score of their own in a leaderboard (Granite 4.2 30B, Rnj-1, Gemma 4 12B, gpt-oss-20b, Laguna XS 2.1 and S 2.1, Kimi-Dev-72B); files between 68 and 74 GiB, whose tier changes between a native OS and WSL2; and everything in [Too large for the Raider](#too-large-for-the-raider).

## Tool use

The [tool use experiment](../experiments/tool-use/README.md) measures 11 files on five servers, chosen by published evidence, independent sources first. Every source was read again on the measuring machine on 2026-12-25, and the list of files stayed as it was. Nothing in this table has been measured in this experiment. Evidence, sizes and known risks are on [the review's page](candidates/tool-use.md).

| Tier | Model | Developer | GGUF file | US model |
|---|---|---|---|---|
| small | [Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B), primary | Alibaba (Qwen) | bartowski Q4_K_M | no |
| small | [Granite 4.2 8B](https://huggingface.co/ibm-granite/granite-4.2-8b) | IBM | publisher's Q4_K_M | yes |
| medium | [gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b), primary | OpenAI | ggml-org MXFP4 | yes |
| medium | [Gemma 4 12B](https://huggingface.co/google/gemma-4-12B-it) | Google | lmstudio-community Q4_K_M | yes |
| medium | [Phi-4-reasoning-plus](https://huggingface.co/microsoft/Phi-4-reasoning-plus), negative control | Microsoft | bartowski Q4_K_M | yes |
| large | [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B), primary | Alibaba (Qwen) | unsloth UD-Q4_K_XL | no |
| large | [Gemma 4 26B-A4B](https://huggingface.co/google/gemma-4-26B-A4B-it) | Google | lmstudio-community Q4_K_M | yes |
| large | [Qwen3.6-27B](https://huggingface.co/Qwen/Qwen3.6-27B) | Alibaba (Qwen) | bartowski Q4_K_M | no |
| xlarge | [Qwen4 35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B), primary | Alibaba (Qwen) | bartowski Q4_K_M | no |
| xlarge | [gpt-oss-120b](https://huggingface.co/openai/gpt-oss-120b) | OpenAI | ggml-org MXFP4 | yes |
| xlarge | Qwen3.8-27B, as above | Alibaba (Qwen) | unsloth Q8_0 | no |

## Content experiments

Reviews of 2026-12-08, the first for the four content experiments. Until then "every relevant model" was undefined for them: their runs used the models that were installed. Each review has its own page, which lists every model found with the decision and the reason. An independent check of each review confirmed most of its claims; its corrections are applied, and claims it could not confirm are marked unverified. Nothing in the "to measure" tables has been measured for these experiments, and every download needs approval. Many models appear in several experiments, so the download totals below overlap.

- [Categorization](candidates/categorization.md): 5 models measured (all US models) and 40 to measure (20 US models, 18 not and 2 of unclear origin). The 128-token output cap is the main risk for models that reason. 29 entries are not relevant (too large, no engine at the pinned versions, an output other than the chat JSON object, or another task) and 2 were deferred until weights are published, of which GLM-5.4 is rejected as too large since 2026-12-24. The files to measure come to about 990 GB (about 1,066 GB with Qwen3.8 Flash Next).
- [Summarization](candidates/summarization.md): 5 models measured (all US models) and 35 to measure (18 US models, 4 of unclear origin and 13 others). 24 entries are not relevant and 2 were deferred (GLM-5.4 had no published weights until 2026-12-23 and is rejected as too large since 2026-12-24; Qwen3.8-Flash-Next needs a load probe). The files to measure come to about 1,015 GB.
- [Visual analysis](candidates/visual-analysis.md): 5 models measured and 67 to measure (25 US models, 38 not and 4 of unclear or mixed origin). 18 are not relevant (no image input or projector, no pinned engine for the vision path, an output this experiment does not score, a gated repository, or too large), and GLM-5.4, then deferred, is rejected as too large since 2026-12-24. The files to measure come to about 1.4 TB. Unlike the other reviews, which apply the catalog's 70 GiB planning budget, this one counts VRAM plus RAM (87.4 GiB) as the fit limit.
- [Transcription](candidates/transcription.md): 5 models measured (all US models) and 38 to measure (24 US models, 10 not and 4 of unrecorded origin). 11 of these run through an adapter or wrapper that exists; 26 need a new `command` wrapper and one needs NeMo-Speech.cpp. 24 are not relevant. The files to measure come to about 272 GB, 58.7 GB of it for the 11 that need no new code.

Each check also found models the review had missed (13, 14, 5 and 5 entries): they are listed on the pages and still need the same review.

## Too large for the Raider

| Model | Developer | Parameters | Smallest weights considered |
|---|---|---|---|
| Beam 1.0 | Reflection AI | 501B (23B active) | 116.7 GiB at 2 bits |
| Muse Spark Open | Meta | 816B (42B active) | cloud only on Ollama and LM Studio |
| Inkling 2 Small | Thinking Machines Lab | 594B | 138.3 GiB at 2 bits |
| Inkling | Thinking Machines Lab | 952B | 221.7 GiB at 2 bits |
| Mistral Large 4 | Mistral AI | 1T (52B active) | rejected on 2026-11-10 |
| Mistral 5 Flash Preview | Mistral AI | 422B (24B active) | rejected on 2026-12-18 |
| Ornith-1.5-397B | Ornith AI | 403.4B | 93.9 GiB at 2 bits |
| GLM-5.4 | Z.ai | 754B | rejected on 2026-12-24; 176 GiB at 2 bits |

## Announced, weights not published yet

Checked on 2026-12-04. No experiment includes this model. It has a `deferred` decision in [`catalog/model-discovery.json`](../catalog/model-discovery.json), and the nightly checks list it again after the date shown.

| Model | Developer | Parameters | Expected release | Fit on the Raider | Listed again after |
|---|---|---|---|---|---|
| MiniMax M4 | MiniMax | 2.74T (66B active) | "Soon", by its [README](https://github.com/MiniMax-AI/MiniMax-M4); no date | Too large: 638 GiB at 2 bits | 2027-01-15 |

Microsoft's Sico-GUI (0.8B to 9B) was on this list until its weights were published. It was rejected on 2026-12-17: its models operate Android apps, which no experiment measures. Z.ai's GLM-5.4 left the list on 2026-12-24, the day after its weights were published: it is [too large](#too-large-for-the-raider).

## Repeating the review

1. Ollama: the [decision search](https://ollama.com/search?q=decision) and the [newest library models](https://ollama.com/library?sort=newest); each model page names its developer, base model, sizes and minimum Ollama version, and its tags page marks the tags that need MLX (a model with no other tag does not run on the Raider).
2. Hugging Face: `https://huggingface.co/api/models?author=ORG&sort=createdAt&direction=-1` for each publisher, and `https://huggingface.co/api/models/REPO` for the parameter count (`safetensors.total`), license and base model (`cardData.base_model`) of a candidate.
3. LM Studio: the [model catalog](https://lmstudio.ai/models), local and cloud entries.
4. Record each decision as the [catalog](MODELS.md) does, and each new model's origin in [`catalog/model-origins.json`](../catalog/model-origins.json).
