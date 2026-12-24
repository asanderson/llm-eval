# hardware-fit on raider-wsl

[Setup evidence](../README.md) · [Results index](../../README.md)

## Can the model run here?

| Model and runtime | Job status | Completed | Checks passed | Prompt tokens observed | Time until text appears (median s) | Placement evidence | Source |
|---|---|---:|---:|---:|---:|---|---|
| muse-glimmer15-30b-int4-q4_k · ik_llama.cpp | succeeded | 27/27 | 24/27 | 164–187 | 4.52 | 53 of 53 layers reported on GPU, 721 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261224T020036Z-dd53c25b-fit-hardware-fit-1/README.md) |
| muse-glimmer15-30b-int4-q4_k · KoboldCpp | succeeded | 27/27 | 24/27 | 22–45 | 0.524 | 53 of 53 layers reported on GPU, 721 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261224T020036Z-dd53c25b-fit-hardware-fit-1/README.md) |
| muse-glimmer15-30b-int4-q4_k · LM Studio | succeeded | 27/27 | 24/27 | 164–187 | 4.75 | fit inferred from device memory, layer count unknown | [Report](../../../hardware-fit/campaign-20261223T215353Z-430e9ee6-fit-hardware-fit-1/README.md) |
| muse-glimmer15-30b-int4-q4_k · ik_llama.cpp | failed | not recorded | unscored | not recorded | not recorded | 53 of 53 layers reported on GPU | [Report](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/README.md) |
| muse-glimmer15-30b-int4-q4_k · KoboldCpp | succeeded | 27/27 | 24/27 | 22–45 | 0.524 | 53 of 53 layers reported on GPU, 721 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/README.md) |
| muse-glimmer15-30b-int4-q4_k · llama.cpp | succeeded | 27/27 | 24/27 | 164–187 | 4.68 | 53 of 53 layers reported on GPU, 721 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/README.md) |
| muse-glimmer15-30b-int4-q4_k · LM Studio | failed | not recorded | unscored | not recorded | not recorded | loader failure (model load failed) | [Report](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/README.md) |
| muse-glimmer15-30b-int4-q4_k · Ollama | succeeded | 27/27 | 24/27 | 164–187 | 4.68 | 53 of 53 layers reported on GPU, 721 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/README.md) |
| qwen38-27b-ud-q4_k_xl · ik_llama.cpp | succeeded | 27/27 | 24/27 | 66–88 | 1.93 | 66 of 66 layers reported on GPU, 682 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/README.md) |
| qwen38-27b-ud-q4_k_xl · KoboldCpp | succeeded | 27/27 | 24/27 | 23–45 | 2.83 | 66 of 66 layers reported on GPU, 682 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/README.md) |
| qwen38-27b-ud-q4_k_xl · llama.cpp | succeeded | 27/27 | 24/27 | 66–88 | 1.74 | 66 of 66 layers reported on GPU, 682 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/README.md) |
| qwen38-27b-ud-q4_k_xl · LM Studio | succeeded | 27/27 | 24/27 | 66–88 | 1.78 | fit inferred from device memory, layer count unknown | [Report](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/README.md) |
| qwen38-27b-ud-q4_k_xl · Ollama | succeeded | 27/27 | 24/27 | 66–88 | 1.75 | 66 of 66 layers reported on GPU, 682 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/README.md) |
| medgemma2-e4b-q8_0 · ik_llama.cpp | succeeded | 27/27 | 18/27 | 30–53 | 2.53 | 43 of 43 layers reported on GPU, 3536 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/README.md) |
| medgemma2-e4b-q8_0 · KoboldCpp | succeeded | 27/27 | 6/27 | 23–46 | 0.524 | 43 of 43 layers reported on GPU, 3536 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/README.md) |
| medgemma2-e4b-q8_0 · llama.cpp | succeeded | 27/27 | 18/27 | 30–53 | 1.84 | 43 of 43 layers reported on GPU, 3536 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/README.md) |
| medgemma2-e4b-q8_0 · LM Studio | failed | 27/27 | 18/27 | 30–53 | 1.94 | layer placement unknown | [Report](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/README.md) |
| medgemma2-e4b-q8_0 · Ollama | succeeded | 27/27 | 18/27 | 30–53 | 1.84 | 43 of 43 layers reported on GPU, 3536 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/README.md) |
| muse-glimmer-30b-kquant-17gb-q4_k_m · ik_llama.cpp | succeeded | 27/27 | 0/27 | 68–91 | 0.0526 | 53 of 53 layers reported on GPU, 721 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/README.md) |
| muse-glimmer-30b-kquant-17gb-q4_k_m · KoboldCpp | succeeded | 27/27 | 18/27 | 22–45 | 0.524 | 53 of 53 layers reported on GPU, 721 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/README.md) |
| muse-glimmer-30b-kquant-17gb-q4_k_m · llama.cpp | succeeded | 27/27 | 24/27 | 68–91 | 3.23 | 53 of 53 layers reported on GPU, 721 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/README.md) |
| muse-glimmer-30b-kquant-17gb-q4_k_m · LM Studio | succeeded | 27/27 | 24/27 | 68–91 | 3.24 | fit inferred from device memory, layer count unknown | [Report](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/README.md) |
| muse-glimmer-30b-kquant-17gb-q4_k_m · Ollama | succeeded | 27/27 | 24/27 | 68–91 | 3.22 | 53 of 53 layers reported on GPU, 721 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/README.md) |
| inkling2-mini-26b-iq4_nl · ik_llama.cpp | succeeded | 27/27 | 27/27 | 27–56 | 1.05 | 49 of 49 layers reported on GPU, 469 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/README.md) |
| inkling2-mini-26b-iq4_nl · KoboldCpp | succeeded | 27/27 | 27/27 | 15–44 | 2.21 | 49 of 49 layers reported on GPU, 469 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/README.md) |
| inkling2-mini-26b-iq4_nl · llama.cpp | succeeded | 27/27 | 27/27 | 27–56 | 0.864 | 49 of 49 layers reported on GPU, 469 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/README.md) |
| inkling2-mini-26b-iq4_nl · LM Studio | succeeded | 27/27 | 27/27 | 27–56 | 0.932 | fit inferred from device memory, layer count unknown | [Report](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/README.md) |
| inkling2-mini-26b-iq4_nl · Ollama | succeeded | 27/27 | 27/27 | 27–56 | 0.876 | 49 of 49 layers reported on GPU, 469 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/README.md) |
| gpt-oss-20b-mxfp4 · ik_llama.cpp | succeeded | 27/27 | 21/27 | 79–103 | 0.425 | 25 of 25 layers reported on GPU, 587 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/README.md) |
| gpt-oss-20b-mxfp4 · KoboldCpp | succeeded | 27/27 | 15/27 | 33–57 | 0.524 | 25 of 25 layers reported on GPU, 587 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/README.md) |
| gpt-oss-20b-mxfp4 · llama.cpp | succeeded | 27/27 | 24/27 | 79–103 | 0.572 | 25 of 25 layers reported on GPU, 587 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/README.md) |
| gpt-oss-20b-mxfp4 · LM Studio | succeeded | 27/27 | 24/27 | 79–103 | 0.429 | fit inferred from device memory, layer count unknown | [Report](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/README.md) |
| gpt-oss-20b-mxfp4 · Ollama | succeeded | 27/27 | 21/27 | 79–103 | 0.597 | 25 of 25 layers reported on GPU, 587 MiB of weights in host memory | [Report](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/README.md) |
| inkling2-mini-26b-iq4_nl · LM Studio | succeeded | 27/27 | 27/27 | 27–56 | 1.72 | fit inferred from device memory, layer count unknown | [Report](../../../hardware-fit/campaign-20261124T232244Z-86c68e03-fit-hardware-fit-1/README.md) |
| muse-glimmer-30b-kquant-17gb-q4_k_m · LM Studio | succeeded | 27/27 | 24/27 | 68–91 | 4.13 | fit inferred from device memory, layer count unknown | [Report](../../../hardware-fit/campaign-20261124T232244Z-86c68e03-fit-hardware-fit-1/README.md) |
| inkling2-mini-26b-iq4_nl · Ollama | failed | 0/27 | 0/27 | not recorded | not recorded | failed before any request completed | [Report](../../../hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/README.md) |
| muse-glimmer-30b-kquant-17gb-q4_k_m · Ollama | succeeded | 27/27 | 24/27 | 68–91 | 4.05 | 53 of 53 layers reported on GPU | [Report](../../../hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/README.md) |
| qwen38-27b-ud-q4_k_xl · Ollama | succeeded | 27/27 | 24/27 | 66–88 | 1.87 | 66 of 66 layers reported on GPU | [Report](../../../hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/README.md) |
| inkling2-mini-26b-iq4_nl · KoboldCpp | succeeded | 27/27 | 27/27 | 15–44 | 6.48 | 49 of 49 layers reported on GPU | [Report](../../../hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/README.md) |
| muse-glimmer-30b-kquant-17gb-q4_k_m · KoboldCpp | succeeded | 27/27 | 18/27 | 22–45 | 0.524 | 53 of 53 layers reported on GPU | [Report](../../../hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/README.md) |
| qwen38-27b-ud-q4_k_xl · KoboldCpp | succeeded | 27/27 | 24/27 | 23–45 | 2.96 | 66 of 66 layers reported on GPU | [Report](../../../hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/README.md) |
| qwen38-27b-ud-q4_k_xl · LM Studio | succeeded | 27/27 | 24/27 | 66–88 | 0.886 | fit inferred from device memory, layer count unknown | [Report](../../../hardware-fit/campaign-20261123T120632Z-53d7833d-fit-hardware-fit-1/README.md) |
| qwen38-27b-ud-q4_k_xl · Ollama | succeeded | 27/27 | 24/27 | 66–88 | 1.88 | 66 of 66 layers reported on GPU | [Report](../../../hardware-fit/campaign-20261123T120632Z-53d7833d-fit-hardware-fit-1/README.md) |
| qwen38-27b-ud-q4_k_xl · KoboldCpp | succeeded | 27/27 | 24/27 | 23–45 | 2.78 | 66 of 66 layers reported on GPU | [Report](../../../hardware-fit/campaign-20261123T060454Z-d3e0de27-fit-hardware-fit-1/README.md) |

## Memory at the tested prompts

Device-wide memory includes other processes. The reserve is the minimum free memory the experiment requests. Each peak covers the whole job, across prompt lengths.

| Date / model / runtime | Prompt tokens observed | Context window requested (tokens) | Peak used / total (MiB) | Reserve (MiB) | Fit verdict |
|---|---:|---:|---:|---:|---|
| 2026-12-24 · muse-glimmer15-30b-int4-q4_k · ik_llama.cpp | 164–187 | 8192 | 16731 / 24463 | 2048 | in_vram |
| 2026-12-24 · muse-glimmer15-30b-int4-q4_k · koboldcpp | 22–45 | 8192 | 16471 / 24463 | 2048 | in_vram |
| 2026-12-23 · muse-glimmer15-30b-int4-q4_k · lmstudio | 164–187 | 8192 | 15955 / 24463 | 2048 | in_vram |
| 2026-12-23 · muse-glimmer15-30b-int4-q4_k · ik_llama.cpp | not recorded | 8192 | 16341 / 24463 | 2048 | not_assessed |
| 2026-12-23 · muse-glimmer15-30b-int4-q4_k · koboldcpp | 22–45 | 8192 | 16216 / 24463 | 2048 | in_vram |
| 2026-12-23 · muse-glimmer15-30b-int4-q4_k · llama.cpp | 164–187 | 8192 | 15949 / 24463 | 2048 | in_vram |
| 2026-12-23 · muse-glimmer15-30b-int4-q4_k · lmstudio | not recorded | 8192 | 15925 / 24463 | 2048 | not_assessed |
| 2026-12-23 · muse-glimmer15-30b-int4-q4_k · ollama | 164–187 | 8192 | 16115 / 24463 | 2048 | in_vram |
| 2026-12-19 · qwen38-27b-ud-q4_k_xl · ik_llama.cpp | 66–88 | 8192 | 17350 / 24463 | 2048 | in_vram |
| 2026-12-19 · qwen38-27b-ud-q4_k_xl · koboldcpp | 23–45 | 8192 | 17378 / 24463 | 2048 | in_vram |
| 2026-12-19 · qwen38-27b-ud-q4_k_xl · llama.cpp | 66–88 | 8192 | 16986 / 24463 | 2048 | in_vram |
| 2026-12-19 · qwen38-27b-ud-q4_k_xl · lmstudio | 66–88 | 8192 | 16986 / 24463 | 2048 | in_vram |
| 2026-12-19 · qwen38-27b-ud-q4_k_xl · ollama | 66–88 | 8192 | 17028 / 24463 | 2048 | in_vram |
| 2026-12-19 · medgemma2-e4b-q8_0 · ik_llama.cpp | 30–53 | 8192 | 6437 / 24463 | 2048 | in_vram |
| 2026-12-19 · medgemma2-e4b-q8_0 · koboldcpp | 23–46 | 8192 | 6405 / 24463 | 2048 | in_vram |
| 2026-12-19 · medgemma2-e4b-q8_0 · llama.cpp | 30–53 | 8192 | 5751 / 24463 | 2048 | in_vram |
| 2026-12-19 · medgemma2-e4b-q8_0 · lmstudio | 30–53 | 8192 | 5943 / 24463 | 2048 | not_assessed |
| 2026-12-19 · medgemma2-e4b-q8_0 · ollama | 30–53 | 8192 | 5880 / 24463 | 2048 | in_vram |
| 2026-12-19 · muse-glimmer-30b-kquant-17gb-q4_k_m · ik_llama.cpp | 68–91 | 8192 | 16683 / 24463 | 2048 | in_vram |
| 2026-12-19 · muse-glimmer-30b-kquant-17gb-q4_k_m · koboldcpp | 22–45 | 8192 | 16517 / 24463 | 2048 | in_vram |
| 2026-12-19 · muse-glimmer-30b-kquant-17gb-q4_k_m · llama.cpp | 68–91 | 8192 | 16233 / 24463 | 2048 | in_vram |
| 2026-12-19 · muse-glimmer-30b-kquant-17gb-q4_k_m · lmstudio | 68–91 | 8192 | 16233 / 24463 | 2048 | in_vram |
| 2026-12-19 · muse-glimmer-30b-kquant-17gb-q4_k_m · ollama | 68–91 | 8192 | 16435 / 24463 | 2048 | in_vram |
| 2026-12-19 · inkling2-mini-26b-iq4_nl · ik_llama.cpp | 27–56 | 8192 | 18968 / 24463 | 2048 | in_vram |
| 2026-12-19 · inkling2-mini-26b-iq4_nl · koboldcpp | 15–44 | 8192 | 18532 / 24463 | 2048 | in_vram |
| 2026-12-19 · inkling2-mini-26b-iq4_nl · llama.cpp | 27–56 | 8192 | 17702 / 24463 | 2048 | in_vram |
| 2026-12-19 · inkling2-mini-26b-iq4_nl · lmstudio | 27–56 | 8192 | 17894 / 24463 | 2048 | in_vram |
| 2026-12-19 · inkling2-mini-26b-iq4_nl · ollama | 27–56 | 8192 | 17646 / 24463 | 2048 | in_vram |
| 2026-12-19 · gpt-oss-20b-mxfp4 · ik_llama.cpp | 79–103 | 8192 | 12430 / 24463 | 2048 | in_vram |
| 2026-12-19 · gpt-oss-20b-mxfp4 · koboldcpp | 33–57 | 8192 | 12472 / 24463 | 2048 | in_vram |
| 2026-12-19 · gpt-oss-20b-mxfp4 · llama.cpp | 79–103 | 8192 | 11948 / 24463 | 2048 | in_vram |
| 2026-12-19 · gpt-oss-20b-mxfp4 · lmstudio | 79–103 | 8192 | 12140 / 24463 | 2048 | in_vram |
| 2026-12-19 · gpt-oss-20b-mxfp4 · ollama | 79–103 | 8192 | 12004 / 24463 | 2048 | in_vram |
| 2026-11-24 · inkling2-mini-26b-iq4_nl · lmstudio | 27–56 | 8192 | 20020 / 24463 | 2048 | in_vram |
| 2026-11-24 · muse-glimmer-30b-kquant-17gb-q4_k_m · lmstudio | 68–91 | 8192 | 17532 / 24463 | 2048 | in_vram |
| 2026-11-24 · inkling2-mini-26b-iq4_nl · ollama | not recorded | 8192 | 2126 / 24463 | 2048 | not_in_vram |
| 2026-11-24 · muse-glimmer-30b-kquant-17gb-q4_k_m · ollama | 68–91 | 8192 | 17745 / 24463 | 2048 | in_vram |
| 2026-11-24 · qwen38-27b-ud-q4_k_xl · ollama | 66–88 | 8192 | 18446 / 24463 | 2048 | in_vram |
| 2026-11-24 · inkling2-mini-26b-iq4_nl · koboldcpp | 15–44 | 8192 | 19894 / 24463 | 2048 | in_vram |
| 2026-11-24 · muse-glimmer-30b-kquant-17gb-q4_k_m · koboldcpp | 22–45 | 8192 | 17620 / 24463 | 2048 | in_vram |
| 2026-11-24 · qwen38-27b-ud-q4_k_xl · koboldcpp | 23–45 | 8192 | 18849 / 24463 | 2048 | in_vram |
| 2026-11-23 · qwen38-27b-ud-q4_k_xl · lmstudio | 66–88 | 8192 | 19390 / 24463 | 2048 | in_vram |
| 2026-11-23 · qwen38-27b-ud-q4_k_xl · ollama | 66–88 | 8192 | 18390 / 24463 | 2048 | in_vram |
| 2026-11-23 · qwen38-27b-ud-q4_k_xl · koboldcpp | 23–45 | 8192 | 19071 / 24463 | 2048 | in_vram |

![Free GPU memory at the sampled job peak across the short prompt ranges listed above.](../../../../../diagrams/results/summary/hardware-fit-raider-wsl.png)

## Matched model comparisons

A group changes the model package within one publication on one hardware configuration and runtime. The suite hashes, exact prompts, measured repetitions, scorer code and recorded request settings must match. The package includes its tokenizer and template. Failed jobs and runs with incomplete controls remain in the run history.

Times are descriptive. Host paging, model-specific defaults, cache reuse and independent sessions can be unobserved. Each row shows this run’s observed median among completed requests. Repeated prompts on one host do not establish uncertainty across machines or general model quality. The downloadable manifest contains each full comparison key and its inputs.

### koboldcpp · 2026-11-24 · 2ab74f59c1bb

Fixed workload and settings include 9 tasks × 3 measured attempts, protocol openai, mode measured and hardware raider-wsl. Backend version: 1.125.1. Comparison question: smoke checks for model packages under the same recorded resource budget.

| Model package | Completed | Checks passed | Wall time (median s) | Time until text appears (median s) | Backend decode (median tok/s) |
|---|---:|---:|---:|---:|---:|
| inkling2-mini-26b-iq4_nl | 27/27 | 27/27 | 6.64 | 6.48 | not recorded |
| muse-glimmer-30b-kquant-17gb-q4_k_m | 27/27 | 18/27 | 0.524 | 0.524 | not recorded |

Paired wall-time differences use inkling2-mini-26b-iq4_nl as the alphabetically first reference. For each identical prompt, subtract the reference median from the other model’s median. The range spans the observed prompts. Negative values mean a shorter wait.

| Model package | Paired prompts | Median difference (s) | Observed range (s) |
|---|---:|---:|---:|
| muse-glimmer-30b-kquant-17gb-q4_k_m | 9 | -6.14 | -12–-3.61 |

### lmstudio · 2026-11-24 · ffa32eb897ed

Fixed workload and settings include 9 tasks × 3 measured attempts, protocol openai, mode measured and hardware raider-wsl. Backend version: 0.4.28+2. Comparison question: smoke checks for model packages under the same recorded resource budget.

| Model package | Completed | Checks passed | Wall time (median s) | Time until text appears (median s) | Backend decode (median tok/s) |
|---|---:|---:|---:|---:|---:|
| inkling2-mini-26b-iq4_nl | 27/27 | 27/27 | 1.75 | 1.72 | not recorded |
| muse-glimmer-30b-kquant-17gb-q4_k_m | 27/27 | 24/27 | 4.16 | 4.13 | not recorded |

Paired wall-time differences use inkling2-mini-26b-iq4_nl as the alphabetically first reference. For each identical prompt, subtract the reference median from the other model’s median. The range spans the observed prompts. Negative values mean a shorter wait.

| Model package | Paired prompts | Median difference (s) | Observed range (s) |
|---|---:|---:|---:|
| muse-glimmer-30b-kquant-17gb-q4_k_m | 9 | 2.17 | -0.514–4.8 |

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](hardware-fit.json).

For the newest listed job (muse-glimmer15-30b-int4-q4_k-ik_llama.cpp) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261224T020036Z-dd53c25b-fit-hardware-fit-1 --job fit-hardware-fit-1-ca48cb2719df
```

<details><summary>Copy the input command for another job</summary>

2026-12-24 · muse-glimmer15-30b-int4-q4_k · koboldcpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261224T020036Z-dd53c25b-fit-hardware-fit-1 --job fit-hardware-fit-1-1254c5f744c8
```

2026-12-23 · muse-glimmer15-30b-int4-q4_k · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261223T215353Z-430e9ee6-fit-hardware-fit-1 --job fit-hardware-fit-1-5ad417066824
```

2026-12-23 · muse-glimmer15-30b-int4-q4_k · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1 --job fit-hardware-fit-1-ca48cb2719df
```

2026-12-23 · muse-glimmer15-30b-int4-q4_k · koboldcpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1 --job fit-hardware-fit-1-1254c5f744c8
```

2026-12-23 · muse-glimmer15-30b-int4-q4_k · llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1 --job fit-hardware-fit-1-d97b7edc2d4e
```

2026-12-23 · muse-glimmer15-30b-int4-q4_k · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1 --job fit-hardware-fit-1-5ad417066824
```

2026-12-23 · muse-glimmer15-30b-int4-q4_k · ollama

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1 --job fit-hardware-fit-1-7b271d474d73
```

2026-12-19 · qwen38-27b-ud-q4_k_xl · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1 --job fit-hardware-fit-1-79dc22135c9a
```

2026-12-19 · qwen38-27b-ud-q4_k_xl · koboldcpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1 --job fit-hardware-fit-1-1479e5e031a5
```

2026-12-19 · qwen38-27b-ud-q4_k_xl · llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1 --job fit-hardware-fit-1-5ea333ad532f
```

2026-12-19 · qwen38-27b-ud-q4_k_xl · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1 --job fit-hardware-fit-1-4b1c74ff0cbf
```

2026-12-19 · qwen38-27b-ud-q4_k_xl · ollama

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1 --job fit-hardware-fit-1-aca7cd52ca80
```

2026-12-19 · measured-models-gguf · projection

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T012640Z-d0b3bb73-fit-hardware-fit-1 --job fit-hardware-fit-1-350a43aad20a
```

2026-12-19 · medgemma2-e4b-q8_0 · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1 --job fit-hardware-fit-1-d1ee1ce92b30
```

2026-12-19 · medgemma2-e4b-q8_0 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1 --job fit-hardware-fit-1-c7166de1815b
```

2026-12-19 · medgemma2-e4b-q8_0 · llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1 --job fit-hardware-fit-1-d186601e6199
```

2026-12-19 · medgemma2-e4b-q8_0 · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1 --job fit-hardware-fit-1-2c33b495da46
```

2026-12-19 · medgemma2-e4b-q8_0 · ollama

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1 --job fit-hardware-fit-1-159dbfc2483d
```

2026-12-19 · muse-glimmer-30b-kquant-17gb-q4_k_m · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1 --job fit-hardware-fit-1-24831d216f41
```

2026-12-19 · muse-glimmer-30b-kquant-17gb-q4_k_m · koboldcpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1 --job fit-hardware-fit-1-2672aee4239f
```

2026-12-19 · muse-glimmer-30b-kquant-17gb-q4_k_m · llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1 --job fit-hardware-fit-1-52d9f78aefcf
```

2026-12-19 · muse-glimmer-30b-kquant-17gb-q4_k_m · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1 --job fit-hardware-fit-1-54cda96c277e
```

2026-12-19 · muse-glimmer-30b-kquant-17gb-q4_k_m · ollama

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1 --job fit-hardware-fit-1-82d35f1d737c
```

2026-12-19 · inkling2-mini-26b-iq4_nl · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1 --job fit-hardware-fit-1-318acd781fd5
```

2026-12-19 · inkling2-mini-26b-iq4_nl · koboldcpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1 --job fit-hardware-fit-1-681665f3272a
```

2026-12-19 · inkling2-mini-26b-iq4_nl · llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1 --job fit-hardware-fit-1-51736f1166e4
```

2026-12-19 · inkling2-mini-26b-iq4_nl · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1 --job fit-hardware-fit-1-971aedbccee6
```

2026-12-19 · inkling2-mini-26b-iq4_nl · ollama

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1 --job fit-hardware-fit-1-9aa57a544a52
```

2026-12-19 · gpt-oss-20b-mxfp4 · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1 --job fit-hardware-fit-1-d3f8621ba6bc
```

2026-12-19 · gpt-oss-20b-mxfp4 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1 --job fit-hardware-fit-1-8d3998010a01
```

2026-12-19 · gpt-oss-20b-mxfp4 · llama.cpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1 --job fit-hardware-fit-1-eb8662ffe977
```

2026-12-19 · gpt-oss-20b-mxfp4 · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1 --job fit-hardware-fit-1-2fcee12b45e1
```

2026-12-19 · gpt-oss-20b-mxfp4 · ollama

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1 --job fit-hardware-fit-1-979123e9e3ee
```

2026-11-24 · inkling2-mini-26b-iq4_nl · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261124T232244Z-86c68e03-fit-hardware-fit-1 --job fit-hardware-fit-1-971aedbccee6
```

2026-11-24 · muse-glimmer-30b-kquant-17gb-q4_k_m · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261124T232244Z-86c68e03-fit-hardware-fit-1 --job fit-hardware-fit-1-54cda96c277e
```

2026-11-24 · inkling2-mini-26b-iq4_nl · ollama

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1 --job fit-hardware-fit-1-9aa57a544a52
```

2026-11-24 · muse-glimmer-30b-kquant-17gb-q4_k_m · ollama

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1 --job fit-hardware-fit-1-82d35f1d737c
```

2026-11-24 · qwen38-27b-ud-q4_k_xl · ollama

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1 --job fit-hardware-fit-1-aca7cd52ca80
```

2026-11-24 · inkling2-mini-26b-iq4_nl · koboldcpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1 --job fit-hardware-fit-1-681665f3272a
```

2026-11-24 · muse-glimmer-30b-kquant-17gb-q4_k_m · koboldcpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1 --job fit-hardware-fit-1-2672aee4239f
```

2026-11-24 · qwen38-27b-ud-q4_k_xl · koboldcpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1 --job fit-hardware-fit-1-1479e5e031a5
```

2026-11-23 · qwen38-27b-ud-q4_k_xl · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261123T120632Z-53d7833d-fit-hardware-fit-1 --job fit-hardware-fit-1-4b1c74ff0cbf
```

2026-11-23 · qwen38-27b-ud-q4_k_xl · ollama

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261123T120632Z-53d7833d-fit-hardware-fit-1 --job fit-hardware-fit-1-aca7cd52ca80
```

2026-11-23 · qwen38-27b-ud-q4_k_xl · koboldcpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261123T060454Z-d3e0de27-fit-hardware-fit-1 --job fit-hardware-fit-1-1479e5e031a5
```

2026-11-23 · measured-models-gguf · projection

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261123T060120Z-252fece8-fit-hardware-fit-1 --job fit-hardware-fit-1-350a43aad20a
```

2026-11-23 · measured-models-gguf-as-found · projection

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261123T060120Z-252fece8-fit-hardware-fit-1 --job fit-hardware-fit-1-f008c633e429
```

</details>

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Checks passed | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-24 | muse-glimmer15-30b-int4-q4_k · ik_llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 4.54 | 4.52 | 40.8 | [Report](../../../hardware-fit/campaign-20261224T020036Z-dd53c25b-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261224T020036Z-dd53c25b-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261224T020036Z-dd53c25b-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261224T020036Z-dd53c25b-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261224T020036Z-dd53c25b-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer15-30b-int4-q4_k · koboldcpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.524 | 0.524 | not recorded | [Report](../../../hardware-fit/campaign-20261224T020036Z-dd53c25b-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261224T020036Z-dd53c25b-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261224T020036Z-dd53c25b-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261224T020036Z-dd53c25b-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261224T020036Z-dd53c25b-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer15-30b-int4-q4_k · lmstudio | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 4.78 | 4.75 | not recorded | [Report](../../../hardware-fit/campaign-20261223T215353Z-430e9ee6-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261223T215353Z-430e9ee6-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261223T215353Z-430e9ee6-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261223T215353Z-430e9ee6-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261223T215353Z-430e9ee6-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer15-30b-int4-q4_k · ik_llama.cpp | measured · failed | not recorded | not recorded | unscored | not recorded | not recorded | not recorded | [Report](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer15-30b-int4-q4_k · koboldcpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.524 | 0.524 | not recorded | [Report](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer15-30b-int4-q4_k · llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 4.71 | 4.68 | 41.2 | [Report](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer15-30b-int4-q4_k · lmstudio | measured · failed | not recorded | not recorded | unscored | not recorded | not recorded | not recorded | [Report](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer15-30b-int4-q4_k · ollama | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 4.7 | 4.68 | 41.3 | [Report](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261223T202910Z-2999c451-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | qwen38-27b-ud-q4_k_xl · ik_llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 1.97 | 1.93 | 35.4 | [Report](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | qwen38-27b-ud-q4_k_xl · koboldcpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 2.89 | 2.83 | not recorded | [Report](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | qwen38-27b-ud-q4_k_xl · llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 1.83 | 1.74 | 36.9 | [Report](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | qwen38-27b-ud-q4_k_xl · lmstudio | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 1.87 | 1.78 | not recorded | [Report](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | qwen38-27b-ud-q4_k_xl · ollama | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 1.83 | 1.75 | 36.9 | [Report](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | measured-models-gguf · projection | projection · succeeded | capacity estimates | no model call | unscored | not recorded | not recorded | not recorded | [Report](../../../hardware-fit/campaign-20261219T012640Z-d0b3bb73-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T012640Z-d0b3bb73-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T012640Z-d0b3bb73-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T012640Z-d0b3bb73-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T012640Z-d0b3bb73-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | medgemma2-e4b-q8_0 · ik_llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 2.57 | 2.53 | 80.6 | [Report](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | medgemma2-e4b-q8_0 · koboldcpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 1.95 | 0.524 | not recorded | [Report](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | medgemma2-e4b-q8_0 · llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.86 | 1.84 | 113 | [Report](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | medgemma2-e4b-q8_0 · lmstudio | measured · failed | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.97 | 1.94 | not recorded | [Report](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | medgemma2-e4b-q8_0 · ollama | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.88 | 1.84 | 113 | [Report](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b-kquant-17gb-q4_k_m · ik_llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 3.52 | 0.0526 | 35.5 | [Report](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b-kquant-17gb-q4_k_m · koboldcpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.524 | 0.524 | not recorded | [Report](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b-kquant-17gb-q4_k_m · llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 3.25 | 3.23 | 38.7 | [Report](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b-kquant-17gb-q4_k_m · lmstudio | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 3.27 | 3.24 | not recorded | [Report](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b-kquant-17gb-q4_k_m · ollama | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 3.25 | 3.22 | 38.8 | [Report](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | inkling2-mini-26b-iq4_nl · ik_llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 1.07 | 1.05 | 89.1 | [Report](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | inkling2-mini-26b-iq4_nl · koboldcpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 2.26 | 2.21 | not recorded | [Report](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | inkling2-mini-26b-iq4_nl · llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 0.884 | 0.864 | 100 | [Report](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | inkling2-mini-26b-iq4_nl · lmstudio | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 0.955 | 0.932 | not recorded | [Report](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | inkling2-mini-26b-iq4_nl · ollama | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 0.896 | 0.876 | 99.2 | [Report](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gpt-oss-20b-mxfp4 · ik_llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 0.43 | 0.425 | 204 | [Report](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gpt-oss-20b-mxfp4 · koboldcpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.525 | 0.524 | not recorded | [Report](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gpt-oss-20b-mxfp4 · llama.cpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.577 | 0.572 | 197 | [Report](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gpt-oss-20b-mxfp4 · lmstudio | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.439 | 0.429 | not recorded | [Report](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gpt-oss-20b-mxfp4 · ollama | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 0.612 | 0.597 | 195 | [Report](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-11-24 | inkling2-mini-26b-iq4_nl · lmstudio | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 1.75 | 1.72 | not recorded | [Report](../../../hardware-fit/campaign-20261124T232244Z-86c68e03-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261124T232244Z-86c68e03-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261124T232244Z-86c68e03-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261124T232244Z-86c68e03-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261124T232244Z-86c68e03-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-11-24 | muse-glimmer-30b-kquant-17gb-q4_k_m · lmstudio | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 4.16 | 4.13 | not recorded | [Report](../../../hardware-fit/campaign-20261124T232244Z-86c68e03-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261124T232244Z-86c68e03-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261124T232244Z-86c68e03-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261124T232244Z-86c68e03-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261124T232244Z-86c68e03-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-11-24 | inkling2-mini-26b-iq4_nl · ollama | measured · failed (9 failed warmups) | 9 tasks × 3 measured attempts | 0/27 | 0/27 | not recorded | not recorded | not recorded | [Report](../../../hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-11-24 | muse-glimmer-30b-kquant-17gb-q4_k_m · ollama | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 4.07 | 4.05 | 37.9 | [Report](../../../hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-11-24 | qwen38-27b-ud-q4_k_xl · ollama | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 1.97 | 1.87 | 35.8 | [Report](../../../hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-11-24 | inkling2-mini-26b-iq4_nl · koboldcpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 6.64 | 6.48 | not recorded | [Report](../../../hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-11-24 | muse-glimmer-30b-kquant-17gb-q4_k_m · koboldcpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.524 | 0.524 | not recorded | [Report](../../../hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-11-24 | qwen38-27b-ud-q4_k_xl · koboldcpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 3.04 | 2.96 | not recorded | [Report](../../../hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-11-23 | qwen38-27b-ud-q4_k_xl · lmstudio | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.886 | 0.886 | not recorded | [Report](../../../hardware-fit/campaign-20261123T120632Z-53d7833d-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261123T120632Z-53d7833d-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261123T120632Z-53d7833d-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261123T120632Z-53d7833d-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261123T120632Z-53d7833d-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-11-23 | qwen38-27b-ud-q4_k_xl · ollama | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 1.97 | 1.88 | 35.5 | [Report](../../../hardware-fit/campaign-20261123T120632Z-53d7833d-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261123T120632Z-53d7833d-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261123T120632Z-53d7833d-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261123T120632Z-53d7833d-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261123T120632Z-53d7833d-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-11-23 | qwen38-27b-ud-q4_k_xl · koboldcpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 2.83 | 2.78 | not recorded | [Report](../../../hardware-fit/campaign-20261123T060454Z-d3e0de27-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261123T060454Z-d3e0de27-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261123T060454Z-d3e0de27-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261123T060454Z-d3e0de27-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261123T060454Z-d3e0de27-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-11-23 | measured-models-gguf · projection | projection · succeeded | capacity estimates | no model call | unscored | not recorded | not recorded | not recorded | [Report](../../../hardware-fit/campaign-20261123T060120Z-252fece8-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261123T060120Z-252fece8-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261123T060120Z-252fece8-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261123T060120Z-252fece8-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261123T060120Z-252fece8-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-11-23 | measured-models-gguf-as-found · projection | projection · succeeded | capacity estimates | no model call | unscored | not recorded | not recorded | not recorded | [Report](../../../hardware-fit/campaign-20261123T060120Z-252fece8-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261123T060120Z-252fece8-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261123T060120Z-252fece8-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261123T060120Z-252fece8-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261123T060120Z-252fece8-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
