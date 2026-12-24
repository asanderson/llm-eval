# categorization on raider-windows

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-24 · muse-glimmer-1.5-30b-effort-low on ik_llama.cpp. 8 tasks × 3 measured attempts. 24/24 measured requests completed. correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00%.

[Report](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-1/resolved-config.json) · [CSV](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-1/raw/measurements.jsonl.gz)

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](categorization.json).

For the newest listed job (ik_llama.cpp-muse-glimmer-1.5-30b-effort-low) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-1 --job categorization-categorization-1-d8ffb4ccd327
```

<details><summary>Copy the input command for another job</summary>

2026-12-24 · muse-glimmer-1.5-30b-effort-low · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-2 --job categorization-categorization-2-d8ffb4ccd327
```

2026-12-24 · muse-glimmer-1.5-30b-effort-low-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-1 --job categorization-categorization-1-072849b12bc2
```

2026-12-24 · muse-glimmer-1.5-30b-effort-low-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-2 --job categorization-categorization-2-072849b12bc2
```

2026-12-24 · muse-glimmer-1.5-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-1 --job categorization-categorization-1-e77f71fb82f9
```

2026-12-24 · muse-glimmer-1.5-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-2 --job categorization-categorization-2-e77f71fb82f9
```

2026-12-24 · muse-glimmer-1.5-30b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-1 --job categorization-categorization-1-297b02e11b97
```

2026-12-24 · muse-glimmer-1.5-30b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-2 --job categorization-categorization-2-297b02e11b97
```

2026-12-24 · muse-glimmer-1.5-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-1 --job categorization-categorization-1-7a8fcb170e70
```

2026-12-24 · muse-glimmer-1.5-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-2 --job categorization-categorization-2-7a8fcb170e70
```

2026-12-24 · muse-glimmer-1.5-30b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-1 --job categorization-categorization-1-2c0876a4b88e
```

2026-12-24 · muse-glimmer-1.5-30b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-2 --job categorization-categorization-2-2c0876a4b88e
```

2026-12-23 · muse-glimmer-1.5-30b-effort-low · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-1 --job categorization-categorization-1-52549a0b2e13
```

2026-12-23 · muse-glimmer-1.5-30b-effort-low · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-2 --job categorization-categorization-2-52549a0b2e13
```

2026-12-23 · muse-glimmer-1.5-30b-effort-low-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-1 --job categorization-categorization-1-f4d2f6cb0cf4
```

2026-12-23 · muse-glimmer-1.5-30b-effort-low-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-2 --job categorization-categorization-2-f4d2f6cb0cf4
```

2026-12-23 · muse-glimmer-1.5-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-1 --job categorization-categorization-1-9e50038ed4e6
```

2026-12-23 · muse-glimmer-1.5-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-2 --job categorization-categorization-2-9e50038ed4e6
```

2026-12-23 · muse-glimmer-1.5-30b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-1 --job categorization-categorization-1-052d814d19d2
```

2026-12-23 · muse-glimmer-1.5-30b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-2 --job categorization-categorization-2-052d814d19d2
```

2026-12-23 · muse-glimmer-1.5-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-1 --job categorization-categorization-1-e77f71fb82f9
```

2026-12-23 · muse-glimmer-1.5-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-2 --job categorization-categorization-2-e77f71fb82f9
```

2026-12-23 · muse-glimmer-1.5-30b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-1 --job categorization-categorization-1-297b02e11b97
```

2026-12-23 · muse-glimmer-1.5-30b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-2 --job categorization-categorization-2-297b02e11b97
```

2026-12-23 · muse-glimmer-1.5-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-1 --job categorization-categorization-1-9c35f2ab7c93
```

2026-12-23 · muse-glimmer-1.5-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-2 --job categorization-categorization-2-9c35f2ab7c93
```

2026-12-23 · muse-glimmer-1.5-30b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-1 --job categorization-categorization-1-dff14af6484f
```

2026-12-23 · muse-glimmer-1.5-30b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-2 --job categorization-categorization-2-dff14af6484f
```

2026-12-23 · muse-glimmer-1.5-30b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-1 --job categorization-categorization-1-f11468746dab
```

2026-12-23 · muse-glimmer-1.5-30b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-2 --job categorization-categorization-2-f11468746dab
```

2026-12-23 · muse-glimmer-1.5-30b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-1 --job categorization-categorization-1-1f40a44f9214
```

2026-12-23 · muse-glimmer-1.5-30b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-2 --job categorization-categorization-2-1f40a44f9214
```

2026-12-23 · medgemma2-e4b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-1 --job categorization-categorization-1-119c1c22667c
```

2026-12-23 · medgemma2-e4b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-2 --job categorization-categorization-2-119c1c22667c
```

2026-12-23 · medgemma2-e4b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-1 --job categorization-categorization-1-586789f13094
```

2026-12-23 · medgemma2-e4b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-2 --job categorization-categorization-2-586789f13094
```

2026-12-23 · medgemma2-e4b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-1 --job categorization-categorization-1-e83a72b645ea
```

2026-12-23 · medgemma2-e4b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-2 --job categorization-categorization-2-e83a72b645ea
```

2026-12-23 · medgemma2-e4b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-1 --job categorization-categorization-1-9a5cd540d01d
```

2026-12-23 · medgemma2-e4b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-2 --job categorization-categorization-2-9a5cd540d01d
```

2026-12-23 · deepseek-r1-32b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-1 --job categorization-categorization-1-0a575383f1d6
```

2026-12-23 · deepseek-r1-32b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-2 --job categorization-categorization-2-0a575383f1d6
```

2026-12-23 · deepseek-r1-32b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-1 --job categorization-categorization-1-a350dc16f039
```

2026-12-23 · deepseek-r1-32b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-2 --job categorization-categorization-2-a350dc16f039
```

2026-12-23 · deepseek-r1-32b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-1 --job categorization-categorization-1-624de4576133
```

2026-12-23 · deepseek-r1-32b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-2 --job categorization-categorization-2-624de4576133
```

2026-12-23 · deepseek-r1-32b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-1 --job categorization-categorization-1-92951d46e62d
```

2026-12-23 · deepseek-r1-32b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-2 --job categorization-categorization-2-92951d46e62d
```

2026-12-23 · gemma4-26b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T141412Z-52039138-categorization-categorization-1 --job categorization-categorization-1-1144be884187
```

2026-12-23 · gemma4-26b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T141412Z-52039138-categorization-categorization-2 --job categorization-categorization-2-1144be884187
```

2026-12-23 · gemma4-26b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T141412Z-52039138-categorization-categorization-1 --job categorization-categorization-1-62c0bc580ff9
```

2026-12-23 · gemma4-26b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T141412Z-52039138-categorization-categorization-2 --job categorization-categorization-2-62c0bc580ff9
```

2026-12-23 · gemma4-26b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-1 --job categorization-categorization-1-bd335a81afe9
```

2026-12-23 · gemma4-26b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-2 --job categorization-categorization-2-bd335a81afe9
```

2026-12-23 · gemma4-26b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-1 --job categorization-categorization-1-afc86268854b
```

2026-12-23 · gemma4-26b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-2 --job categorization-categorization-2-afc86268854b
```

2026-12-23 · medgemma2-26b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-1 --job categorization-categorization-1-3fb5a6e10953
```

2026-12-23 · medgemma2-26b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-2 --job categorization-categorization-2-3fb5a6e10953
```

2026-12-23 · medgemma2-26b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-1 --job categorization-categorization-1-b52d7d976886
```

2026-12-23 · medgemma2-26b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-2 --job categorization-categorization-2-b52d7d976886
```

2026-12-23 · medgemma2-26b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-1 --job categorization-categorization-1-b53a9362a79f
```

2026-12-23 · medgemma2-26b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-2 --job categorization-categorization-2-b53a9362a79f
```

2026-12-23 · medgemma2-26b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-1 --job categorization-categorization-1-2b0fb4db55c7
```

2026-12-23 · medgemma2-26b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-2 --job categorization-categorization-2-2b0fb4db55c7
```

2026-12-23 · qwen3.8-27b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-1 --job categorization-categorization-1-9cb48c53a6c2
```

2026-12-23 · qwen3.8-27b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-2 --job categorization-categorization-2-9cb48c53a6c2
```

2026-12-23 · qwen3.8-27b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-1 --job categorization-categorization-1-733da82e0de1
```

2026-12-23 · qwen3.8-27b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-2 --job categorization-categorization-2-733da82e0de1
```

2026-12-23 · qwen3.8-27b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-1 --job categorization-categorization-1-a5fa4745686c
```

2026-12-23 · qwen3.8-27b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-2 --job categorization-categorization-2-a5fa4745686c
```

2026-12-23 · qwen3.8-27b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-1 --job categorization-categorization-1-eac3565c539d
```

2026-12-23 · qwen3.8-27b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-2 --job categorization-categorization-2-eac3565c539d
```

2026-12-23 · gemma3-27b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-1 --job categorization-categorization-1-d2f99c9c5a13
```

2026-12-23 · gemma3-27b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-2 --job categorization-categorization-2-d2f99c9c5a13
```

2026-12-23 · gemma3-27b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-1 --job categorization-categorization-1-775b42df101f
```

2026-12-23 · gemma3-27b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-2 --job categorization-categorization-2-775b42df101f
```

2026-12-23 · gemma3-27b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-1 --job categorization-categorization-1-955779ee52fb
```

2026-12-23 · gemma3-27b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-2 --job categorization-categorization-2-955779ee52fb
```

2026-12-23 · gemma3-27b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-1 --job categorization-categorization-1-03eb25bc78f6
```

2026-12-23 · gemma3-27b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-2 --job categorization-categorization-2-03eb25bc78f6
```

2026-12-23 · mistral-small3.1-24b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-1 --job categorization-categorization-1-b25d303c6ab6
```

2026-12-23 · mistral-small3.1-24b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-2 --job categorization-categorization-2-b25d303c6ab6
```

2026-12-23 · mistral-small3.1-24b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-1 --job categorization-categorization-1-93f5b8134089
```

2026-12-23 · mistral-small3.1-24b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-2 --job categorization-categorization-2-93f5b8134089
```

2026-12-23 · mistral-small3.1-24b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-1 --job categorization-categorization-1-1534a1a3804b
```

2026-12-23 · mistral-small3.1-24b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-2 --job categorization-categorization-2-1534a1a3804b
```

2026-12-23 · mistral-small3.1-24b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-1 --job categorization-categorization-1-199efcf8b46a
```

2026-12-23 · mistral-small3.1-24b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-2 --job categorization-categorization-2-199efcf8b46a
```

2026-12-20 · gpt-oss-safeguard-20b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-1 --job categorization-categorization-1-2083552529c5
```

2026-12-20 · gpt-oss-safeguard-20b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-2 --job categorization-categorization-2-2083552529c5
```

2026-12-20 · gpt-oss-safeguard-20b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-1 --job categorization-categorization-1-20a5c9fbe9fa
```

2026-12-20 · gpt-oss-safeguard-20b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-2 --job categorization-categorization-2-20a5c9fbe9fa
```

2026-12-20 · gpt-oss-safeguard-20b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-1 --job categorization-categorization-1-d95818af4743
```

2026-12-20 · gpt-oss-safeguard-20b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-2 --job categorization-categorization-2-d95818af4743
```

2026-12-20 · gpt-oss-safeguard-20b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-1 --job categorization-categorization-1-7ce82146913c
```

2026-12-20 · gpt-oss-safeguard-20b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-2 --job categorization-categorization-2-7ce82146913c
```

2026-12-20 · laguna-xs-2.1-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-1 --job categorization-categorization-1-b15b0dc41080
```

2026-12-20 · laguna-xs-2.1-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-2 --job categorization-categorization-2-b15b0dc41080
```

2026-12-20 · laguna-xs-2.1-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-1 --job categorization-categorization-1-8ca1e9ad4cc2
```

2026-12-20 · laguna-xs-2.1-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-2 --job categorization-categorization-2-8ca1e9ad4cc2
```

2026-12-20 · laguna-xs-2.1-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-1 --job categorization-categorization-1-e4fd811b5f36
```

2026-12-20 · laguna-xs-2.1-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-2 --job categorization-categorization-2-e4fd811b5f36
```

2026-12-20 · laguna-xs-2.1-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-1 --job categorization-categorization-1-7fdef5390e3f
```

2026-12-20 · laguna-xs-2.1-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-2 --job categorization-categorization-2-7fdef5390e3f
```

2026-12-20 · phi4-reasoning-plus · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-1 --job categorization-categorization-1-e42661bbd65c
```

2026-12-20 · phi4-reasoning-plus · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-2 --job categorization-categorization-2-e42661bbd65c
```

2026-12-20 · phi4-reasoning-plus-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-1 --job categorization-categorization-1-ad293e09e500
```

2026-12-20 · phi4-reasoning-plus-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-2 --job categorization-categorization-2-ad293e09e500
```

2026-12-20 · phi4-reasoning-plus · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-1 --job categorization-categorization-1-8e356f69c832
```

2026-12-20 · phi4-reasoning-plus · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-2 --job categorization-categorization-2-8e356f69c832
```

2026-12-20 · phi4-reasoning-plus-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-1 --job categorization-categorization-1-a98ccfd2bf90
```

2026-12-20 · phi4-reasoning-plus-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-2 --job categorization-categorization-2-a98ccfd2bf90
```

2026-12-20 · medgemma2-e4b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-1 --job categorization-categorization-1-119c1c22667c
```

2026-12-20 · medgemma2-e4b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-2 --job categorization-categorization-2-119c1c22667c
```

2026-12-20 · medgemma2-e4b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-1 --job categorization-categorization-1-586789f13094
```

2026-12-20 · medgemma2-e4b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-2 --job categorization-categorization-2-586789f13094
```

2026-12-20 · medgemma2-e4b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-1 --job categorization-categorization-1-e83a72b645ea
```

2026-12-20 · medgemma2-e4b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-2 --job categorization-categorization-2-e83a72b645ea
```

2026-12-20 · medgemma2-e4b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-1 --job categorization-categorization-1-9a5cd540d01d
```

2026-12-20 · medgemma2-e4b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-2 --job categorization-categorization-2-9a5cd540d01d
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-1 --job categorization-categorization-1-97714d075dad
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-2 --job categorization-categorization-2-97714d075dad
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-1 --job categorization-categorization-1-eaea652650b3
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-2 --job categorization-categorization-2-eaea652650b3
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-1 --job categorization-categorization-1-8a6adfbbe517
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-2 --job categorization-categorization-2-8a6adfbbe517
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-1 --job categorization-categorization-1-ed790af4d451
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-2 --job categorization-categorization-2-ed790af4d451
```

2026-12-20 · rwkv7-g1m-13.3b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-1 --job categorization-categorization-1-5478689e8457
```

2026-12-20 · rwkv7-g1m-13.3b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-2 --job categorization-categorization-2-5478689e8457
```

2026-12-20 · rwkv7-g1m-13.3b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-1 --job categorization-categorization-1-fae929452f01
```

2026-12-20 · rwkv7-g1m-13.3b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-2 --job categorization-categorization-2-fae929452f01
```

2026-12-20 · ternary-bonsai-2.5-27b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T171952Z-79112334-categorization-categorization-1 --job categorization-categorization-1-13ec0937b9fe
```

2026-12-20 · ternary-bonsai-2.5-27b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T171952Z-79112334-categorization-categorization-2 --job categorization-categorization-2-13ec0937b9fe
```

2026-12-20 · ternary-bonsai-2.5-27b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T171952Z-79112334-categorization-categorization-1 --job categorization-categorization-1-18b6c968512e
```

2026-12-20 · ternary-bonsai-2.5-27b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T171952Z-79112334-categorization-categorization-2 --job categorization-categorization-2-18b6c968512e
```

2026-12-20 · ternary-bonsai-2.5-27b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-1 --job categorization-categorization-1-d8f1e5557703
```

2026-12-20 · ternary-bonsai-2.5-27b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-2 --job categorization-categorization-2-d8f1e5557703
```

2026-12-20 · ternary-bonsai-2.5-27b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-1 --job categorization-categorization-1-64f8b8374217
```

2026-12-20 · ternary-bonsai-2.5-27b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-2 --job categorization-categorization-2-64f8b8374217
```

2026-12-20 · halos-safety-reasoner · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-1 --job categorization-categorization-1-b7d12b7aba4f
```

2026-12-20 · halos-safety-reasoner · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-2 --job categorization-categorization-2-b7d12b7aba4f
```

2026-12-20 · halos-safety-reasoner-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-1 --job categorization-categorization-1-5ce999cb614c
```

2026-12-20 · halos-safety-reasoner-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-2 --job categorization-categorization-2-5ce999cb614c
```

2026-12-20 · wemm-ecom-9b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-1 --job categorization-categorization-1-caaca0eef501
```

2026-12-20 · wemm-ecom-9b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-2 --job categorization-categorization-2-caaca0eef501
```

2026-12-20 · wemm-ecom-9b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-1 --job categorization-categorization-1-492e162a7da7
```

2026-12-20 · wemm-ecom-9b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-2 --job categorization-categorization-2-492e162a7da7
```

2026-12-20 · dr-tulu2-4b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-1 --job categorization-categorization-1-30a4670c1e93
```

2026-12-20 · dr-tulu2-4b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-2 --job categorization-categorization-2-30a4670c1e93
```

2026-12-20 · dr-tulu2-4b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-1 --job categorization-categorization-1-71e7650bb110
```

2026-12-20 · dr-tulu2-4b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-2 --job categorization-categorization-2-71e7650bb110
```

2026-12-20 · inkling-2-mini-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-1 --job categorization-categorization-1-c4855b5ed443
```

2026-12-20 · inkling-2-mini-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-2 --job categorization-categorization-2-c4855b5ed443
```

2026-12-20 · inkling-2-mini-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-1 --job categorization-categorization-1-79585a0b7f17
```

2026-12-20 · inkling-2-mini-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-2 --job categorization-categorization-2-79585a0b7f17
```

2026-12-20 · inkling-2-mini-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-1 --job categorization-categorization-1-cb9673f2f6e4
```

2026-12-20 · inkling-2-mini-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-2 --job categorization-categorization-2-cb9673f2f6e4
```

2026-12-20 · inkling-2-mini-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-1 --job categorization-categorization-1-13fd2973beab
```

2026-12-20 · inkling-2-mini-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-2 --job categorization-categorization-2-13fd2973beab
```

2026-12-20 · nemotron-3-nano-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-1 --job categorization-categorization-1-5dcbae5fae54
```

2026-12-20 · nemotron-3-nano-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-2 --job categorization-categorization-2-5dcbae5fae54
```

2026-12-20 · nemotron-3-nano-30b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-1 --job categorization-categorization-1-e418842ef2c5
```

2026-12-20 · nemotron-3-nano-30b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-2 --job categorization-categorization-2-e418842ef2c5
```

2026-12-20 · nemotron-3-nano-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-1 --job categorization-categorization-1-7bfeaa6b9c0a
```

2026-12-20 · nemotron-3-nano-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-2 --job categorization-categorization-2-7bfeaa6b9c0a
```

2026-12-20 · nemotron-3-nano-30b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-1 --job categorization-categorization-1-ef2046703d1d
```

2026-12-20 · nemotron-3-nano-30b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-2 --job categorization-categorization-2-ef2046703d1d
```

2026-12-20 · gpt-oss-20b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-1 --job categorization-categorization-1-0c91a3a2378a
```

2026-12-20 · gpt-oss-20b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-2 --job categorization-categorization-2-0c91a3a2378a
```

2026-12-20 · gpt-oss-20b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-1 --job categorization-categorization-1-516a571ef7f0
```

2026-12-20 · gpt-oss-20b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-2 --job categorization-categorization-2-516a571ef7f0
```

2026-12-20 · gpt-oss-20b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-1 --job categorization-categorization-1-a318963a5576
```

2026-12-20 · gpt-oss-20b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-2 --job categorization-categorization-2-a318963a5576
```

2026-12-20 · gpt-oss-20b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-1 --job categorization-categorization-1-fa8a7f6aef9d
```

2026-12-20 · gpt-oss-20b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-2 --job categorization-categorization-2-fa8a7f6aef9d
```

2026-12-18 · inkling-2-mini-latest · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-1 --job categorization-categorization-1-92ce9ae40430
```

2026-12-18 · inkling-2-mini-latest · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-2 --job categorization-categorization-2-92ce9ae40430
```

2026-12-18 · inkling-2-mini-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-1 --job categorization-categorization-1-6fad52a77e1c
```

2026-12-18 · inkling-2-mini-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-2 --job categorization-categorization-2-6fad52a77e1c
```

2026-12-18 · gemma4-26b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-1 --job categorization-categorization-1-cc203a9dd47f
```

2026-12-18 · gemma4-26b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-2 --job categorization-categorization-2-cc203a9dd47f
```

2026-12-18 · gemma4-26b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-1 --job categorization-categorization-1-5b408805473e
```

2026-12-18 · gemma4-26b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-2 --job categorization-categorization-2-5b408805473e
```

2026-12-18 · qwen3.8-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-1 --job categorization-categorization-1-a3be8c6952d6
```

2026-12-18 · qwen3.8-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-2 --job categorization-categorization-2-a3be8c6952d6
```

2026-12-18 · qwen3.8-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-1 --job categorization-categorization-1-60ef0e6bd315
```

2026-12-18 · qwen3.8-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-2 --job categorization-categorization-2-60ef0e6bd315
```

2026-12-18 · qwen3.8-27b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-1 --job categorization-categorization-1-dc561203263f
```

2026-12-18 · qwen3.8-27b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-2 --job categorization-categorization-2-dc561203263f
```

2026-12-18 · qwen3.8-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-1 --job categorization-categorization-1-d1686175bf7f
```

2026-12-18 · qwen3.8-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-2 --job categorization-categorization-2-d1686175bf7f
```

2026-12-18 · muse-glimmer-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T170251Z-b4f19417-categorization-categorization-1 --job categorization-categorization-1-30e4bb3292c3
```

2026-12-18 · muse-glimmer-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T170251Z-b4f19417-categorization-categorization-2 --job categorization-categorization-2-30e4bb3292c3
```

2026-12-18 · nemotron3-33b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-1 --job categorization-categorization-1-86a1c629318f
```

2026-12-18 · nemotron3-33b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-2 --job categorization-categorization-2-86a1c629318f
```

2026-12-18 · nemotron3-33b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-1 --job categorization-categorization-1-b79e5bd85761
```

2026-12-18 · nemotron3-33b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-2 --job categorization-categorization-2-b79e5bd85761
```

2026-12-18 · nemotron-3.5-lightning-latest · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-1 --job categorization-categorization-1-5a7b4edfa950
```

2026-12-18 · nemotron-3.5-lightning-latest · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-2 --job categorization-categorization-2-5a7b4edfa950
```

2026-12-18 · nemotron-3.5-lightning-latest-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-1 --job categorization-categorization-1-8bc69ec99ac6
```

2026-12-18 · nemotron-3.5-lightning-latest-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-2 --job categorization-categorization-2-8bc69ec99ac6
```

2026-12-18 · llama3.1-8b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-1 --job categorization-categorization-1-50f60351f621
```

2026-12-18 · llama3.1-8b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-2 --job categorization-categorization-2-50f60351f621
```

2026-12-18 · llama3.1-8b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-1 --job categorization-categorization-1-79934d99e951
```

2026-12-18 · llama3.1-8b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-2 --job categorization-categorization-2-79934d99e951
```

2026-12-18 · gemma4-31b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-1 --job categorization-categorization-1-10c46ae4299c
```

2026-12-18 · gemma4-31b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-2 --job categorization-categorization-2-10c46ae4299c
```

2026-12-18 · gemma4-31b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-1 --job categorization-categorization-1-000a81f5339e
```

2026-12-18 · gemma4-31b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-2 --job categorization-categorization-2-000a81f5339e
```

2026-12-17 · gemma4-31b-swa-compress · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-1 --job categorization-categorization-1-724a66bd867d
```

2026-12-17 · gemma4-31b-swa-compress · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-2 --job categorization-categorization-2-724a66bd867d
```

2026-12-17 · gemma4-31b-swa-compress-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-1 --job categorization-categorization-1-0ea8a47d9e8c
```

2026-12-17 · gemma4-31b-swa-compress-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-2 --job categorization-categorization-2-0ea8a47d9e8c
```

2026-12-15 · muse-glimmer-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T162602Z-9a62b9e6-categorization-categorization-1 --job categorization-categorization-1-14b570531b01
```

2026-12-15 · muse-glimmer-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T162602Z-9a62b9e6-categorization-categorization-2 --job categorization-categorization-2-14b570531b01
```

2026-12-15 · muse-glimmer-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T161507Z-6f415252-categorization-categorization-1 --job categorization-categorization-1-bb00c2fa54db
```

2026-12-15 · muse-glimmer-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T161507Z-6f415252-categorization-categorization-2 --job categorization-categorization-2-bb00c2fa54db
```

2026-12-15 · nemotron3-33b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-1 --job categorization-categorization-1-681df503fd9e
```

2026-12-15 · nemotron3-33b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-2 --job categorization-categorization-2-681df503fd9e
```

2026-12-15 · nemotron3-33b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-1 --job categorization-categorization-1-c87469652ff6
```

2026-12-15 · nemotron3-33b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-2 --job categorization-categorization-2-c87469652ff6
```

2026-12-15 · nemotron3-33b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-1 --job categorization-categorization-1-66f990083327
```

2026-12-15 · nemotron3-33b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-2 --job categorization-categorization-2-66f990083327
```

2026-12-15 · nemotron3-33b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-1 --job categorization-categorization-1-ba65385af031
```

2026-12-15 · nemotron3-33b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-2 --job categorization-categorization-2-ba65385af031
```

2026-12-15 · nemotron-3.5-lightning-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-1 --job categorization-categorization-1-0191d96c1e0a
```

2026-12-15 · nemotron-3.5-lightning-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-2 --job categorization-categorization-2-0191d96c1e0a
```

2026-12-15 · nemotron-3.5-lightning-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-1 --job categorization-categorization-1-4fcd38ef3ab2
```

2026-12-15 · nemotron-3.5-lightning-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-2 --job categorization-categorization-2-4fcd38ef3ab2
```

2026-12-15 · nemotron-3.5-lightning-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-1 --job categorization-categorization-1-b2c6afbed10e
```

2026-12-15 · nemotron-3.5-lightning-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-2 --job categorization-categorization-2-b2c6afbed10e
```

2026-12-15 · nemotron-3.5-lightning-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-1 --job categorization-categorization-1-4fe58b101eeb
```

2026-12-15 · nemotron-3.5-lightning-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-2 --job categorization-categorization-2-4fe58b101eeb
```

2026-12-15 · llama3.1-8b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-1 --job categorization-categorization-1-3e6d7f3b9207
```

2026-12-15 · llama3.1-8b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-2 --job categorization-categorization-2-3e6d7f3b9207
```

2026-12-15 · llama3.1-8b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-1 --job categorization-categorization-1-0481038817cb
```

2026-12-15 · llama3.1-8b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-2 --job categorization-categorization-2-0481038817cb
```

2026-12-15 · llama3.1-8b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-1 --job categorization-categorization-1-b4e56b13145d
```

2026-12-15 · llama3.1-8b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-2 --job categorization-categorization-2-b4e56b13145d
```

2026-12-15 · llama3.1-8b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-1 --job categorization-categorization-1-ac2066cedf11
```

2026-12-15 · llama3.1-8b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-2 --job categorization-categorization-2-ac2066cedf11
```

2026-12-15 · gemma4-31b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T154236Z-54888968-categorization-categorization-1 --job categorization-categorization-1-b4126ffed20e
```

2026-12-15 · gemma4-31b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T154236Z-54888968-categorization-categorization-2 --job categorization-categorization-2-b4126ffed20e
```

2026-12-15 · gemma4-31b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T154236Z-54888968-categorization-categorization-1 --job categorization-categorization-1-c3e3a5702803
```

2026-12-15 · gemma4-31b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T154236Z-54888968-categorization-categorization-2 --job categorization-categorization-2-c3e3a5702803
```

2026-12-15 · gemma4-31b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-1 --job categorization-categorization-1-64cbe03e627f
```

2026-12-15 · gemma4-31b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-2 --job categorization-categorization-2-64cbe03e627f
```

2026-12-15 · gemma4-31b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-1 --job categorization-categorization-1-261a3d9f4465
```

2026-12-15 · gemma4-31b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-2 --job categorization-categorization-2-261a3d9f4465
```

2026-12-10 · laguna-xs-2.1-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-1 --job categorization-categorization-1-76b8417a0f7c
```

2026-12-10 · laguna-xs-2.1-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-2 --job categorization-categorization-2-76b8417a0f7c
```

2026-12-10 · laguna-xs-2.1-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-1 --job categorization-categorization-1-32fa00cdb4ea
```

2026-12-10 · laguna-xs-2.1-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-2 --job categorization-categorization-2-32fa00cdb4ea
```

2026-12-10 · laguna-xs-2.1-latest · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-1 --job categorization-categorization-1-60c2bcdb1ff7
```

2026-12-10 · laguna-xs-2.1-latest · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-2 --job categorization-categorization-2-60c2bcdb1ff7
```

2026-12-10 · laguna-xs-2.1-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-1 --job categorization-categorization-1-75a5eacdd897
```

2026-12-10 · laguna-xs-2.1-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-2 --job categorization-categorization-2-75a5eacdd897
```

2026-12-10 · deepseek-r1-32b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-1 --job categorization-categorization-1-6d075d3cd44d
```

2026-12-10 · deepseek-r1-32b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-2 --job categorization-categorization-2-6d075d3cd44d
```

2026-12-10 · deepseek-r1-32b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-1 --job categorization-categorization-1-8587be902f7c
```

2026-12-10 · deepseek-r1-32b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-2 --job categorization-categorization-2-8587be902f7c
```

2026-12-10 · deepseek-r1-32b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-1 --job categorization-categorization-1-fa17ca8c084b
```

2026-12-10 · deepseek-r1-32b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-2 --job categorization-categorization-2-fa17ca8c084b
```

2026-12-10 · deepseek-r1-32b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-1 --job categorization-categorization-1-9579590f2721
```

2026-12-10 · deepseek-r1-32b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-2 --job categorization-categorization-2-9579590f2721
```

2026-12-10 · gemma4-26b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-1 --job categorization-categorization-1-9cb574ea2ca4
```

2026-12-10 · gemma4-26b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-2 --job categorization-categorization-2-9cb574ea2ca4
```

2026-12-10 · gemma4-26b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-1 --job categorization-categorization-1-08dba435b4c1
```

2026-12-10 · gemma4-26b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-2 --job categorization-categorization-2-08dba435b4c1
```

2026-12-10 · gemma4-26b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-1 --job categorization-categorization-1-cc203a9dd47f
```

2026-12-10 · gemma4-26b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-2 --job categorization-categorization-2-cc203a9dd47f
```

2026-12-10 · gemma4-26b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-1 --job categorization-categorization-1-5b408805473e
```

2026-12-10 · gemma4-26b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-2 --job categorization-categorization-2-5b408805473e
```

2026-12-10 · qwen3.8-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-1 --job categorization-categorization-1-a3be8c6952d6
```

2026-12-10 · qwen3.8-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-2 --job categorization-categorization-2-a3be8c6952d6
```

2026-12-10 · qwen3.8-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-1 --job categorization-categorization-1-60ef0e6bd315
```

2026-12-10 · qwen3.8-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-2 --job categorization-categorization-2-60ef0e6bd315
```

2026-12-10 · qwen3.8-27b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T221428Z-22260891-categorization-categorization-1 --job categorization-categorization-1-dc561203263f
```

2026-12-10 · qwen3.8-27b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T221428Z-22260891-categorization-categorization-2 --job categorization-categorization-2-dc561203263f
```

2026-12-10 · qwen3.8-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T221428Z-22260891-categorization-categorization-1 --job categorization-categorization-1-d1686175bf7f
```

2026-12-10 · qwen3.8-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T221428Z-22260891-categorization-categorization-2 --job categorization-categorization-2-d1686175bf7f
```

2026-12-10 · medgemma2-26b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-1 --job categorization-categorization-1-efd3597750b1
```

2026-12-10 · medgemma2-26b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-2 --job categorization-categorization-2-efd3597750b1
```

2026-12-10 · medgemma2-26b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-1 --job categorization-categorization-1-7849a5479ab9
```

2026-12-10 · medgemma2-26b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-2 --job categorization-categorization-2-7849a5479ab9
```

2026-12-10 · medgemma2-26b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-1 --job categorization-categorization-1-ae3b1d9d64b9
```

2026-12-10 · medgemma2-26b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-2 --job categorization-categorization-2-ae3b1d9d64b9
```

2026-12-10 · medgemma2-26b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-1 --job categorization-categorization-1-9b0d68940710
```

2026-12-10 · medgemma2-26b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-2 --job categorization-categorization-2-9b0d68940710
```

2026-12-10 · gemma3-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-1 --job categorization-categorization-1-f30e6297c143
```

2026-12-10 · gemma3-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-2 --job categorization-categorization-2-f30e6297c143
```

2026-12-10 · gemma3-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-1 --job categorization-categorization-1-e836ac790e1f
```

2026-12-10 · gemma3-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-2 --job categorization-categorization-2-e836ac790e1f
```

2026-12-10 · gemma3-27b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-1 --job categorization-categorization-1-51048c03fa70
```

2026-12-10 · gemma3-27b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-2 --job categorization-categorization-2-51048c03fa70
```

2026-12-10 · gemma3-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-1 --job categorization-categorization-1-20b326682c5e
```

2026-12-10 · gemma3-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-2 --job categorization-categorization-2-20b326682c5e
```

2026-12-10 · mistral-small3.1-24b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-1 --job categorization-categorization-1-14d25a48b236
```

2026-12-10 · mistral-small3.1-24b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-2 --job categorization-categorization-2-14d25a48b236
```

2026-12-10 · mistral-small3.1-24b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-1 --job categorization-categorization-1-7665711103d2
```

2026-12-10 · mistral-small3.1-24b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-2 --job categorization-categorization-2-7665711103d2
```

2026-12-10 · mistral-small3.1-24b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-1 --job categorization-categorization-1-189e281991e7
```

2026-12-10 · mistral-small3.1-24b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-2 --job categorization-categorization-2-189e281991e7
```

2026-12-10 · mistral-small3.1-24b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-1 --job categorization-categorization-1-e70da62568d6
```

2026-12-10 · mistral-small3.1-24b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-2 --job categorization-categorization-2-e70da62568d6
```

2026-12-10 · gpt-oss-safeguard-20b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-1 --job categorization-categorization-1-a0c9a2cc6f01
```

2026-12-10 · gpt-oss-safeguard-20b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-2 --job categorization-categorization-2-a0c9a2cc6f01
```

2026-12-10 · gpt-oss-safeguard-20b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-1 --job categorization-categorization-1-bb26c5414cb4
```

2026-12-10 · gpt-oss-safeguard-20b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-2 --job categorization-categorization-2-bb26c5414cb4
```

2026-12-10 · gpt-oss-safeguard-20b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-1 --job categorization-categorization-1-a04d41fadcba
```

2026-12-10 · gpt-oss-safeguard-20b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-2 --job categorization-categorization-2-a04d41fadcba
```

2026-12-10 · gpt-oss-safeguard-20b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-1 --job categorization-categorization-1-4a63ca1b38d6
```

2026-12-10 · gpt-oss-safeguard-20b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-2 --job categorization-categorization-2-4a63ca1b38d6
```

2026-12-10 · kimi-vl-a3b-thinking-2506 · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-1 --job categorization-categorization-1-b293343df464
```

2026-12-10 · kimi-vl-a3b-thinking-2506 · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-2 --job categorization-categorization-2-b293343df464
```

2026-12-10 · kimi-vl-a3b-thinking-2506-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-1 --job categorization-categorization-1-418792448c61
```

2026-12-10 · kimi-vl-a3b-thinking-2506-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-2 --job categorization-categorization-2-418792448c61
```

2026-12-10 · kimi-vl-a3b-thinking-2506 · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-1 --job categorization-categorization-1-76a51a8eb9f7
```

2026-12-10 · kimi-vl-a3b-thinking-2506 · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-2 --job categorization-categorization-2-76a51a8eb9f7
```

2026-12-10 · kimi-vl-a3b-thinking-2506-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-1 --job categorization-categorization-1-36a6aeb23e3f
```

2026-12-10 · kimi-vl-a3b-thinking-2506-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-2 --job categorization-categorization-2-36a6aeb23e3f
```

2026-12-10 · phi4-reasoning-plus · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-1 --job categorization-categorization-1-707c6bfa6e16
```

2026-12-10 · phi4-reasoning-plus · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-2 --job categorization-categorization-2-707c6bfa6e16
```

2026-12-10 · phi4-reasoning-plus-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-1 --job categorization-categorization-1-4ff03afb08af
```

2026-12-10 · phi4-reasoning-plus-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-2 --job categorization-categorization-2-4ff03afb08af
```

2026-12-10 · phi4-reasoning-plus · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-1 --job categorization-categorization-1-305446697da0
```

2026-12-10 · phi4-reasoning-plus · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-2 --job categorization-categorization-2-305446697da0
```

2026-12-10 · phi4-reasoning-plus-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-1 --job categorization-categorization-1-b2f88ac35a9a
```

2026-12-10 · phi4-reasoning-plus-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-2 --job categorization-categorization-2-b2f88ac35a9a
```

2026-12-10 · rwkv7-g1m-13.3b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-1 --job categorization-categorization-1-22bef37646bb
```

2026-12-10 · rwkv7-g1m-13.3b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-2 --job categorization-categorization-2-22bef37646bb
```

2026-12-10 · rwkv7-g1m-13.3b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-1 --job categorization-categorization-1-07bf29363faf
```

2026-12-10 · rwkv7-g1m-13.3b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-2 --job categorization-categorization-2-07bf29363faf
```

2026-12-10 · rwkv7-g1m-13.3b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-1 --job categorization-categorization-1-82b69862c862
```

2026-12-10 · rwkv7-g1m-13.3b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-2 --job categorization-categorization-2-82b69862c862
```

2026-12-10 · rwkv7-g1m-13.3b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-1 --job categorization-categorization-1-697d3933bc21
```

2026-12-10 · rwkv7-g1m-13.3b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-2 --job categorization-categorization-2-697d3933bc21
```

2026-12-10 · ternary-bonsai-2.5-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-1 --job categorization-categorization-1-f78d0589fccf
```

2026-12-10 · ternary-bonsai-2.5-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-2 --job categorization-categorization-2-f78d0589fccf
```

2026-12-10 · ternary-bonsai-2.5-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-1 --job categorization-categorization-1-4e5eb8311454
```

2026-12-10 · ternary-bonsai-2.5-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-2 --job categorization-categorization-2-4e5eb8311454
```

2026-12-10 · ternary-bonsai-2.5-27b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-1 --job categorization-categorization-1-de7f426889ee
```

2026-12-10 · ternary-bonsai-2.5-27b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-2 --job categorization-categorization-2-de7f426889ee
```

2026-12-10 · ternary-bonsai-2.5-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-1 --job categorization-categorization-1-20f688ba96c8
```

2026-12-10 · ternary-bonsai-2.5-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-2 --job categorization-categorization-2-20f688ba96c8
```

2026-12-10 · medgemma2-e4b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-1 --job categorization-categorization-1-7c49f82efa7a
```

2026-12-10 · medgemma2-e4b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-2 --job categorization-categorization-2-7c49f82efa7a
```

2026-12-10 · medgemma2-e4b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-1 --job categorization-categorization-1-2e9e88aea42f
```

2026-12-10 · medgemma2-e4b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-2 --job categorization-categorization-2-2e9e88aea42f
```

2026-12-10 · medgemma2-e4b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-1 --job categorization-categorization-1-d9476666c984
```

2026-12-10 · medgemma2-e4b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-2 --job categorization-categorization-2-d9476666c984
```

2026-12-10 · medgemma2-e4b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-1 --job categorization-categorization-1-0308a53c2b2e
```

2026-12-10 · medgemma2-e4b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-2 --job categorization-categorization-2-0308a53c2b2e
```

2026-12-10 · halos-safety-reasoner · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-1 --job categorization-categorization-1-d271bc6f5499
```

2026-12-10 · halos-safety-reasoner · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-2 --job categorization-categorization-2-d271bc6f5499
```

2026-12-10 · halos-safety-reasoner-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-1 --job categorization-categorization-1-cd26bbeb1044
```

2026-12-10 · halos-safety-reasoner-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-2 --job categorization-categorization-2-cd26bbeb1044
```

2026-12-10 · halos-safety-reasoner · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-1 --job categorization-categorization-1-f4ed9e8e5a7d
```

2026-12-10 · halos-safety-reasoner · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-2 --job categorization-categorization-2-f4ed9e8e5a7d
```

2026-12-10 · halos-safety-reasoner-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-1 --job categorization-categorization-1-a237f1bf768d
```

2026-12-10 · halos-safety-reasoner-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-2 --job categorization-categorization-2-a237f1bf768d
```

2026-12-10 · wemm-ecom-9b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-1 --job categorization-categorization-1-837a3fa15c9a
```

2026-12-10 · wemm-ecom-9b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-2 --job categorization-categorization-2-837a3fa15c9a
```

2026-12-10 · wemm-ecom-9b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-1 --job categorization-categorization-1-f18760e327e7
```

2026-12-10 · wemm-ecom-9b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-2 --job categorization-categorization-2-f18760e327e7
```

2026-12-10 · wemm-ecom-9b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-1 --job categorization-categorization-1-6d73b6179d83
```

2026-12-10 · wemm-ecom-9b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-2 --job categorization-categorization-2-6d73b6179d83
```

2026-12-10 · wemm-ecom-9b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-1 --job categorization-categorization-1-9db1b9a2b8da
```

2026-12-10 · wemm-ecom-9b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-2 --job categorization-categorization-2-9db1b9a2b8da
```

2026-12-10 · dr-tulu2-4b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-1 --job categorization-categorization-1-4dd2a098296e
```

2026-12-10 · dr-tulu2-4b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-2 --job categorization-categorization-2-4dd2a098296e
```

2026-12-10 · dr-tulu2-4b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-1 --job categorization-categorization-1-3cc9fd497ad8
```

2026-12-10 · dr-tulu2-4b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-2 --job categorization-categorization-2-3cc9fd497ad8
```

2026-12-10 · dr-tulu2-4b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-1 --job categorization-categorization-1-85e3ed5edc20
```

2026-12-10 · dr-tulu2-4b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-2 --job categorization-categorization-2-85e3ed5edc20
```

2026-12-10 · dr-tulu2-4b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-1 --job categorization-categorization-1-5ecddfeedc0f
```

2026-12-10 · dr-tulu2-4b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-2 --job categorization-categorization-2-5ecddfeedc0f
```

2026-12-10 · nemotron-3-nano-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-1 --job categorization-categorization-1-01c4c4c1db2f
```

2026-12-10 · nemotron-3-nano-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-2 --job categorization-categorization-2-01c4c4c1db2f
```

2026-12-10 · nemotron-3-nano-30b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-1 --job categorization-categorization-1-cbd50778f352
```

2026-12-10 · nemotron-3-nano-30b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-2 --job categorization-categorization-2-cbd50778f352
```

2026-12-10 · nemotron-3-nano-30b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-1 --job categorization-categorization-1-31df4b0fd499
```

2026-12-10 · nemotron-3-nano-30b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-2 --job categorization-categorization-2-31df4b0fd499
```

2026-12-10 · nemotron-3-nano-30b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-1 --job categorization-categorization-1-015c0d434f97
```

2026-12-10 · nemotron-3-nano-30b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-2 --job categorization-categorization-2-015c0d434f97
```

2026-12-10 · inkling-2-mini-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-1 --job categorization-categorization-1-7caa9101d84e
```

2026-12-10 · inkling-2-mini-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-2 --job categorization-categorization-2-7caa9101d84e
```

2026-12-10 · inkling-2-mini-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-1 --job categorization-categorization-1-4851b5009b0a
```

2026-12-10 · inkling-2-mini-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-2 --job categorization-categorization-2-4851b5009b0a
```

2026-12-10 · inkling-2-mini-latest · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-1 --job categorization-categorization-1-92ce9ae40430
```

2026-12-10 · inkling-2-mini-latest · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-2 --job categorization-categorization-2-92ce9ae40430
```

2026-12-10 · inkling-2-mini-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-1 --job categorization-categorization-1-6fad52a77e1c
```

2026-12-10 · inkling-2-mini-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-2 --job categorization-categorization-2-6fad52a77e1c
```

2026-12-10 · gpt-oss-20b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-1 --job categorization-categorization-1-94ea9287f3b7
```

2026-12-10 · gpt-oss-20b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-2 --job categorization-categorization-2-94ea9287f3b7
```

2026-12-10 · gpt-oss-20b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-1 --job categorization-categorization-1-5555b9079be4
```

2026-12-10 · gpt-oss-20b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-2 --job categorization-categorization-2-5555b9079be4
```

2026-12-10 · gpt-oss-20b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-1 --job categorization-categorization-1-d8138ba14220
```

2026-12-10 · gpt-oss-20b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-2 --job categorization-categorization-2-d8138ba14220
```

2026-12-10 · gpt-oss-20b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-1 --job categorization-categorization-1-79c78dd31bdb
```

2026-12-10 · gpt-oss-20b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-2 --job categorization-categorization-2-79c78dd31bdb
```

2026-12-10 · muse-glimmer-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-1 --job categorization-categorization-1-986559521b76
```

2026-12-10 · muse-glimmer-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-2 --job categorization-categorization-2-986559521b76
```

2026-12-10 · nemotron3-33b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1 --job categorization-categorization-1-36db5cee16b5
```

2026-12-10 · nemotron3-33b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2 --job categorization-categorization-2-36db5cee16b5
```

2026-12-10 · nemotron3-33b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1 --job categorization-categorization-1-197bc71f6d1e
```

2026-12-10 · nemotron3-33b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2 --job categorization-categorization-2-197bc71f6d1e
```

2026-12-10 · nemotron-3.5-lightning-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1 --job categorization-categorization-1-5847d26eb495
```

2026-12-10 · nemotron-3.5-lightning-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2 --job categorization-categorization-2-5847d26eb495
```

2026-12-10 · nemotron-3.5-lightning-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1 --job categorization-categorization-1-76c30705f102
```

2026-12-10 · nemotron-3.5-lightning-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2 --job categorization-categorization-2-76c30705f102
```

2026-12-10 · llama3.1-8b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1 --job categorization-categorization-1-98071d66a0fb
```

2026-12-10 · llama3.1-8b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2 --job categorization-categorization-2-98071d66a0fb
```

2026-12-10 · llama3.1-8b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1 --job categorization-categorization-1-b29f0973e5a4
```

2026-12-10 · llama3.1-8b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2 --job categorization-categorization-2-b29f0973e5a4
```

2026-12-10 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1 --job categorization-categorization-1-f7c3caf1531d
```

2026-12-10 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2 --job categorization-categorization-2-f7c3caf1531d
```

2026-12-10 · gemma4-31b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1 --job categorization-categorization-1-51601c66c246
```

2026-12-10 · gemma4-31b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2 --job categorization-categorization-2-51601c66c246
```

2026-12-06 · muse-glimmer-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-1 --job categorization-categorization-1-986559521b76
```

2026-12-06 · muse-glimmer-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-2 --job categorization-categorization-2-986559521b76
```

2026-12-06 · nemotron3-33b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1 --job categorization-categorization-1-36db5cee16b5
```

2026-12-06 · nemotron3-33b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2 --job categorization-categorization-2-36db5cee16b5
```

2026-12-06 · nemotron3-33b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1 --job categorization-categorization-1-197bc71f6d1e
```

2026-12-06 · nemotron3-33b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2 --job categorization-categorization-2-197bc71f6d1e
```

2026-12-06 · nemotron-3.5-lightning-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1 --job categorization-categorization-1-5847d26eb495
```

2026-12-06 · nemotron-3.5-lightning-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2 --job categorization-categorization-2-5847d26eb495
```

2026-12-06 · nemotron-3.5-lightning-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1 --job categorization-categorization-1-76c30705f102
```

2026-12-06 · nemotron-3.5-lightning-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2 --job categorization-categorization-2-76c30705f102
```

2026-12-06 · llama3.1-8b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1 --job categorization-categorization-1-98071d66a0fb
```

2026-12-06 · llama3.1-8b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2 --job categorization-categorization-2-98071d66a0fb
```

2026-12-06 · llama3.1-8b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1 --job categorization-categorization-1-b29f0973e5a4
```

2026-12-06 · llama3.1-8b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2 --job categorization-categorization-2-b29f0973e5a4
```

2026-12-06 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1 --job categorization-categorization-1-f7c3caf1531d
```

2026-12-06 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2 --job categorization-categorization-2-f7c3caf1531d
```

2026-12-06 · gemma4-31b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1 --job categorization-categorization-1-51601c66c246
```

2026-12-06 · gemma4-31b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2 --job categorization-categorization-2-51601c66c246
```

2026-12-03 · llama3.1-8b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1 --job categorization-categorization-1-972697305412
```

2026-12-03 · llama3.1-8b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2 --job categorization-categorization-2-972697305412
```

2026-12-03 · llama3.1-8b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1 --job categorization-categorization-1-0b82b3de2b62
```

2026-12-03 · llama3.1-8b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2 --job categorization-categorization-2-0b82b3de2b62
```

2026-12-03 · nemotron-3.5-lightning-latest · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1 --job categorization-categorization-1-600260516dde
```

2026-12-03 · nemotron-3.5-lightning-latest · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2 --job categorization-categorization-2-600260516dde
```

2026-12-03 · nemotron-3.5-lightning-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1 --job categorization-categorization-1-eef0412959bd
```

2026-12-03 · nemotron-3.5-lightning-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2 --job categorization-categorization-2-eef0412959bd
```

2026-12-03 · nemotron3-33b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1 --job categorization-categorization-1-bc8cee0da84b
```

2026-12-03 · nemotron3-33b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2 --job categorization-categorization-2-bc8cee0da84b
```

2026-12-03 · nemotron3-33b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1 --job categorization-categorization-1-c4e0892e297b
```

2026-12-03 · nemotron3-33b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2 --job categorization-categorization-2-c4e0892e297b
```

2026-12-02 · gemma4-31b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1 --job categorization-categorization-1-ee57b8111787
```

2026-12-02 · gemma4-31b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2 --job categorization-categorization-2-ee57b8111787
```

2026-12-02 · gemma4-31b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1 --job categorization-categorization-1-61f3f2e16b4a
```

2026-12-02 · gemma4-31b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2 --job categorization-categorization-2-61f3f2e16b4a
```

2026-12-02 · muse-glimmer-30b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1 --job categorization-categorization-1-08b7edcefd94
```

2026-12-02 · muse-glimmer-30b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2 --job categorization-categorization-2-08b7edcefd94
```

</details>

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Task quality | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-24 | muse-glimmer-1.5-30b-effort-low · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 1.52 | 1.19 | 41.3 | [Report](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-effort-low · ik_llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 12/18 | exact set 66.67% on 6 tasks, macro-F1 74.44%, accepted 66.67% | 1.41 | 0.989 | 41.3 | [Report](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-effort-low-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.699 | 0.324 | 36.2 | [Report](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-effort-low-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.78 | 0.319 | 37 | [Report](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261224T030311Z-52cf488d-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.599 | 0.589 | not recorded | [Report](../../../categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b · koboldcpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.673 | 0.595 | not recorded | [Report](../../../categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-json · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.62 | 0.592 | not recorded | [Report](../../../categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-json · koboldcpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.7 | 0.592 | not recorded | [Report](../../../categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261224T024551Z-8a4e971f-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-json · ik_llama.cpp | single-label · failed (2 failed warmups) | 8 tasks × 3 measured attempts | 18/24 | correct label 62.50% on 8 tasks, macro-F1 55.56%, accepted 75.00% | 0.79 | 0.348 | 36.3 | [Report](../../../categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-json · ik_llama.cpp | multi-label · failed (2 failed warmups) | 6 tasks × 3 measured attempts | 9/18 | exact set 50.00% on 6 tasks, macro-F1 63.89%, accepted 50.00% | 3.13 | 2.33 | 24.2 | [Report](../../../categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-effort-low · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 1.56 | 1.21 | 41.8 | [Report](../../../categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-effort-low · llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 12/18 | exact set 66.67% on 6 tasks, macro-F1 74.44%, accepted 66.67% | 1.43 | 1.02 | 41.9 | [Report](../../../categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-effort-low-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 1.55 | 1.21 | 41.8 | [Report](../../../categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-effort-low-json · llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 12/18 | exact set 66.67% on 6 tasks, macro-F1 74.44%, accepted 66.67% | 1.43 | 1.02 | 41.9 | [Report](../../../categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.606 | 0.599 | not recorded | [Report](../../../categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · koboldcpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.683 | 0.6 | not recorded | [Report](../../../categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.619 | 0.591 | not recorded | [Report](../../../categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · koboldcpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.702 | 0.592 | not recorded | [Report](../../../categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T183326Z-1f1089bb-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 1.56 | 1.22 | 41.7 | [Report](../../../categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · ollama | multi-label · failed (2 failed warmups) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 1.46 | 1.02 | 41.9 | [Report](../../../categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 1.57 | 1.22 | 41.8 | [Report](../../../categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · ollama | multi-label · failed (2 failed warmups) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 1.47 | 1.04 | 41.9 | [Report](../../../categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T182343Z-efd9a335-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b · ik_llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 18/24 | correct label 75.00% on 8 tasks, macro-F1 88.89%, accepted 75.00% | 0.157 | 0.0258 | 101 | [Report](../../../categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b · ik_llama.cpp | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 9/18 | exact set 50.00% on 6 tasks, macro-F1 63.89%, accepted 50.00% | 0.188 | 0.0176 | 99.9 | [Report](../../../categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b-json · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b-json · ik_llama.cpp | multi-label · failed (5 failed warmups) | 6 tasks × 3 measured attempts | 3/18 | exact set 16.67% on 6 tasks, macro-F1 22.22%, accepted 16.67% | 0.443 | 0.0616 | 88.7 | [Report](../../../categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T170116Z-b029067e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b · llama.cpp | single-label · failed (2 failed warmups) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.13 | 0.0409 | 152 | [Report](../../../categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b · llama.cpp | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 36.11%, accepted 33.33% | 0.134 | 0.0343 | 152 | [Report](../../../categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b-json · llama.cpp | single-label · failed (7 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b-json · llama.cpp | multi-label · failed (5 failed warmups) | 6 tasks × 3 measured attempts | 3/18 | exact set 16.67% on 6 tasks, macro-F1 22.22%, accepted 16.67% | 0.29 | 0.0659 | 148 | [Report](../../../categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T165817Z-c7bb2e60-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b-json · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b-json · ik_llama.cpp | multi-label · failed (5 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T150017Z-cb235bbc-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b-json · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b-json · llama.cpp | multi-label · failed (5 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 35.56%, accepted 33.33% | 3.77 | 3.11 | 32.6 | [Report](../../../categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T144225Z-8ff65e97-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.0964 | 0.0186 | 180 | [Report](../../../categorization/campaign-20261223T141412Z-52039138-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T141412Z-52039138-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T141412Z-52039138-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T141412Z-52039138-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T141412Z-52039138-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.117 | 0.0163 | 176 | [Report](../../../categorization/campaign-20261223T141412Z-52039138-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T141412Z-52039138-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T141412Z-52039138-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T141412Z-52039138-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T141412Z-52039138-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.16 | 0.0626 | 153 | [Report](../../../categorization/campaign-20261223T141412Z-52039138-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T141412Z-52039138-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T141412Z-52039138-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T141412Z-52039138-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T141412Z-52039138-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.183 | 0.0615 | 153 | [Report](../../../categorization/campaign-20261223T141412Z-52039138-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T141412Z-52039138-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T141412Z-52039138-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T141412Z-52039138-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T141412Z-52039138-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.15 | 0.0693 | 172 | [Report](../../../categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.173 | 0.0692 | 172 | [Report](../../../categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.204 | 0.117 | 170 | [Report](../../../categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.221 | 0.115 | 171 | [Report](../../../categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T141206Z-8fc3dfb7-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.11 | 0.0187 | 154 | [Report](../../../categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · ik_llama.cpp | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 16.67% on 6 tasks, macro-F1 19.44%, accepted 16.67% | 0.119 | 0.0241 | 152 | [Report](../../../categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.187 | 0.0668 | 135 | [Report](../../../categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.297 | 0.048 | 131 | [Report](../../../categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.16 | 0.0708 | 151 | [Report](../../../categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · llama.cpp | multi-label · failed (2 failed warmups) | 6 tasks × 3 measured attempts | 12/18 | exact set 50.00% on 6 tasks, macro-F1 63.89%, accepted 50.00% | 0.186 | 0.0664 | 150 | [Report](../../../categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.224 | 0.119 | 148 | [Report](../../../categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.329 | 0.119 | 146 | [Report](../../../categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T134016Z-7a5b393d-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.804 | 0.104 | 37.8 | [Report](../../../categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.958 | 0.105 | 37.5 | [Report](../../../categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.798 | 0.106 | 38.3 | [Report](../../../categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.949 | 0.108 | 37.5 | [Report](../../../categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.756 | 0.0896 | 39.7 | [Report](../../../categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.894 | 0.0861 | 39.5 | [Report](../../../categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.756 | 0.0889 | 39.7 | [Report](../../../categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.894 | 0.0912 | 39.5 | [Report](../../../categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T125248Z-eac7fd7b-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.568 | 0.132 | 34.7 | [Report](../../../categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.688 | 0.137 | 34.4 | [Report](../../../categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T115632Z-820f9cb3-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.61 | 0.226 | 39 | [Report](../../../categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.719 | 0.225 | 38.6 | [Report](../../../categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T115123Z-ce0f8044-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · ik_llama.cpp | single-label · failed (3 failed warmups) | 8 tasks × 3 measured attempts | 12/24 | correct label 50.00% on 8 tasks, macro-F1 55.56%, accepted 50.00% | 0.357 | 0.0432 | 47.6 | [Report](../../../categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · ik_llama.cpp | multi-label · failed (2 failed warmups) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 0.517 | 0.0433 | 46.7 | [Report](../../../categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.437 | 0.0782 | 46.9 | [Report](../../../categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.531 | 0.0444 | 46.2 | [Report](../../../categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · llama.cpp | single-label · failed (4 failed warmups) | 8 tasks × 3 measured attempts | 15/24 | correct label 62.50% on 8 tasks, macro-F1 72.22%, accepted 62.50% | 0.358 | 0.0459 | 48.6 | [Report](../../../categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 12/18 | exact set 66.67% on 6 tasks, macro-F1 74.44%, accepted 66.67% | 0.515 | 0.042 | 47.3 | [Report](../../../categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.421 | 0.049 | 47.9 | [Report](../../../categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.517 | 0.0481 | 47.2 | [Report](../../../categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T110930Z-b3192b00-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b · ik_llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.454 | 0.39 | 202 | [Report](../../../categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b · ik_llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 12/18 | exact set 66.67% on 6 tasks, macro-F1 80.56%, accepted 66.67% | 0.559 | 0.49 | 203 | [Report](../../../categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b-json · ik_llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.468 | 0.4 | 190 | [Report](../../../categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b-json · ik_llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 12/18 | exact set 66.67% on 6 tasks, macro-F1 80.56%, accepted 66.67% | 0.63 | 0.557 | 190 | [Report](../../../categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T202626Z-ef0b2297-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b · llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.455 | 0.389 | 198 | [Report](../../../categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b · llama.cpp | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 35.56%, accepted 33.33% | 0.552 | 0.478 | 195 | [Report](../../../categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b-json · llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.446 | 0.38 | 198 | [Report](../../../categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b-json · llama.cpp | multi-label · failed (3 failed warmups) | 6 tasks × 3 measured attempts | 9/18 | exact set 50.00% on 6 tasks, macro-F1 57.78%, accepted 50.00% | 0.63 | 0.548 | 191 | [Report](../../../categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T202454Z-f6ea8c49-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.0971 | 0.0317 | 218 | [Report](../../../categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.11 | 0.0251 | 214 | [Report](../../../categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.0966 | 0.0264 | 206 | [Report](../../../categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.112 | 0.0231 | 205 | [Report](../../../categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.381 | 0.303 | 179 | [Report](../../../categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.371 | 0.269 | 179 | [Report](../../../categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.349 | 0.268 | 178 | [Report](../../../categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.352 | 0.261 | 175 | [Report](../../../categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T200127Z-3823b319-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus-json · ik_llama.cpp | single-label · failed | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.28 | 0.0545 | 66.1 | [Report](../../../categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.355 | 0.0829 | 65.2 | [Report](../../../categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T191004Z-94fc851d-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus-json · llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.24 | 0.0451 | 73.9 | [Report](../../../categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.321 | 0.0666 | 73.5 | [Report](../../../categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b · ik_llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 18/24 | correct label 75.00% on 8 tasks, macro-F1 88.89%, accepted 75.00% | 0.161 | 0.0215 | 95.9 | [Report](../../../categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b · ik_llama.cpp | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 9/18 | exact set 50.00% on 6 tasks, macro-F1 63.89%, accepted 50.00% | 0.2 | 0.0217 | 94.8 | [Report](../../../categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b-json · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b-json · ik_llama.cpp | multi-label · failed (5 failed warmups) | 6 tasks × 3 measured attempts | 3/18 | exact set 16.67% on 6 tasks, macro-F1 22.22%, accepted 16.67% | 0.468 | 0.0581 | 82.9 | [Report](../../../categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b · llama.cpp | single-label · failed (2 failed warmups) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.332 | 0.225 | 123 | [Report](../../../categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b · llama.cpp | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 36.11%, accepted 33.33% | 0.26 | 0.153 | 138 | [Report](../../../categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b-json · llama.cpp | single-label · failed (7 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b-json · llama.cpp | multi-label · failed (5 failed warmups) | 6 tasks × 3 measured attempts | 3/18 | exact set 16.67% on 6 tasks, macro-F1 22.22%, accepted 16.67% | 0.308 | 0.0694 | 147 | [Report](../../../categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · ik_llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 88.89%, accepted 100.00% | 0.147 | 0.0408 | 175 | [Report](../../../categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · ik_llama.cpp | multi-label · failed | 6 tasks × 3 measured attempts | 15/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 0.169 | 0.0464 | 181 | [Report](../../../categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T180849Z-5a069a8e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 88.89%, accepted 100.00% | 0.142 | 0.0536 | 196 | [Report](../../../categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 0.147 | 0.04 | 206 | [Report](../../../categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T180542Z-ccd0bc82-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | rwkv7-g1m-13.3b · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | rwkv7-g1m-13.3b · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | rwkv7-g1m-13.3b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 88.89%, accepted 100.00% | 0.829 | 0.246 | 56.3 | [Report](../../../categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | rwkv7-g1m-13.3b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 94.44%, accepted 100.00% | 0.806 | 0.212 | 56.8 | [Report](../../../categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T171952Z-79112334-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T171952Z-79112334-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T171952Z-79112334-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T171952Z-79112334-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T171952Z-79112334-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T171952Z-79112334-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T171952Z-79112334-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T171952Z-79112334-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T171952Z-79112334-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T171952Z-79112334-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b-json · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T171952Z-79112334-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T171952Z-79112334-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T171952Z-79112334-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T171952Z-79112334-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T171952Z-79112334-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b-json · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T171952Z-79112334-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T171952Z-79112334-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T171952Z-79112334-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T171952Z-79112334-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T171952Z-79112334-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.519 | 0.218 | 74.5 | [Report](../../../categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.585 | 0.2 | 74 | [Report](../../../categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.516 | 0.201 | 74.1 | [Report](../../../categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.587 | 0.191 | 73.6 | [Report](../../../categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | halos-safety-reasoner · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.257 | 0.154 | 124 | [Report](../../../categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | halos-safety-reasoner · llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 0.324 | 0.189 | 113 | [Report](../../../categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | halos-safety-reasoner-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.246 | 0.143 | 114 | [Report](../../../categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | halos-safety-reasoner-json · llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 0.299 | 0.158 | 99.5 | [Report](../../../categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T170707Z-d77c98bf-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | wemm-ecom-9b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.336 | 0.204 | 112 | [Report](../../../categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | wemm-ecom-9b · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.302 | 0.147 | 122 | [Report](../../../categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | wemm-ecom-9b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.295 | 0.165 | 112 | [Report](../../../categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | wemm-ecom-9b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.325 | 0.173 | 121 | [Report](../../../categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.268 | 0.176 | 159 | [Report](../../../categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.339 | 0.173 | 181 | [Report](../../../categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.272 | 0.167 | 159 | [Report](../../../categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.36 | 0.209 | 184 | [Report](../../../categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T152310Z-ec774aea-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 2.38 | 0.25 | 8.89 | [Report](../../../categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 2.74 | 0.253 | 8.83 | [Report](../../../categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 2.39 | 0.257 | 8.85 | [Report](../../../categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 2.76 | 0.255 | 8.79 | [Report](../../../categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T140000Z-cd6de6a8-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 2.26 | 0.227 | 9.32 | [Report](../../../categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 2.6 | 0.23 | 9.29 | [Report](../../../categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 2.27 | 0.228 | 9.32 | [Report](../../../categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 2.6 | 0.232 | 9.29 | [Report](../../../categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T134436Z-287d26b4-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b · ik_llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.469 | 0.406 | 207 | [Report](../../../categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b · ik_llama.cpp | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 3/18 | exact set 16.67% on 6 tasks, macro-F1 22.22%, accepted 16.67% | 0.514 | 0.44 | 207 | [Report](../../../categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b-json · ik_llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.494 | 0.426 | 191 | [Report](../../../categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b-json · ik_llama.cpp | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 50.00%, accepted 33.33% | 0.544 | 0.455 | 191 | [Report](../../../categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T130958Z-4101ecb6-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b · llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.514 | 0.452 | 196 | [Report](../../../categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b-json · llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.505 | 0.444 | 197 | [Report](../../../categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b-json · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T130619Z-84a41162-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | inkling-2-mini-latest · ollama | single-label · failed (6 failed warmups) | 8 tasks × 3 measured attempts | 6/24 | correct label 25.00% on 8 tasks, macro-F1 27.78%, accepted 25.00% | 1.25 | 1.05 | 98.1 | [Report](../../../categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | inkling-2-mini-latest · ollama | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | inkling-2-mini-latest-json · ollama | single-label · failed (3 failed warmups) | 8 tasks × 3 measured attempts | 15/24 | correct label 62.50% on 8 tasks, macro-F1 61.11%, accepted 62.50% | 0.311 | 0.0997 | 91.8 | [Report](../../../categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | inkling-2-mini-latest-json · ollama | multi-label · failed (3 failed warmups) | 6 tasks × 3 measured attempts | 9/18 | exact set 50.00% on 6 tasks, macro-F1 52.22%, accepted 50.00% | 0.367 | 0.0953 | 93.4 | [Report](../../../categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T174447Z-f5921fa1-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-26b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.174 | 0.0818 | 146 | [Report](../../../categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-26b · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.198 | 0.0801 | 144 | [Report](../../../categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-26b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.175 | 0.084 | 145 | [Report](../../../categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-26b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.2 | 0.0852 | 144 | [Report](../../../categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | qwen3.8-27b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.774 | 0.0938 | not recorded | [Report](../../../categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | qwen3.8-27b · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.916 | 0.0891 | not recorded | [Report](../../../categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | qwen3.8-27b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.771 | 0.0862 | not recorded | [Report](../../../categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | qwen3.8-27b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.92 | 0.0904 | not recorded | [Report](../../../categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T172829Z-83a23d92-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | qwen3.8-27b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.765 | 0.102 | 39.7 | [Report](../../../categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | qwen3.8-27b · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.911 | 0.105 | 39.6 | [Report](../../../categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | qwen3.8-27b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.769 | 0.103 | 39.7 | [Report](../../../categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | qwen3.8-27b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.913 | 0.105 | 39.5 | [Report](../../../categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.593 | 0.591 | not recorded | [Report](../../../categorization/campaign-20261218T170251Z-b4f19417-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T170251Z-b4f19417-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T170251Z-b4f19417-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T170251Z-b4f19417-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T170251Z-b4f19417-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · koboldcpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.638 | 0.595 | not recorded | [Report](../../../categorization/campaign-20261218T170251Z-b4f19417-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T170251Z-b4f19417-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T170251Z-b4f19417-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T170251Z-b4f19417-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T170251Z-b4f19417-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · koboldcpp | single-label · failed (2 failed warmups) | 8 tasks × 3 measured attempts | 18/24 | correct label 75.00% on 8 tasks, macro-F1 88.89%, accepted 75.00% | 0.727 | 0.639 | not recorded | [Report](../../../categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · koboldcpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.592 | 0.592 | not recorded | [Report](../../../categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · koboldcpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.592 | 0.591 | not recorded | [Report](../../../categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.592 | 0.592 | not recorded | [Report](../../../categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · koboldcpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.592 | 0.592 | not recorded | [Report](../../../categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.592 | 0.591 | not recorded | [Report](../../../categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · koboldcpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.591 | 0.59 | not recorded | [Report](../../../categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T163631Z-76412ae5-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.592 | 0.592 | not recorded | [Report](../../../categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · koboldcpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.591 | 0.591 | not recorded | [Report](../../../categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.591 | 0.591 | not recorded | [Report](../../../categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · koboldcpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.592 | 0.592 | not recorded | [Report](../../../categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.671 | 0.591 | not recorded | [Report](../../../categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · koboldcpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 0.761 | 0.605 | not recorded | [Report](../../../categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.661 | 0.596 | not recorded | [Report](../../../categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · koboldcpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.813 | 0.602 | not recorded | [Report](../../../categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-17 | gemma4-31b-swa-compress · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.58 | 0.169 | 31.6 | [Report](../../../categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-17 | gemma4-31b-swa-compress · ik_llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 0.68 | 0.167 | 31.3 | [Report](../../../categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-17 | gemma4-31b-swa-compress-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.784 | 0.296 | 30.5 | [Report](../../../categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-17 | gemma4-31b-swa-compress-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.923 | 0.295 | 30.3 | [Report](../../../categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-15 | muse-glimmer-30b · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261215T162602Z-9a62b9e6-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261215T162602Z-9a62b9e6-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T162602Z-9a62b9e6-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261215T162602Z-9a62b9e6-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261215T162602Z-9a62b9e6-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | muse-glimmer-30b · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261215T162602Z-9a62b9e6-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261215T162602Z-9a62b9e6-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T162602Z-9a62b9e6-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261215T162602Z-9a62b9e6-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261215T162602Z-9a62b9e6-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-15 | muse-glimmer-30b · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261215T161507Z-6f415252-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261215T161507Z-6f415252-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T161507Z-6f415252-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261215T161507Z-6f415252-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261215T161507Z-6f415252-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | muse-glimmer-30b · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261215T161507Z-6f415252-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261215T161507Z-6f415252-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T161507Z-6f415252-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261215T161507Z-6f415252-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261215T161507Z-6f415252-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron3-33b · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.23 | 0.08 | 122 | [Report](../../../categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron3-33b · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.26 | 0.0769 | 123 | [Report](../../../categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron3-33b-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.24 | 0.0838 | 116 | [Report](../../../categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron3-33b-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.277 | 0.0833 | 115 | [Report](../../../categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261215T161306Z-6a0b18d1-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron3-33b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.138 | 0.0555 | 219 | [Report](../../../categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron3-33b · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.155 | 0.0541 | 215 | [Report](../../../categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron3-33b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.139 | 0.0572 | 218 | [Report](../../../categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron3-33b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.158 | 0.0557 | 215 | [Report](../../../categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron-3.5-lightning-latest · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.269 | 0.154 | 123 | [Report](../../../categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron-3.5-lightning-latest · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.33 | 0.151 | 120 | [Report](../../../categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron-3.5-lightning-latest-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.28 | 0.155 | 117 | [Report](../../../categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron-3.5-lightning-latest-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.344 | 0.156 | 115 | [Report](../../../categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261215T160844Z-fdfaca79-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron-3.5-lightning-latest · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.113 | 0.0441 | 217 | [Report](../../../categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron-3.5-lightning-latest · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.145 | 0.0474 | 214 | [Report](../../../categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron-3.5-lightning-latest-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.111 | 0.0441 | 217 | [Report](../../../categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron-3.5-lightning-latest-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.15 | 0.0466 | 213 | [Report](../../../categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261215T160713Z-c9d67684-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-15 | llama3.1-8b · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.128 | 0.0185 | 136 | [Report](../../../categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llama3.1-8b · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 3/18 | exact set 16.67% on 6 tasks, macro-F1 16.67%, accepted 16.67% | 0.126 | 0.0248 | 139 | [Report](../../../categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-15 | llama3.1-8b-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.134 | 0.0238 | 133 | [Report](../../../categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llama3.1-8b-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.226 | 0.0479 | 129 | [Report](../../../categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-15 | llama3.1-8b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.127 | 0.0198 | 138 | [Report](../../../categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llama3.1-8b · llama.cpp | multi-label · failed (5 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 36.11%, accepted 33.33% | 0.152 | 0.0152 | 135 | [Report](../../../categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-15 | llama3.1-8b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.127 | 0.0205 | 139 | [Report](../../../categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llama3.1-8b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.21 | 0.0392 | 134 | [Report](../../../categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261215T160420Z-5d030408-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-15 | gemma4-31b · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 2.14 | 0.173 | 6.71 | [Report](../../../categorization/campaign-20261215T154236Z-54888968-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261215T154236Z-54888968-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T154236Z-54888968-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261215T154236Z-54888968-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261215T154236Z-54888968-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | gemma4-31b · ik_llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 2.5 | 0.165 | 7.17 | [Report](../../../categorization/campaign-20261215T154236Z-54888968-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261215T154236Z-54888968-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T154236Z-54888968-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261215T154236Z-54888968-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261215T154236Z-54888968-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-15 | gemma4-31b-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 2.99 | 0.671 | 6.54 | [Report](../../../categorization/campaign-20261215T154236Z-54888968-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261215T154236Z-54888968-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T154236Z-54888968-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261215T154236Z-54888968-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261215T154236Z-54888968-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | gemma4-31b-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 3.28 | 0.605 | 7.39 | [Report](../../../categorization/campaign-20261215T154236Z-54888968-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261215T154236Z-54888968-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T154236Z-54888968-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261215T154236Z-54888968-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261215T154236Z-54888968-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-15 | gemma4-31b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.613 | 0.219 | 34.9 | [Report](../../../categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | gemma4-31b · llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 0.712 | 0.222 | 34.4 | [Report](../../../categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-15 | gemma4-31b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.76 | 0.325 | 34.4 | [Report](../../../categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | gemma4-31b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.883 | 0.32 | 34 | [Report](../../../categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261215T153701Z-198a409e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | laguna-xs-2.1-latest · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.146 | 0.0655 | not recorded | [Report](../../../categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | laguna-xs-2.1-latest · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.158 | 0.0652 | not recorded | [Report](../../../categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | laguna-xs-2.1-latest-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.141 | 0.0634 | not recorded | [Report](../../../categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | laguna-xs-2.1-latest-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.153 | 0.0622 | not recorded | [Report](../../../categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T235700Z-2aba7784-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | laguna-xs-2.1-latest · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.141 | 0.0703 | 208 | [Report](../../../categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | laguna-xs-2.1-latest · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.156 | 0.0708 | 209 | [Report](../../../categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | laguna-xs-2.1-latest-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.142 | 0.0709 | 208 | [Report](../../../categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | laguna-xs-2.1-latest-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.146 | 0.0655 | 208 | [Report](../../../categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T235511Z-ae21016a-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | deepseek-r1-32b · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | deepseek-r1-32b · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | deepseek-r1-32b-json · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | deepseek-r1-32b-json · lmstudio | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 3/18 | exact set 16.67% on 6 tasks, macro-F1 19.44%, accepted 16.67% | 3.82 | 3.11 | not recorded | [Report](../../../categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T232022Z-afad2d5c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | deepseek-r1-32b · ollama | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | deepseek-r1-32b · ollama | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | deepseek-r1-32b-json · ollama | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | deepseek-r1-32b-json · ollama | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T230145Z-68f64bbf-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-26b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.16 | 0.0708 | not recorded | [Report](../../../categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-26b · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.193 | 0.0789 | not recorded | [Report](../../../categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-26b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.217 | 0.117 | not recorded | [Report](../../../categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-26b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.237 | 0.12 | not recorded | [Report](../../../categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T223746Z-6ec393ef-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-26b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.136 | 0.0841 | 272 | [Report](../../../categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-26b · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.152 | 0.0873 | 245 | [Report](../../../categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-26b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.135 | 0.0821 | 255 | [Report](../../../categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-26b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.152 | 0.0836 | 242 | [Report](../../../categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | qwen3.8-27b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.375 | 0.104 | not recorded | [Report](../../../categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | qwen3.8-27b · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.407 | 0.104 | not recorded | [Report](../../../categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | qwen3.8-27b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.376 | 0.0991 | not recorded | [Report](../../../categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | qwen3.8-27b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.414 | 0.101 | not recorded | [Report](../../../categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T221740Z-6fdd2b00-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | qwen3.8-27b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.328 | 0.105 | 114 | [Report](../../../categorization/campaign-20261210T221428Z-22260891-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T221428Z-22260891-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T221428Z-22260891-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T221428Z-22260891-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T221428Z-22260891-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | qwen3.8-27b · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.387 | 0.105 | 115 | [Report](../../../categorization/campaign-20261210T221428Z-22260891-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T221428Z-22260891-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T221428Z-22260891-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T221428Z-22260891-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T221428Z-22260891-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | qwen3.8-27b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.333 | 0.109 | 116 | [Report](../../../categorization/campaign-20261210T221428Z-22260891-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T221428Z-22260891-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T221428Z-22260891-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T221428Z-22260891-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T221428Z-22260891-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | qwen3.8-27b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.379 | 0.103 | 115 | [Report](../../../categorization/campaign-20261210T221428Z-22260891-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T221428Z-22260891-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T221428Z-22260891-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T221428Z-22260891-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T221428Z-22260891-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-26b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.174 | 0.0739 | not recorded | [Report](../../../categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-26b · lmstudio | multi-label · failed (3 failed warmups) | 6 tasks × 3 measured attempts | 12/18 | exact set 50.00% on 6 tasks, macro-F1 63.89%, accepted 50.00% | 0.198 | 0.0693 | not recorded | [Report](../../../categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-26b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.243 | 0.131 | not recorded | [Report](../../../categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-26b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.349 | 0.119 | not recorded | [Report](../../../categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T215723Z-4062f655-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-26b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.182 | 0.081 | 145 | [Report](../../../categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-26b · ollama | multi-label · failed (3 failed warmups) | 6 tasks × 3 measured attempts | 9/18 | exact set 50.00% on 6 tasks, macro-F1 52.22%, accepted 50.00% | 0.196 | 0.0805 | 145 | [Report](../../../categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-26b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.172 | 0.0766 | 146 | [Report](../../../categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-26b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.209 | 0.0875 | 146 | [Report](../../../categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T215429Z-4d5f9ea1-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma3-27b · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma3-27b · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma3-27b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.699 | 0.268 | not recorded | [Report](../../../categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma3-27b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.778 | 0.256 | not recorded | [Report](../../../categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T213429Z-6bed0318-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma3-27b · ollama | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma3-27b · ollama | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma3-27b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.503 | 0.177 | 40.3 | [Report](../../../categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma3-27b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.612 | 0.179 | 39.3 | [Report](../../../categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T212911Z-0c99cb7e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | mistral-small3.1-24b · lmstudio | single-label · failed (4 failed warmups) | 8 tasks × 3 measured attempts | 12/24 | correct label 50.00% on 8 tasks, macro-F1 55.56%, accepted 50.00% | 0.359 | 0.0422 | not recorded | [Report](../../../categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | mistral-small3.1-24b · lmstudio | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 12/18 | exact set 66.67% on 6 tasks, macro-F1 74.44%, accepted 66.67% | 0.524 | 0.0373 | not recorded | [Report](../../../categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | mistral-small3.1-24b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.442 | 0.0689 | not recorded | [Report](../../../categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | mistral-small3.1-24b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.53 | 0.0454 | not recorded | [Report](../../../categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T211037Z-21cc8ace-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | mistral-small3.1-24b · ollama | single-label · failed (5 failed warmups) | 8 tasks × 3 measured attempts | 12/24 | correct label 50.00% on 8 tasks, macro-F1 55.56%, accepted 50.00% | 0.345 | 0.0466 | 49.7 | [Report](../../../categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | mistral-small3.1-24b · ollama | multi-label · failed (2 failed warmups) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 0.511 | 0.0426 | 47.7 | [Report](../../../categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | mistral-small3.1-24b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.352 | 0.0507 | 49.3 | [Report](../../../categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | mistral-small3.1-24b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.5 | 0.0453 | 47.6 | [Report](../../../categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | gpt-oss-safeguard-20b · lmstudio | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.472 | 0.405 | not recorded | [Report](../../../categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gpt-oss-safeguard-20b · lmstudio | multi-label · failed (2 failed warmups) | 6 tasks × 3 measured attempts | 12/18 | exact set 66.67% on 6 tasks, macro-F1 74.44%, accepted 66.67% | 0.58 | 0.506 | not recorded | [Report](../../../categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | gpt-oss-safeguard-20b-json · lmstudio | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.467 | 0.4 | not recorded | [Report](../../../categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gpt-oss-safeguard-20b-json · lmstudio | multi-label · failed (2 failed warmups) | 6 tasks × 3 measured attempts | 12/18 | exact set 66.67% on 6 tasks, macro-F1 74.44%, accepted 66.67% | 0.559 | 0.486 | not recorded | [Report](../../../categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T205404Z-3d647016-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | gpt-oss-safeguard-20b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.33 | 0.247 | 162 | [Report](../../../categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gpt-oss-safeguard-20b · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.402 | 0.301 | 160 | [Report](../../../categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | gpt-oss-safeguard-20b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.333 | 0.249 | 160 | [Report](../../../categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gpt-oss-safeguard-20b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.41 | 0.314 | 159 | [Report](../../../categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | kimi-vl-a3b-thinking-2506 · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | kimi-vl-a3b-thinking-2506 · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | kimi-vl-a3b-thinking-2506-json · lmstudio | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 75.00% on 8 tasks, macro-F1 77.78%, accepted 87.50% | 0.14 | 0.0423 | not recorded | [Report](../../../categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | kimi-vl-a3b-thinking-2506-json · lmstudio | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 0.16 | 0.0494 | not recorded | [Report](../../../categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | kimi-vl-a3b-thinking-2506 · ollama | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | kimi-vl-a3b-thinking-2506 · ollama | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | kimi-vl-a3b-thinking-2506-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 75.00% on 8 tasks, macro-F1 75.00%, accepted 100.00% | 0.137 | 0.0481 | 211 | [Report](../../../categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | kimi-vl-a3b-thinking-2506-json · ollama | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 0.157 | 0.0555 | 221 | [Report](../../../categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T203713Z-df0dc2dc-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | phi4-reasoning-plus · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | phi4-reasoning-plus · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | phi4-reasoning-plus-json · lmstudio | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.29 | 0.0773 | not recorded | [Report](../../../categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | phi4-reasoning-plus-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.317 | 0.0607 | not recorded | [Report](../../../categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T202632Z-b4d23cfb-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | phi4-reasoning-plus · ollama | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | phi4-reasoning-plus · ollama | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | phi4-reasoning-plus-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.331 | 0.0867 | 65.2 | [Report](../../../categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | phi4-reasoning-plus-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.392 | 0.0976 | 64 | [Report](../../../categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T201919Z-bebe44ff-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | rwkv7-g1m-13.3b · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | rwkv7-g1m-13.3b · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | rwkv7-g1m-13.3b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.767 | 0.123 | not recorded | [Report](../../../categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | rwkv7-g1m-13.3b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 94.44%, accepted 100.00% | 0.805 | 0.125 | not recorded | [Report](../../../categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T200920Z-8d6ec625-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | rwkv7-g1m-13.3b · ollama | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | rwkv7-g1m-13.3b · ollama | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | rwkv7-g1m-13.3b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.736 | 0.13 | 57 | [Report](../../../categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | rwkv7-g1m-13.3b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 94.44%, accepted 100.00% | 0.772 | 0.138 | 57.3 | [Report](../../../categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T200604Z-e9be61b9-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | ternary-bonsai-2.5-27b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.45 | 0.0904 | not recorded | [Report](../../../categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | ternary-bonsai-2.5-27b · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.538 | 0.0961 | not recorded | [Report](../../../categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | ternary-bonsai-2.5-27b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.458 | 0.0986 | not recorded | [Report](../../../categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | ternary-bonsai-2.5-27b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.538 | 0.0965 | not recorded | [Report](../../../categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T200157Z-0878f58e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | ternary-bonsai-2.5-27b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.447 | 0.0951 | 75.1 | [Report](../../../categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | ternary-bonsai-2.5-27b · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.531 | 0.0965 | 73.7 | [Report](../../../categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | ternary-bonsai-2.5-27b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.459 | 0.101 | 74.4 | [Report](../../../categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | ternary-bonsai-2.5-27b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.531 | 0.0999 | 73.4 | [Report](../../../categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T200024Z-cae8d984-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-e4b · lmstudio | single-label · failed (2 failed warmups) | 8 tasks × 3 measured attempts | 18/24 | correct label 75.00% on 8 tasks, macro-F1 88.89%, accepted 75.00% | 0.131 | 0.039 | not recorded | [Report](../../../categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-e4b · lmstudio | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 3/18 | exact set 16.67% on 6 tasks, macro-F1 16.67%, accepted 16.67% | 0.126 | 0.0369 | not recorded | [Report](../../../categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-e4b-json · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 3/24 | correct label 12.50% on 8 tasks, macro-F1 11.11%, accepted 12.50% | 0.235 | 0.0962 | not recorded | [Report](../../../categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-e4b-json · lmstudio | multi-label · failed (5 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 36.11%, accepted 33.33% | 0.304 | 0.08 | not recorded | [Report](../../../categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-e4b · ollama | single-label · failed (4 failed warmups) | 8 tasks × 3 measured attempts | 12/24 | correct label 50.00% on 8 tasks, macro-F1 66.67%, accepted 50.00% | 0.138 | 0.0525 | 154 | [Report](../../../categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-e4b · ollama | multi-label · failed (5 failed warmups) | 6 tasks × 3 measured attempts | 3/18 | exact set 16.67% on 6 tasks, macro-F1 16.67%, accepted 16.67% | 0.137 | 0.0505 | 152 | [Report](../../../categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-e4b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.157 | 0.057 | 153 | [Report](../../../categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-e4b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.185 | 0.0715 | 152 | [Report](../../../categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T195112Z-b8a94d70-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | halos-safety-reasoner · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.148 | 0.0456 | not recorded | [Report](../../../categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | halos-safety-reasoner · lmstudio | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 0.165 | 0.0414 | not recorded | [Report](../../../categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | halos-safety-reasoner-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.146 | 0.0425 | not recorded | [Report](../../../categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | halos-safety-reasoner-json · lmstudio | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 0.167 | 0.0403 | not recorded | [Report](../../../categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | halos-safety-reasoner · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.146 | 0.0515 | 131 | [Report](../../../categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | halos-safety-reasoner · ollama | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 0.171 | 0.0578 | 124 | [Report](../../../categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | halos-safety-reasoner-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.154 | 0.0528 | 128 | [Report](../../../categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | halos-safety-reasoner-json · ollama | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 0.171 | 0.0527 | 125 | [Report](../../../categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | wemm-ecom-9b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.163 | 0.0441 | not recorded | [Report](../../../categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | wemm-ecom-9b · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.194 | 0.0457 | not recorded | [Report](../../../categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | wemm-ecom-9b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.163 | 0.0419 | not recorded | [Report](../../../categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | wemm-ecom-9b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.194 | 0.043 | not recorded | [Report](../../../categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T194151Z-f66565cc-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | wemm-ecom-9b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.162 | 0.0515 | 129 | [Report](../../../categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | wemm-ecom-9b · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.194 | 0.0551 | 125 | [Report](../../../categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | wemm-ecom-9b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.171 | 0.0551 | 128 | [Report](../../../categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | wemm-ecom-9b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.195 | 0.0535 | 124 | [Report](../../../categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T194052Z-baa2dbd3-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | dr-tulu2-4b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.117 | 0.0371 | not recorded | [Report](../../../categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | dr-tulu2-4b · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.211 | 0.0361 | not recorded | [Report](../../../categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | dr-tulu2-4b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.117 | 0.0375 | not recorded | [Report](../../../categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | dr-tulu2-4b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.215 | 0.0411 | not recorded | [Report](../../../categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T193233Z-ac4dd7af-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | dr-tulu2-4b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.125 | 0.0476 | 205 | [Report](../../../categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | dr-tulu2-4b · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.21 | 0.0469 | 195 | [Report](../../../categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | dr-tulu2-4b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.125 | 0.0499 | 201 | [Report](../../../categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | dr-tulu2-4b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.217 | 0.0517 | 195 | [Report](../../../categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron-3-nano-30b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.872 | 0.115 | not recorded | [Report](../../../categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron-3-nano-30b · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 0.973 | 0.112 | not recorded | [Report](../../../categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron-3-nano-30b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.843 | 0.112 | not recorded | [Report](../../../categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron-3-nano-30b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 0.976 | 0.111 | not recorded | [Report](../../../categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T192155Z-9665d025-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron-3-nano-30b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.34 | 0.0689 | 70 | [Report](../../../categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron-3-nano-30b · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 0.377 | 0.0685 | 70.7 | [Report](../../../categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron-3-nano-30b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.332 | 0.071 | 70.5 | [Report](../../../categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron-3-nano-30b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 0.38 | 0.0721 | 69.3 | [Report](../../../categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T191815Z-85d5ad77-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | inkling-2-mini-latest · lmstudio | single-label · failed (7 failed warmups) | 8 tasks × 3 measured attempts | 3/24 | correct label 12.50% on 8 tasks, macro-F1 11.11%, accepted 12.50% | 1.32 | 1.13 | not recorded | [Report](../../../categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | inkling-2-mini-latest · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | inkling-2-mini-latest-json · lmstudio | single-label · failed (7 failed warmups) | 8 tasks × 3 measured attempts | 3/24 | correct label 12.50% on 8 tasks, macro-F1 11.11%, accepted 12.50% | 1.33 | 1.13 | not recorded | [Report](../../../categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | inkling-2-mini-latest-json · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | inkling-2-mini-latest · ollama | single-label · failed (6 failed warmups) | 8 tasks × 3 measured attempts | 6/24 | correct label 25.00% on 8 tasks, macro-F1 27.78%, accepted 25.00% | 0.959 | 0.84 | 127 | [Report](../../../categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | inkling-2-mini-latest · ollama | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | inkling-2-mini-latest-json · ollama | single-label · failed (4 failed warmups) | 8 tasks × 3 measured attempts | 12/24 | correct label 50.00% on 8 tasks, macro-F1 44.44%, accepted 50.00% | 0.3 | 0.0997 | 100 | [Report](../../../categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | inkling-2-mini-latest-json · ollama | multi-label · failed (3 failed warmups) | 6 tasks × 3 measured attempts | 9/18 | exact set 50.00% on 6 tasks, macro-F1 52.22%, accepted 50.00% | 0.337 | 0.102 | 107 | [Report](../../../categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | gpt-oss-20b · lmstudio | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.474 | 0.407 | not recorded | [Report](../../../categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gpt-oss-20b · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | gpt-oss-20b-json · lmstudio | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.49 | 0.423 | not recorded | [Report](../../../categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gpt-oss-20b-json · lmstudio | multi-label · failed (5 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T185627Z-86aa7172-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | gpt-oss-20b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.2 | 0.136 | 205 | [Report](../../../categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gpt-oss-20b · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.319 | 0.24 | 202 | [Report](../../../categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | gpt-oss-20b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.209 | 0.145 | 203 | [Report](../../../categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gpt-oss-20b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.315 | 0.236 | 201 | [Report](../../../categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | muse-glimmer-30b · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | muse-glimmer-30b · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron3-33b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 12.3 | 0.669 | not recorded | [Report](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron3-33b · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 14.7 | 0.674 | not recorded | [Report](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron3-33b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 11.4 | 0.623 | not recorded | [Report](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron3-33b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 14.5 | 0.667 | not recorded | [Report](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron-3.5-lightning-latest · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 8.09 | 0.0461 | not recorded | [Report](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron-3.5-lightning-latest · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 13.7 | 0.0468 | not recorded | [Report](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron-3.5-lightning-latest-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 8.68 | 0.0434 | not recorded | [Report](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron-3.5-lightning-latest-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 13.6 | 0.0474 | not recorded | [Report](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | llama3.1-8b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.129 | 0.0177 | not recorded | [Report](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | llama3.1-8b · lmstudio | multi-label · failed (5 failed warmups) | 6 tasks × 3 measured attempts | 3/18 | exact set 16.67% on 6 tasks, macro-F1 16.67%, accepted 16.67% | 0.125 | 0.0232 | not recorded | [Report](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | llama3.1-8b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.128 | 0.0177 | not recorded | [Report](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | llama3.1-8b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.224 | 0.044 | not recorded | [Report](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-31b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.625 | 0.234 | not recorded | [Report](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-31b · lmstudio | multi-label · failed | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 0.732 | 0.228 | not recorded | [Report](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-31b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.797 | 0.341 | not recorded | [Report](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-31b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.909 | 0.333 | not recorded | [Report](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-06 | muse-glimmer-30b · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | muse-glimmer-30b · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-06 | nemotron3-33b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.816 | 0.111 | not recorded | [Report](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | nemotron3-33b · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.98 | 0.105 | not recorded | [Report](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-06 | nemotron3-33b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.82 | 0.111 | not recorded | [Report](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | nemotron3-33b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.973 | 0.109 | not recorded | [Report](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-06 | nemotron-3.5-lightning-latest · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.591 | 0.0437 | not recorded | [Report](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | nemotron-3.5-lightning-latest · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.861 | 0.0456 | not recorded | [Report](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-06 | nemotron-3.5-lightning-latest-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.581 | 0.0435 | not recorded | [Report](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | nemotron-3.5-lightning-latest-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.861 | 0.0466 | not recorded | [Report](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-06 | llama3.1-8b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.157 | 0.0225 | not recorded | [Report](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | llama3.1-8b · lmstudio | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 36.11%, accepted 33.33% | 0.198 | 0.0284 | not recorded | [Report](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-06 | llama3.1-8b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.16 | 0.0188 | not recorded | [Report](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | llama3.1-8b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.266 | 0.047 | not recorded | [Report](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-06 | gemma4-31b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.727 | 0.25 | not recorded | [Report](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | gemma4-31b · lmstudio | multi-label · failed | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 0.895 | 0.263 | not recorded | [Report](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-06 | gemma4-31b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.951 | 0.392 | not recorded | [Report](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | gemma4-31b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 1.19 | 0.392 | not recorded | [Report](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-03 | llama3.1-8b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.128 | 0.0235 | 145 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | llama3.1-8b · ollama | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.171 | 0.0196 | 139 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-03 | llama3.1-8b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.131 | 0.0292 | 142 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | llama3.1-8b-json · ollama | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.176 | 0.0302 | 139 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron-3.5-lightning-latest · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.149 | 0.0528 | 155 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron-3.5-lightning-latest · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.182 | 0.0514 | 159 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron-3.5-lightning-latest-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.165 | 0.0577 | 138 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron-3.5-lightning-latest-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.206 | 0.0663 | 152 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron3-33b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.253 | 0.0758 | 96.7 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron3-33b · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.302 | 0.0873 | 97.1 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron3-33b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.231 | 0.0726 | 95 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron3-33b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.261 | 0.0736 | 96.5 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-02 | gemma4-31b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.609 | 0.211 | 35.2 | [Report](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | gemma4-31b · ollama | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.698 | 0.21 | 34.8 | [Report](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-02 | gemma4-31b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.582 | 0.21 | 35.4 | [Report](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | gemma4-31b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.71 | 0.223 | 34.8 | [Report](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-02 | muse-glimmer-30b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 2.52 | 2.22 | 39.2 | [Report](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | muse-glimmer-30b · ollama | multi-label · failed (2 failed warmups) | 6 tasks × 3 measured attempts | 12/18 | exact set 66.67% on 6 tasks, macro-F1 68.89%, accepted 66.67% | 3.05 | 2.73 | 39.2 | [Report](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/raw/measurements.jsonl.gz) |
