# hardware-fit on raider-windows

[Setup evidence](../README.md) · [Results index](../../README.md)

## Can the model run here?

| Model and runtime | Job status | Completed | Checks passed | Prompt tokens observed | Time until text appears (median s) | Placement evidence | Source |
|---|---|---:|---:|---:|---:|---|---|
| muse-glimmer15-30b-int4-q4_k · ik_llama.cpp | succeeded | 27/27 | 24/27 | 164–187 | 4.51 | 53 of 53 layers reported on GPU, 721 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261224T025114Z-51c02d1c-fit-hardware-fit-1/README.md) |
| muse-glimmer15-30b-int4-q4_k · KoboldCpp | succeeded | 27/27 | 24/27 | 22–45 | 0.59 | 53 of 53 layers reported on GPU, 721 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261224T025114Z-51c02d1c-fit-hardware-fit-1/README.md) |
| muse-glimmer15-30b-int4-q4_k · LM Studio | succeeded | 27/27 | 24/27 | 164–187 | 4.71 | fit inferred from device memory, layer count unknown | [Report](../../../hardware-fit/campaign-20261223T220454Z-616e7afe-fit-hardware-fit-1/README.md) |
| muse-glimmer15-30b-int4-q4_k · LM Studio | succeeded | 27/27 | 24/27 | 164–187 | 4.72 | fit inferred from device memory, layer count unknown | [Report](../../../hardware-fit/campaign-20261223T210531Z-ea5cba67-fit-hardware-fit-1/README.md) |
| muse-glimmer15-30b-int4-q4_k · ik_llama.cpp | failed | not recorded | unscored | not recorded | not recorded | 53 of 53 layers reported on GPU | [Report](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/README.md) |
| muse-glimmer15-30b-int4-q4_k · KoboldCpp | succeeded | 27/27 | 24/27 | 22–45 | 0.59 | 53 of 53 layers reported on GPU, 721 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/README.md) |
| muse-glimmer15-30b-int4-q4_k · llama.cpp | succeeded | 27/27 | 24/27 | 164–187 | 4.67 | 53 of 53 layers reported on GPU, 721 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/README.md) |
| muse-glimmer15-30b-int4-q4_k · LM Studio | failed | not recorded | unscored | not recorded | not recorded | layer placement unknown | [Report](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/README.md) |
| muse-glimmer15-30b-int4-q4_k · Ollama | succeeded | 27/27 | 24/27 | 164–187 | 4.67 | 53 of 53 layers reported on GPU, 721 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/README.md) |
| qwen38-27b-ud-q4_k_xl · LM Studio | succeeded | 27/27 | 24/27 | 66–88 | 1.75 | fit inferred from device memory, layer count unknown | [Report](../../../hardware-fit/campaign-20261218T170743Z-e63d9d1e-fit-hardware-fit-1/README.md) |
| medgemma2-e4b-q8_0 · ik_llama.cpp | succeeded | 27/27 | 18/27 | 30–53 | 2.49 | 43 of 43 layers reported on GPU, 3536 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/README.md) |
| medgemma2-e4b-q8_0 · KoboldCpp | succeeded | 27/27 | 6/27 | 23–46 | 0.594 | 43 of 43 layers reported on GPU, 3536 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/README.md) |
| medgemma2-e4b-q8_0 · llama.cpp | succeeded | 27/27 | 18/27 | 30–53 | 1.82 | 43 of 43 layers reported on GPU, 3536 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/README.md) |
| medgemma2-e4b-q8_0 · LM Studio | failed | 27/27 | 18/27 | 30–53 | 1.83 | layer placement unknown | [Report](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/README.md) |
| medgemma2-e4b-q8_0 · Ollama | succeeded | 27/27 | 18/27 | 30–53 | 1.84 | 43 of 43 layers reported on GPU, 3536 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/README.md) |
| qwen38-27b-ud-q4_k_xl · ik_llama.cpp | succeeded | 27/27 | 24/27 | 66–88 | 1.84 | 66 of 66 layers reported on GPU, 682 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/README.md) |
| qwen38-27b-ud-q4_k_xl · KoboldCpp | succeeded | 27/27 | 24/27 | 23–45 | 2.51 | 66 of 66 layers reported on GPU, 682 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/README.md) |
| qwen38-27b-ud-q4_k_xl · llama.cpp | succeeded | 27/27 | 24/27 | 66–88 | 1.73 | 66 of 66 layers reported on GPU, 682 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/README.md) |
| qwen38-27b-ud-q4_k_xl · LM Studio | succeeded | 27/27 | 24/27 | 66–88 | 0.758 | fit inferred from device memory, layer count unknown | [Report](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/README.md) |
| qwen38-27b-ud-q4_k_xl · Ollama | succeeded | 27/27 | 24/27 | 66–88 | 1.74 | 66 of 66 layers reported on GPU, 682 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/README.md) |
| muse-glimmer-30b-kquant-17gb-q4_k_m · ik_llama.cpp | succeeded | 27/27 | 0/27 | 68–91 | 0.0629 | 53 of 53 layers reported on GPU, 721 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/README.md) |
| muse-glimmer-30b-kquant-17gb-q4_k_m · KoboldCpp | succeeded | 27/27 | 18/27 | 22–45 | 0.605 | 53 of 53 layers reported on GPU, 721 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/README.md) |
| muse-glimmer-30b-kquant-17gb-q4_k_m · llama.cpp | succeeded | 27/27 | 24/27 | 68–91 | 3.2 | 53 of 53 layers reported on GPU, 721 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/README.md) |
| muse-glimmer-30b-kquant-17gb-q4_k_m · LM Studio | succeeded | 27/27 | 24/27 | 68–91 | 3.36 | fit inferred from device memory, layer count unknown | [Report](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/README.md) |
| muse-glimmer-30b-kquant-17gb-q4_k_m · Ollama | succeeded | 27/27 | 24/27 | 68–91 | 3.21 | 53 of 53 layers reported on GPU, 721 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/README.md) |
| inkling2-mini-26b-iq4_nl · ik_llama.cpp | succeeded | 27/27 | 27/27 | 27–56 | 0.999 | 49 of 49 layers reported on GPU, 469 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/README.md) |
| inkling2-mini-26b-iq4_nl · KoboldCpp | succeeded | 27/27 | 27/27 | 15–44 | 1.16 | 49 of 49 layers reported on GPU, 469 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/README.md) |
| inkling2-mini-26b-iq4_nl · llama.cpp | succeeded | 27/27 | 27/27 | 27–56 | 0.871 | 49 of 49 layers reported on GPU, 469 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/README.md) |
| inkling2-mini-26b-iq4_nl · LM Studio | succeeded | 27/27 | 27/27 | 27–56 | 0.878 | fit inferred from device memory, layer count unknown | [Report](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/README.md) |
| inkling2-mini-26b-iq4_nl · Ollama | succeeded | 27/27 | 27/27 | 27–56 | 0.887 | 49 of 49 layers reported on GPU, 469 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/README.md) |
| gpt-oss-20b-mxfp4 · ik_llama.cpp | succeeded | 27/27 | 21/27 | 79–103 | 0.418 | 25 of 25 layers reported on GPU, 587 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/README.md) |
| gpt-oss-20b-mxfp4 · KoboldCpp | succeeded | 27/27 | 15/27 | 33–57 | 0.591 | 25 of 25 layers reported on GPU, 587 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/README.md) |
| gpt-oss-20b-mxfp4 · llama.cpp | succeeded | 27/27 | 24/27 | 79–103 | 0.619 | 25 of 25 layers reported on GPU, 587 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/README.md) |
| gpt-oss-20b-mxfp4 · LM Studio | succeeded | 27/27 | 21/27 | 79–103 | 0.617 | fit inferred from device memory, layer count unknown | [Report](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/README.md) |
| gpt-oss-20b-mxfp4 · Ollama | succeeded | 27/27 | 24/27 | 79–103 | 0.571 | 25 of 25 layers reported on GPU, 587 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/README.md) |
| medgemma2-e4b-q8_0 · KoboldCpp | failed | 27/27 | 6/27 | 23–46 | 0.582 | 43 of 43 layers reported on GPU | [Report](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/README.md) |
| medgemma2-e4b-q8_0 · LM Studio | failed | 27/27 | 18/27 | 30–53 | 1.94 | layer placement unknown | [Report](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/README.md) |
| medgemma2-e4b-q8_0 · Ollama | failed | 27/27 | 18/27 | 30–53 | 1.84 | 43 of 43 layers reported on GPU | [Report](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/README.md) |
| gpt-oss-20b-mxfp4 · KoboldCpp | succeeded | 27/27 | 15/27 | 33–57 | 0.574 | 25 of 25 layers reported on GPU | [Report](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md) |
| gpt-oss-20b-mxfp4 · LM Studio | succeeded | 27/27 | 24/27 | 79–103 | 0.505 | fit inferred from device memory, layer count unknown | [Report](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md) |
| gpt-oss-20b-mxfp4 · Ollama | succeeded | 27/27 | 24/27 | 79–103 | 0.419 | 25 of 25 layers reported on GPU | [Report](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md) |

## Memory at the tested prompts

Device-wide memory includes other processes. The reserve is the minimum free memory the experiment requests. Each peak covers the whole job, across prompt lengths.

| Date / model / runtime | Prompt tokens observed | Context window requested (tokens) | Peak used / total (MiB) | Reserve (MiB) | Fit verdict |
|---|---:|---:|---:|---:|---|
| 2026-12-24 · muse-glimmer15-30b-int4-q4_k · ik_llama.cpp | 164–187 | 8192 | 16904 / 24463 | 2048 | in_vram |
| 2026-12-24 · muse-glimmer15-30b-int4-q4_k · koboldcpp | 22–45 | 8192 | 16448 / 24463 | 2048 | in_vram |
| 2026-12-23 · muse-glimmer15-30b-int4-q4_k · lmstudio | 164–187 | 8192 | 15891 / 24463 | 2048 | in_vram |
| 2026-12-23 · muse-glimmer15-30b-int4-q4_k · lmstudio | 164–187 | 8192 | 17746 / 24463 | 2048 | in_vram |
| 2026-12-23 · muse-glimmer15-30b-int4-q4_k · ik_llama.cpp | not recorded | 8192 | 16365 / 24463 | 2048 | not_assessed |
| 2026-12-23 · muse-glimmer15-30b-int4-q4_k · koboldcpp | 22–45 | 8192 | 16291 / 24463 | 2048 | in_vram |
| 2026-12-23 · muse-glimmer15-30b-int4-q4_k · llama.cpp | 164–187 | 8192 | 15990 / 24463 | 2048 | in_vram |
| 2026-12-23 · muse-glimmer15-30b-int4-q4_k · lmstudio | not recorded | 8192 | 1057 / 24463 | 2048 | not_assessed |
| 2026-12-23 · muse-glimmer15-30b-int4-q4_k · ollama | 164–187 | 8192 | 16190 / 24463 | 2048 | in_vram |
| 2026-12-18 · qwen38-27b-ud-q4_k_xl · lmstudio | 66–88 | 8192 | 16987 / 24463 | 2048 | in_vram |
| 2026-12-11 · medgemma2-e4b-q8_0 · ik_llama.cpp | 30–53 | 8192 | 7270 / 24463 | 2048 | in_vram |
| 2026-12-11 · medgemma2-e4b-q8_0 · koboldcpp | 23–46 | 8192 | 7240 / 24463 | 2048 | in_vram |
| 2026-12-11 · medgemma2-e4b-q8_0 · llama.cpp | 30–53 | 8192 | 6618 / 24463 | 2048 | in_vram |
| 2026-12-11 · medgemma2-e4b-q8_0 · lmstudio | 30–53 | 8192 | 6528 / 24463 | 2048 | not_assessed |
| 2026-12-11 · medgemma2-e4b-q8_0 · ollama | 30–53 | 8192 | 6668 / 24463 | 2048 | in_vram |
| 2026-12-11 · qwen38-27b-ud-q4_k_xl · ik_llama.cpp | 66–88 | 8192 | 18344 / 24463 | 2048 | in_vram |
| 2026-12-11 · qwen38-27b-ud-q4_k_xl · koboldcpp | 23–45 | 8192 | 18420 / 24463 | 2048 | in_vram |
| 2026-12-11 · qwen38-27b-ud-q4_k_xl · llama.cpp | 66–88 | 8192 | 17980 / 24463 | 2048 | in_vram |
| 2026-12-11 · qwen38-27b-ud-q4_k_xl · lmstudio | 66–88 | 8192 | 18546 / 24463 | 2048 | in_vram |
| 2026-12-11 · qwen38-27b-ud-q4_k_xl · ollama | 66–88 | 8192 | 17980 / 24463 | 2048 | in_vram |
| 2026-12-11 · muse-glimmer-30b-kquant-17gb-q4_k_m · ik_llama.cpp | 68–91 | 8192 | 17562 / 24463 | 2048 | in_vram |
| 2026-12-11 · muse-glimmer-30b-kquant-17gb-q4_k_m · koboldcpp | 22–45 | 8192 | 17352 / 24463 | 2048 | in_vram |
| 2026-12-11 · muse-glimmer-30b-kquant-17gb-q4_k_m · llama.cpp | 68–91 | 8192 | 17066 / 24463 | 2048 | in_vram |
| 2026-12-11 · muse-glimmer-30b-kquant-17gb-q4_k_m · lmstudio | 68–91 | 8192 | 17066 / 24463 | 2048 | in_vram |
| 2026-12-11 · muse-glimmer-30b-kquant-17gb-q4_k_m · ollama | 68–91 | 8192 | 17268 / 24463 | 2048 | in_vram |
| 2026-12-11 · inkling2-mini-26b-iq4_nl · ik_llama.cpp | 27–56 | 8192 | 19824 / 24463 | 2048 | in_vram |
| 2026-12-11 · inkling2-mini-26b-iq4_nl · koboldcpp | 15–44 | 8192 | 19392 / 24463 | 2048 | in_vram |
| 2026-12-11 · inkling2-mini-26b-iq4_nl · llama.cpp | 27–56 | 8192 | 18558 / 24463 | 2048 | in_vram |
| 2026-12-11 · inkling2-mini-26b-iq4_nl · lmstudio | 27–56 | 8192 | 18536 / 24463 | 2048 | in_vram |
| 2026-12-11 · inkling2-mini-26b-iq4_nl · ollama | 27–56 | 8192 | 18502 / 24463 | 2048 | in_vram |
| 2026-12-11 · gpt-oss-20b-mxfp4 · ik_llama.cpp | 79–103 | 8192 | 13286 / 24463 | 2048 | in_vram |
| 2026-12-11 · gpt-oss-20b-mxfp4 · koboldcpp | 33–57 | 8192 | 13328 / 24463 | 2048 | in_vram |
| 2026-12-11 · gpt-oss-20b-mxfp4 · llama.cpp | 79–103 | 8192 | 12804 / 24463 | 2048 | in_vram |
| 2026-12-11 · gpt-oss-20b-mxfp4 · lmstudio | 79–103 | 8192 | 12748 / 24463 | 2048 | in_vram |
| 2026-12-11 · gpt-oss-20b-mxfp4 · ollama | 79–103 | 8192 | 12860 / 24463 | 2048 | in_vram |
| 2026-12-04 · medgemma2-e4b-q8_0 · koboldcpp | 23–46 | 4096 | 7319 / 24463 | 2048 | not_assessed |
| 2026-12-04 · medgemma2-e4b-q8_0 · lmstudio | 30–53 | 4096 | 6611 / 24463 | 2048 | not_assessed |
| 2026-12-04 · medgemma2-e4b-q8_0 · ollama | 30–53 | 4096 | 6613 / 24463 | 2048 | not_assessed |
| 2026-12-04 · gpt-oss-20b-mxfp4 · koboldcpp | 33–57 | 4096 | 13356 / 24463 | 2048 | in_vram |
| 2026-12-04 · gpt-oss-20b-mxfp4 · lmstudio | 79–103 | 4096 | 12787 / 24463 | 2048 | in_vram |
| 2026-12-04 · gpt-oss-20b-mxfp4 · ollama | 79–103 | 4096 | 12776 / 24463 | 2048 | in_vram |

![Free GPU memory at the sampled job peak across the short prompt ranges listed above.](../../../../../diagrams/results/summary/hardware-fit-raider-windows.png)

## Matched model comparisons

A group changes the model package within one publication on one hardware configuration and runtime. The suite hashes, exact prompts, measured repetitions, scorer code and recorded request settings must match. The package includes its tokenizer and template. Failed jobs and runs with incomplete controls remain in the run history.

No two successful model packages have complete matching controls in these bundles.

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](hardware-fit.json).

For the newest listed job (muse-glimmer15-30b-int4-q4_k-ik_llama.cpp) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261224T025114Z-51c02d1c-fit-hardware-fit-1 --job fit-hardware-fit-1-6f8fcb897e4a
```

<details><summary>Copy the input command for another job</summary>

2026-12-24 · muse-glimmer15-30b-int4-q4_k · koboldcpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261224T025114Z-51c02d1c-fit-hardware-fit-1 --job fit-hardware-fit-1-f115eb42d099
```

2026-12-23 · muse-glimmer15-30b-int4-q4_k · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261223T220454Z-616e7afe-fit-hardware-fit-1 --job fit-hardware-fit-1-32e4c2cc3042
```

2026-12-23 · muse-glimmer15-30b-int4-q4_k · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261223T210531Z-ea5cba67-fit-hardware-fit-1 --job fit-hardware-fit-1-32e4c2cc3042
```

2026-12-23 · muse-glimmer15-30b-int4-q4_k · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1 --job fit-hardware-fit-1-6f8fcb897e4a
```

2026-12-23 · muse-glimmer15-30b-int4-q4_k · koboldcpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1 --job fit-hardware-fit-1-f115eb42d099
```

2026-12-23 · muse-glimmer15-30b-int4-q4_k · llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1 --job fit-hardware-fit-1-f9f4a956ffdf
```

2026-12-23 · muse-glimmer15-30b-int4-q4_k · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1 --job fit-hardware-fit-1-32e4c2cc3042
```

2026-12-23 · muse-glimmer15-30b-int4-q4_k · ollama

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1 --job fit-hardware-fit-1-189564b41591
```

2026-12-18 · qwen38-27b-ud-q4_k_xl · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261218T170743Z-e63d9d1e-fit-hardware-fit-1 --job fit-hardware-fit-1-cb4ffca406cb
```

2026-12-11 · medgemma2-e4b-q8_0 · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1 --job fit-hardware-fit-1-5e9285060553
```

2026-12-11 · medgemma2-e4b-q8_0 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1 --job fit-hardware-fit-1-c80026de3b59
```

2026-12-11 · medgemma2-e4b-q8_0 · llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1 --job fit-hardware-fit-1-5d5dadb89041
```

2026-12-11 · medgemma2-e4b-q8_0 · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1 --job fit-hardware-fit-1-02af95d1512b
```

2026-12-11 · medgemma2-e4b-q8_0 · ollama

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1 --job fit-hardware-fit-1-aa2ebcbf6f59
```

2026-12-11 · qwen38-27b-ud-q4_k_xl · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1 --job fit-hardware-fit-1-d723ddb0e9ec
```

2026-12-11 · qwen38-27b-ud-q4_k_xl · koboldcpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1 --job fit-hardware-fit-1-a3b585952397
```

2026-12-11 · qwen38-27b-ud-q4_k_xl · llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1 --job fit-hardware-fit-1-74d6a5a35395
```

2026-12-11 · qwen38-27b-ud-q4_k_xl · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1 --job fit-hardware-fit-1-cb4ffca406cb
```

2026-12-11 · qwen38-27b-ud-q4_k_xl · ollama

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1 --job fit-hardware-fit-1-77c7656be603
```

2026-12-11 · muse-glimmer-30b-kquant-17gb-q4_k_m · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1 --job fit-hardware-fit-1-456e94b8a39d
```

2026-12-11 · muse-glimmer-30b-kquant-17gb-q4_k_m · koboldcpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1 --job fit-hardware-fit-1-763411199d80
```

2026-12-11 · muse-glimmer-30b-kquant-17gb-q4_k_m · llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1 --job fit-hardware-fit-1-d9b4969e3654
```

2026-12-11 · muse-glimmer-30b-kquant-17gb-q4_k_m · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1 --job fit-hardware-fit-1-0f8a18bcb1c4
```

2026-12-11 · muse-glimmer-30b-kquant-17gb-q4_k_m · ollama

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1 --job fit-hardware-fit-1-60a5c0d1d881
```

2026-12-11 · inkling2-mini-26b-iq4_nl · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1 --job fit-hardware-fit-1-716576a70867
```

2026-12-11 · inkling2-mini-26b-iq4_nl · koboldcpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1 --job fit-hardware-fit-1-96e12a92e072
```

2026-12-11 · inkling2-mini-26b-iq4_nl · llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1 --job fit-hardware-fit-1-6f817fbf363d
```

2026-12-11 · inkling2-mini-26b-iq4_nl · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1 --job fit-hardware-fit-1-8fc3a6dd20fd
```

2026-12-11 · inkling2-mini-26b-iq4_nl · ollama

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1 --job fit-hardware-fit-1-1ea08520e48a
```

2026-12-11 · gpt-oss-20b-mxfp4 · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1 --job fit-hardware-fit-1-3345c6df97a0
```

2026-12-11 · gpt-oss-20b-mxfp4 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1 --job fit-hardware-fit-1-8587148155bf
```

2026-12-11 · gpt-oss-20b-mxfp4 · llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1 --job fit-hardware-fit-1-99ca1901d6f9
```

2026-12-11 · gpt-oss-20b-mxfp4 · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1 --job fit-hardware-fit-1-ac8e9fc2194f
```

2026-12-11 · gpt-oss-20b-mxfp4 · ollama

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1 --job fit-hardware-fit-1-6606b76c7d4d
```

2026-12-11 · measured-models-gguf · projection

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261211T112233Z-8d2b5700-fit-hardware-fit-1 --job fit-hardware-fit-1-9414c2b2e983
```

2026-12-04 · medgemma2-e4b-q8_0 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1 --job fit-hardware-fit-1-c80026de3b59
```

2026-12-04 · medgemma2-e4b-q8_0 · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1 --job fit-hardware-fit-1-02af95d1512b
```

2026-12-04 · medgemma2-e4b-q8_0 · ollama

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1 --job fit-hardware-fit-1-aa2ebcbf6f59
```

2026-12-04 · gpt-oss-20b-mxfp4 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1 --job fit-hardware-fit-1-8587148155bf
```

2026-12-04 · gpt-oss-20b-mxfp4 · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1 --job fit-hardware-fit-1-ac8e9fc2194f
```

2026-12-04 · gpt-oss-20b-mxfp4 · ollama

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1 --job fit-hardware-fit-1-6606b76c7d4d
```

</details>

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Checks passed | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-24 | muse-glimmer15-30b-int4-q4_k · ik_llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 4.53 | 4.51 | 41 | [Report](../../../hardware-fit/campaign-20261224T025114Z-51c02d1c-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261224T025114Z-51c02d1c-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261224T025114Z-51c02d1c-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261224T025114Z-51c02d1c-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261224T025114Z-51c02d1c-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer15-30b-int4-q4_k · koboldcpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.59 | 0.59 | not recorded | [Report](../../../hardware-fit/campaign-20261224T025114Z-51c02d1c-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261224T025114Z-51c02d1c-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261224T025114Z-51c02d1c-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261224T025114Z-51c02d1c-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261224T025114Z-51c02d1c-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer15-30b-int4-q4_k · lmstudio | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 4.73 | 4.71 | not recorded | [Report](../../../hardware-fit/campaign-20261223T220454Z-616e7afe-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261223T220454Z-616e7afe-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261223T220454Z-616e7afe-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261223T220454Z-616e7afe-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261223T220454Z-616e7afe-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer15-30b-int4-q4_k · lmstudio | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 4.75 | 4.72 | not recorded | [Report](../../../hardware-fit/campaign-20261223T210531Z-ea5cba67-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261223T210531Z-ea5cba67-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261223T210531Z-ea5cba67-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261223T210531Z-ea5cba67-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261223T210531Z-ea5cba67-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer15-30b-int4-q4_k · ik_llama.cpp | measured · failed | not recorded | not recorded | unscored | not recorded | not recorded | not recorded | [Report](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer15-30b-int4-q4_k · koboldcpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.59 | 0.59 | not recorded | [Report](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer15-30b-int4-q4_k · llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 4.69 | 4.67 | 41.4 | [Report](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer15-30b-int4-q4_k · lmstudio | measured · failed | not recorded | not recorded | unscored | not recorded | not recorded | not recorded | [Report](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer15-30b-int4-q4_k · ollama | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 4.69 | 4.67 | 41.5 | [Report](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | qwen38-27b-ud-q4_k_xl · lmstudio | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 1.84 | 1.75 | not recorded | [Report](../../../hardware-fit/campaign-20261218T170743Z-e63d9d1e-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261218T170743Z-e63d9d1e-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261218T170743Z-e63d9d1e-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261218T170743Z-e63d9d1e-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261218T170743Z-e63d9d1e-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | medgemma2-e4b-q8_0 · ik_llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 2.53 | 2.49 | 81.9 | [Report](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | medgemma2-e4b-q8_0 · koboldcpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 1.45 | 0.594 | not recorded | [Report](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | medgemma2-e4b-q8_0 · llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.85 | 1.82 | 114 | [Report](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | medgemma2-e4b-q8_0 · lmstudio | measured · failed | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.86 | 1.83 | not recorded | [Report](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | medgemma2-e4b-q8_0 · ollama | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.87 | 1.84 | 114 | [Report](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | qwen38-27b-ud-q4_k_xl · ik_llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 1.92 | 1.84 | 36.6 | [Report](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | qwen38-27b-ud-q4_k_xl · koboldcpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 2.57 | 2.51 | not recorded | [Report](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | qwen38-27b-ud-q4_k_xl · llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 1.81 | 1.73 | 37.2 | [Report](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | qwen38-27b-ud-q4_k_xl · lmstudio | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.796 | 0.758 | not recorded | [Report](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | qwen38-27b-ud-q4_k_xl · ollama | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 1.83 | 1.74 | 37.2 | [Report](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | muse-glimmer-30b-kquant-17gb-q4_k_m · ik_llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 3.42 | 0.0629 | 35.8 | [Report](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | muse-glimmer-30b-kquant-17gb-q4_k_m · koboldcpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.607 | 0.605 | not recorded | [Report](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | muse-glimmer-30b-kquant-17gb-q4_k_m · llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 3.23 | 3.2 | 39.1 | [Report](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | muse-glimmer-30b-kquant-17gb-q4_k_m · lmstudio | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 3.39 | 3.36 | not recorded | [Report](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | muse-glimmer-30b-kquant-17gb-q4_k_m · ollama | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 3.24 | 3.21 | 39.1 | [Report](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | inkling2-mini-26b-iq4_nl · ik_llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 1.02 | 0.999 | 96.1 | [Report](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | inkling2-mini-26b-iq4_nl · koboldcpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 1.17 | 1.16 | not recorded | [Report](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | inkling2-mini-26b-iq4_nl · llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 0.891 | 0.871 | 101 | [Report](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | inkling2-mini-26b-iq4_nl · lmstudio | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 0.899 | 0.878 | not recorded | [Report](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | inkling2-mini-26b-iq4_nl · ollama | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 0.907 | 0.887 | 101 | [Report](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | gpt-oss-20b-mxfp4 · ik_llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 0.428 | 0.418 | 208 | [Report](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | gpt-oss-20b-mxfp4 · koboldcpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.591 | 0.591 | not recorded | [Report](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | gpt-oss-20b-mxfp4 · llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.629 | 0.619 | 196 | [Report](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | gpt-oss-20b-mxfp4 · lmstudio | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 0.623 | 0.617 | not recorded | [Report](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | gpt-oss-20b-mxfp4 · ollama | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.58 | 0.571 | 198 | [Report](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-11 | measured-models-gguf · projection | projection · succeeded | capacity estimates | no model call | unscored | not recorded | not recorded | not recorded | [Report](../../../hardware-fit/campaign-20261211T112233Z-8d2b5700-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261211T112233Z-8d2b5700-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261211T112233Z-8d2b5700-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261211T112233Z-8d2b5700-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261211T112233Z-8d2b5700-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | medgemma2-e4b-q8_0 · koboldcpp | measured · failed | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 1.5 | 0.582 | not recorded | [Report](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | medgemma2-e4b-q8_0 · lmstudio | measured · failed | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.96 | 1.94 | not recorded | [Report](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | medgemma2-e4b-q8_0 · ollama | measured · failed | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.88 | 1.84 | 114 | [Report](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | gpt-oss-20b-mxfp4 · koboldcpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.574 | 0.574 | not recorded | [Report](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | gpt-oss-20b-mxfp4 · lmstudio | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.511 | 0.505 | not recorded | [Report](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | gpt-oss-20b-mxfp4 · ollama | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.424 | 0.419 | 199 | [Report](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
