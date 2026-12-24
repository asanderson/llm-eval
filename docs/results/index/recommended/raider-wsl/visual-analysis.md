# visual-analysis on raider-wsl

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-24 · muse-glimmer-1.5-30b-effort-low on ik_llama.cpp. 5 tasks × 2 measured attempts. 10/10 measured requests completed. exact task 100.00% on 5 tasks, valid format 100.00%.

[Report](../../../visual-analysis/campaign-20261224T032414Z-aa1b3092-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261224T032414Z-aa1b3092-visualanalysis-visual-analysis-1/resolved-config.json) · [CSV](../../../visual-analysis/campaign-20261224T032414Z-aa1b3092-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261224T032414Z-aa1b3092-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz)

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](visual-analysis.json).

For the newest listed job (ik_llama.cpp-muse-glimmer-1.5-30b-effort-low) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261224T032414Z-aa1b3092-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-ced2ba920444
```

<details><summary>Copy the input command for another job</summary>

2026-12-24 · muse-glimmer-1.5-30b-effort-low-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261224T032414Z-aa1b3092-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-7952f70b5293
```

2026-12-24 · muse-glimmer-1.5-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261224T015913Z-7cb0d09e-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-bde8d873dabd
```

2026-12-24 · muse-glimmer-1.5-30b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261224T015913Z-7cb0d09e-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-eaeb4e3c4dd8
```

2026-12-24 · muse-glimmer-1.5-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261224T014451Z-9c2d0c22-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-c290aff9a887
```

2026-12-24 · muse-glimmer-1.5-30b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261224T014451Z-9c2d0c22-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-4ff7c1d8bc6d
```

2026-12-23 · muse-glimmer-1.5-30b-effort-low · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T213424Z-f0d2f8de-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-7b893f606c31
```

2026-12-23 · muse-glimmer-1.5-30b-effort-low-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T213424Z-f0d2f8de-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-900de721497c
```

2026-12-23 · muse-glimmer-1.5-30b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T200627Z-2fc3cf1e-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-5ece498b7481
```

2026-12-23 · muse-glimmer-1.5-30b-json · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T200627Z-2fc3cf1e-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-c6fc856c777f
```

2026-12-23 · muse-glimmer-1.5-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T193446Z-87844c87-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-b667f463f69a
```

2026-12-23 · muse-glimmer-1.5-30b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T193446Z-87844c87-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-e9ecb0f48ad8
```

2026-12-23 · medgemma2-e4b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T165722Z-66b5516c-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-a8cffeb2399f
```

2026-12-23 · medgemma2-e4b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T165722Z-66b5516c-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-8aef1789ab83
```

2026-12-23 · gemma4-26b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T143645Z-6ad55322-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-a6e0fda2a9ab
```

2026-12-23 · gemma4-26b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T143645Z-6ad55322-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-5e0d947fc4cd
```

2026-12-23 · gemma4-26b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T143225Z-98618462-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-807833cbef73
```

2026-12-23 · gemma4-26b-json · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T143225Z-98618462-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-a8fa950da679
```

2026-12-23 · gemma4-26b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T142353Z-66da2b3e-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-88f53436b00b
```

2026-12-23 · gemma4-26b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T142353Z-66da2b3e-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-296136743a90
```

2026-12-23 · gemma4-26b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T142015Z-166228b9-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-f2226e5d89f2
```

2026-12-23 · gemma4-26b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T142015Z-166228b9-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-80a8847613a1
```

2026-12-23 · medgemma2-26b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T140701Z-0cdc5f19-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-e0e2b1a7f4ea
```

2026-12-23 · medgemma2-26b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T140701Z-0cdc5f19-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-6c02679353b9
```

2026-12-23 · medgemma2-26b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T140212Z-af86b65b-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-6f6cf512693f
```

2026-12-23 · medgemma2-26b-json · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T140212Z-af86b65b-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-bb5f8c405666
```

2026-12-23 · medgemma2-26b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T135333Z-16a64faa-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-002436b970cf
```

2026-12-23 · medgemma2-26b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T135333Z-16a64faa-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-a1b959b37969
```

2026-12-23 · medgemma2-26b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T134936Z-a56e7c5f-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-74aceeca1d7b
```

2026-12-23 · medgemma2-26b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T134936Z-a56e7c5f-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-63964871c1e3
```

2026-12-23 · qwen3.8-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T133457Z-7ac9922a-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-2aaf2029bf62
```

2026-12-23 · qwen3.8-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T133457Z-7ac9922a-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-d622afcb43a2
```

2026-12-23 · qwen3.8-27b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T132749Z-65fe9188-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-40dd45bf1e14
```

2026-12-23 · qwen3.8-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T132749Z-65fe9188-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-1dac9143a133
```

2026-12-23 · qwen3.8-27b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T131708Z-4256dc38-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-39677bc63be3
```

2026-12-23 · qwen3.8-27b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T131708Z-4256dc38-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-b9d139e73f42
```

2026-12-23 · qwen3.8-27b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T131022Z-0365f1c2-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-7191e39826ba
```

2026-12-23 · qwen3.8-27b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T131022Z-0365f1c2-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-a3152c4f521c
```

2026-12-23 · gemma3-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T124747Z-133d1d2b-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-2f77bc6e06d3
```

2026-12-23 · gemma3-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T124747Z-133d1d2b-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-2a0ac6989b85
```

2026-12-23 · gemma3-27b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T124026Z-20834952-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-d9cd9b8346e1
```

2026-12-23 · gemma3-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T124026Z-20834952-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-c86503113d01
```

2026-12-23 · gemma3-27b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T122928Z-613064ae-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-8963b6bf850d
```

2026-12-23 · gemma3-27b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T122928Z-613064ae-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-2e946280bd5c
```

2026-12-23 · gemma3-27b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T121526Z-f11d0245-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-b5396015f004
```

2026-12-23 · gemma3-27b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T121526Z-f11d0245-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-a85d8a68f07e
```

2026-12-23 · mistral-small3.1-24b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T114621Z-df87c9f2-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-510b0461fdf4
```

2026-12-23 · mistral-small3.1-24b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T114621Z-df87c9f2-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-c394090ff1bd
```

2026-12-23 · mistral-small3.1-24b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T113955Z-b3732802-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-d84e7b116c0e
```

2026-12-23 · mistral-small3.1-24b-json · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T113955Z-b3732802-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-6930f3a371f2
```

2026-12-23 · mistral-small3.1-24b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T113021Z-a3ebf182-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-94b9f59fa55f
```

2026-12-23 · mistral-small3.1-24b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T113021Z-a3ebf182-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-d8f2ea6dc6bb
```

2026-12-23 · mistral-small3.1-24b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T112428Z-d14140fe-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-92706ff4f1d1
```

2026-12-23 · mistral-small3.1-24b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T112428Z-d14140fe-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-01820ba43de8
```

2026-12-23 · medgemma2-e4b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T110114Z-bce315c7-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-a9088b897693
```

2026-12-23 · medgemma2-e4b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T110114Z-bce315c7-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-f80bb8ce0161
```

2026-12-20 · medgemma2-e4b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T185851Z-d45375ab-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-a8cffeb2399f
```

2026-12-20 · medgemma2-e4b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T185851Z-d45375ab-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-8aef1789ab83
```

2026-12-20 · medgemma2-e4b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T185230Z-7e890d92-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-e2f8533d3568
```

2026-12-20 · medgemma2-e4b-json · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T185230Z-7e890d92-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-093918ded06a
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T183245Z-80e75e85-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-45c21d7299d7
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T183245Z-80e75e85-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-4ba75677bcf9
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T182148Z-39594b2b-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-9b2d77869f72
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T182148Z-39594b2b-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-93f0b0688dfc
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T181707Z-f5bcb98f-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-a2f5dd6be057
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T181707Z-f5bcb98f-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-a0e82d17d6b2
```

2026-12-20 · inkling-2-mini-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T161307Z-f2ae26fb-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-698cacb34cb9
```

2026-12-20 · inkling-2-mini-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T161307Z-f2ae26fb-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-27cacf5f0fc5
```

2026-12-20 · inkling-2-mini-latest · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T160151Z-604842de-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-360a0e692b41
```

2026-12-20 · inkling-2-mini-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T160151Z-604842de-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-3dfbb39b535b
```

2026-12-20 · inkling-2-mini-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T155031Z-98b609b9-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-5f4f5c1b5828
```

2026-12-20 · inkling-2-mini-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T155031Z-98b609b9-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-8be678af3890
```

2026-12-20 · inkling-2-mini-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T154025Z-19b7922f-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-5d21e0a799c6
```

2026-12-20 · inkling-2-mini-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T154025Z-19b7922f-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-44bce688c0a1
```

2026-12-19 · gemma4-31b-swa-compress · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261219T014822Z-7b206549-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-cfffedcae3c8
```

2026-12-19 · nemotron3-33b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261219T012442Z-951c1322-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-8842755d14bb
```

2026-12-19 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261219T012318Z-4914542f-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-7b51d95e10a5
```

2026-12-19 · muse-glimmer-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261219T012046Z-6a474593-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-87beda8cabd6
```

2026-12-19 · gemma3-12b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261219T011909Z-57c7c101-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-86da8e7b3e2d
```

2026-12-19 · gemma3-12b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261219T011909Z-57c7c101-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-33c312afa300
```

2026-12-19 · granite3.2-vision-2b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261219T011755Z-e5cb219d-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-807885d9d414
```

2026-12-19 · granite3.2-vision-2b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261219T000942Z-1c9d64c5-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-7fce5094d13d
```

2026-12-19 · gemma3-12b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261219T000815Z-452b358c-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-79e6c8ba836e
```

2026-12-19 · gemma3-12b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261219T000815Z-452b358c-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-56bb7aca6506
```

2026-12-19 · muse-glimmer-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261219T000656Z-ac93df22-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-667db5b62ed6
```

2026-12-18 · nemotron3-33b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T233131Z-5cdf1057-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-3d09aaf966f5
```

2026-12-18 · gemma4-31b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T231241Z-6068b05b-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-391eac914092
```

2026-12-18 · granite3.2-vision-2b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T230153Z-3dc73601-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-da9f9e9c12e2
```

2026-12-18 · granite3.2-vision-2b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T230107Z-fec4c827-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-0035e0fb9f51
```

2026-12-18 · gemma3-12b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T230004Z-ea077309-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-785ae3e0a734
```

2026-12-18 · gemma3-12b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T230004Z-ea077309-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-e3c63b5d9e42
```

2026-12-18 · gemma3-12b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T225859Z-639c49cc-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-dd413893066e
```

2026-12-18 · gemma3-12b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T225859Z-639c49cc-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-9c29e7c584d8
```

2026-12-18 · muse-glimmer-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T224543Z-11c63cdd-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-7d56040a78ff
```

2026-12-18 · nemotron3-33b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T223131Z-96c0a12a-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-bcb86c0b4520
```

2026-12-18 · gemma4-31b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T221601Z-8beccb74-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-1a78ed272536
```

2026-12-18 · gemma4-31b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T215320Z-9904acaf-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-e69615aff628
```

2026-12-18 · nemotron3-33b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T213820Z-72a901cc-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-c693d1f8938e
```

2026-12-18 · gemma4-31b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T210641Z-3f4c7eec-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-94e6d3310ec5
```

2026-12-18 · muse-glimmer-30b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T204641Z-f3741360-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-877d6746fbe8
```

2026-12-18 · gemma3-12b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T203935Z-0254cdc4-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-0bc3a7bae9ae
```

2026-12-18 · gemma3-12b-json · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T203935Z-0254cdc4-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-93542168211d
```

2026-12-18 · granite3.2-vision-2b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T203247Z-6abf03ce-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-4d072a249588
```

</details>

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Task quality | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-24 | muse-glimmer-1.5-30b-effort-low · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 2.45 | 1.91 | 41 | [Report](../../../visual-analysis/campaign-20261224T032414Z-aa1b3092-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261224T032414Z-aa1b3092-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261224T032414Z-aa1b3092-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261224T032414Z-aa1b3092-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261224T032414Z-aa1b3092-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-effort-low-json · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 1.07 | 0.298 | 38 | [Report](../../../visual-analysis/campaign-20261224T032414Z-aa1b3092-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261224T032414Z-aa1b3092-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261224T032414Z-aa1b3092-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261224T032414Z-aa1b3092-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261224T032414Z-aa1b3092-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b · koboldcpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.657 | 0.523 | not recorded | [Report](../../../visual-analysis/campaign-20261224T015913Z-7cb0d09e-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261224T015913Z-7cb0d09e-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261224T015913Z-7cb0d09e-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261224T015913Z-7cb0d09e-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261224T015913Z-7cb0d09e-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-json · koboldcpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.667 | 0.523 | not recorded | [Report](../../../visual-analysis/campaign-20261224T015913Z-7cb0d09e-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261224T015913Z-7cb0d09e-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261224T015913Z-7cb0d09e-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261224T015913Z-7cb0d09e-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261224T015913Z-7cb0d09e-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 60.00% on 5 tasks, valid format 60.00% | 4.61 | 4.21 | 40.7 | [Report](../../../visual-analysis/campaign-20261224T014451Z-9c2d0c22-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261224T014451Z-9c2d0c22-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261224T014451Z-9c2d0c22-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261224T014451Z-9c2d0c22-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261224T014451Z-9c2d0c22-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-json · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 1.17 | 0.31 | 38.1 | [Report](../../../visual-analysis/campaign-20261224T014451Z-9c2d0c22-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261224T014451Z-9c2d0c22-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261224T014451Z-9c2d0c22-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261224T014451Z-9c2d0c22-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261224T014451Z-9c2d0c22-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-effort-low · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 2.68 | 2.23 | 41.4 | [Report](../../../visual-analysis/campaign-20261223T213424Z-f0d2f8de-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T213424Z-f0d2f8de-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T213424Z-f0d2f8de-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T213424Z-f0d2f8de-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T213424Z-f0d2f8de-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-effort-low-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 2.68 | 2.22 | 41.4 | [Report](../../../visual-analysis/campaign-20261223T213424Z-f0d2f8de-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T213424Z-f0d2f8de-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T213424Z-f0d2f8de-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T213424Z-f0d2f8de-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T213424Z-f0d2f8de-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 2.49 | 1.85 | 41.5 | [Report](../../../visual-analysis/campaign-20261223T200627Z-2fc3cf1e-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T200627Z-2fc3cf1e-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T200627Z-2fc3cf1e-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T200627Z-2fc3cf1e-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T200627Z-2fc3cf1e-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 2.49 | 1.85 | 41.5 | [Report](../../../visual-analysis/campaign-20261223T200627Z-2fc3cf1e-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T200627Z-2fc3cf1e-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T200627Z-2fc3cf1e-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T200627Z-2fc3cf1e-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T200627Z-2fc3cf1e-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 60.00% on 5 tasks, valid format 60.00% | 4.75 | 3.69 | 41 | [Report](../../../visual-analysis/campaign-20261223T193446Z-87844c87-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T193446Z-87844c87-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T193446Z-87844c87-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T193446Z-87844c87-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T193446Z-87844c87-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 60.00% on 5 tasks, valid format 60.00% | 4.75 | 3.69 | 41 | [Report](../../../visual-analysis/campaign-20261223T193446Z-87844c87-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T193446Z-87844c87-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T193446Z-87844c87-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T193446Z-87844c87-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T193446Z-87844c87-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.198 | 0.0443 | not recorded | [Report](../../../visual-analysis/campaign-20261223T165722Z-66b5516c-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T165722Z-66b5516c-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T165722Z-66b5516c-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T165722Z-66b5516c-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T165722Z-66b5516c-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.364 | 0.0909 | not recorded | [Report](../../../visual-analysis/campaign-20261223T165722Z-66b5516c-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T165722Z-66b5516c-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T165722Z-66b5516c-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T165722Z-66b5516c-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T165722Z-66b5516c-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.216 | 0.0731 | not recorded | [Report](../../../visual-analysis/campaign-20261223T143645Z-6ad55322-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T143645Z-6ad55322-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T143645Z-6ad55322-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T143645Z-6ad55322-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T143645Z-6ad55322-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.268 | 0.104 | not recorded | [Report](../../../visual-analysis/campaign-20261223T143645Z-6ad55322-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T143645Z-6ad55322-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T143645Z-6ad55322-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T143645Z-6ad55322-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T143645Z-6ad55322-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.21 | 0.0685 | 146 | [Report](../../../visual-analysis/campaign-20261223T143225Z-98618462-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T143225Z-98618462-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T143225Z-98618462-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T143225Z-98618462-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T143225Z-98618462-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.208 | 0.061 | 144 | [Report](../../../visual-analysis/campaign-20261223T143225Z-98618462-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T143225Z-98618462-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T143225Z-98618462-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T143225Z-98618462-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T143225Z-98618462-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.16 | 0.0267 | 159 | [Report](../../../visual-analysis/campaign-20261223T142353Z-66da2b3e-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T142353Z-66da2b3e-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T142353Z-66da2b3e-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T142353Z-66da2b3e-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T142353Z-66da2b3e-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.2 | 0.06 | 163 | [Report](../../../visual-analysis/campaign-20261223T142353Z-66da2b3e-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T142353Z-66da2b3e-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T142353Z-66da2b3e-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T142353Z-66da2b3e-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T142353Z-66da2b3e-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.184 | 0.0591 | 171 | [Report](../../../visual-analysis/campaign-20261223T142015Z-166228b9-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T142015Z-166228b9-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T142015Z-166228b9-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T142015Z-166228b9-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T142015Z-166228b9-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.25 | 0.0951 | 168 | [Report](../../../visual-analysis/campaign-20261223T142015Z-166228b9-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T142015Z-166228b9-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T142015Z-166228b9-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T142015Z-166228b9-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T142015Z-166228b9-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 0.235 | 0.0713 | not recorded | [Report](../../../visual-analysis/campaign-20261223T140701Z-0cdc5f19-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T140701Z-0cdc5f19-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T140701Z-0cdc5f19-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T140701Z-0cdc5f19-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T140701Z-0cdc5f19-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.345 | 0.108 | not recorded | [Report](../../../visual-analysis/campaign-20261223T140701Z-0cdc5f19-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T140701Z-0cdc5f19-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T140701Z-0cdc5f19-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T140701Z-0cdc5f19-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T140701Z-0cdc5f19-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 0.208 | 0.0678 | 150 | [Report](../../../visual-analysis/campaign-20261223T140212Z-af86b65b-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T140212Z-af86b65b-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T140212Z-af86b65b-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T140212Z-af86b65b-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T140212Z-af86b65b-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.204 | 0.0612 | 148 | [Report](../../../visual-analysis/campaign-20261223T140212Z-af86b65b-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T140212Z-af86b65b-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T140212Z-af86b65b-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T140212Z-af86b65b-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T140212Z-af86b65b-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.197 | 0.0263 | 140 | [Report](../../../visual-analysis/campaign-20261223T135333Z-16a64faa-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T135333Z-16a64faa-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T135333Z-16a64faa-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T135333Z-16a64faa-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T135333Z-16a64faa-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.277 | 0.0636 | 140 | [Report](../../../visual-analysis/campaign-20261223T135333Z-16a64faa-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T135333Z-16a64faa-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T135333Z-16a64faa-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T135333Z-16a64faa-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T135333Z-16a64faa-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 40.00% | 0.286 | 0.0599 | 146 | [Report](../../../visual-analysis/campaign-20261223T134936Z-a56e7c5f-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T134936Z-a56e7c5f-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T134936Z-a56e7c5f-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T134936Z-a56e7c5f-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T134936Z-a56e7c5f-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.282 | 0.0832 | 147 | [Report](../../../visual-analysis/campaign-20261223T134936Z-a56e7c5f-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T134936Z-a56e7c5f-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T134936Z-a56e7c5f-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T134936Z-a56e7c5f-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T134936Z-a56e7c5f-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 40.00% | 0.831 | 0.109 | not recorded | [Report](../../../visual-analysis/campaign-20261223T133457Z-7ac9922a-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T133457Z-7ac9922a-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T133457Z-7ac9922a-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T133457Z-7ac9922a-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T133457Z-7ac9922a-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.751 | 0.129 | not recorded | [Report](../../../visual-analysis/campaign-20261223T133457Z-7ac9922a-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T133457Z-7ac9922a-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T133457Z-7ac9922a-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T133457Z-7ac9922a-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T133457Z-7ac9922a-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 40.00% | 0.652 | 0.101 | 39.8 | [Report](../../../visual-analysis/campaign-20261223T132749Z-65fe9188-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T132749Z-65fe9188-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T132749Z-65fe9188-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T132749Z-65fe9188-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T132749Z-65fe9188-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.723 | 0.115 | 39.6 | [Report](../../../visual-analysis/campaign-20261223T132749Z-65fe9188-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T132749Z-65fe9188-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T132749Z-65fe9188-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T132749Z-65fe9188-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T132749Z-65fe9188-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 40.00% | 0.876 | 0.13 | 38.6 | [Report](../../../visual-analysis/campaign-20261223T131708Z-4256dc38-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T131708Z-4256dc38-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T131708Z-4256dc38-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T131708Z-4256dc38-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T131708Z-4256dc38-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.987 | 0.218 | 33.9 | [Report](../../../visual-analysis/campaign-20261223T131708Z-4256dc38-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T131708Z-4256dc38-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T131708Z-4256dc38-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T131708Z-4256dc38-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T131708Z-4256dc38-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 40.00% | 0.667 | 0.103 | 39.8 | [Report](../../../visual-analysis/campaign-20261223T131022Z-0365f1c2-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T131022Z-0365f1c2-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T131022Z-0365f1c2-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T131022Z-0365f1c2-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T131022Z-0365f1c2-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.716 | 0.114 | 39.7 | [Report](../../../visual-analysis/campaign-20261223T131022Z-0365f1c2-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T131022Z-0365f1c2-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T131022Z-0365f1c2-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T131022Z-0365f1c2-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T131022Z-0365f1c2-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 0.75 | 0.201 | not recorded | [Report](../../../visual-analysis/campaign-20261223T124747Z-133d1d2b-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T124747Z-133d1d2b-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T124747Z-133d1d2b-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T124747Z-133d1d2b-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T124747Z-133d1d2b-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.74 | 0.184 | not recorded | [Report](../../../visual-analysis/campaign-20261223T124747Z-133d1d2b-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T124747Z-133d1d2b-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T124747Z-133d1d2b-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T124747Z-133d1d2b-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T124747Z-133d1d2b-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.729 | 0.201 | 38.7 | [Report](../../../visual-analysis/campaign-20261223T124026Z-20834952-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T124026Z-20834952-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T124026Z-20834952-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T124026Z-20834952-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T124026Z-20834952-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.726 | 0.176 | 38.5 | [Report](../../../visual-analysis/campaign-20261223T124026Z-20834952-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T124026Z-20834952-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T124026Z-20834952-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T124026Z-20834952-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T124026Z-20834952-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.651 | 0.0529 | 35 | [Report](../../../visual-analysis/campaign-20261223T122928Z-613064ae-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T122928Z-613064ae-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T122928Z-613064ae-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T122928Z-613064ae-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T122928Z-613064ae-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.652 | 0.0501 | 34.9 | [Report](../../../visual-analysis/campaign-20261223T122928Z-613064ae-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T122928Z-613064ae-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T122928Z-613064ae-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T122928Z-613064ae-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T122928Z-613064ae-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.729 | 0.184 | 38.5 | [Report](../../../visual-analysis/campaign-20261223T121526Z-f11d0245-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T121526Z-f11d0245-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T121526Z-f11d0245-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T121526Z-f11d0245-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T121526Z-f11d0245-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.713 | 0.169 | 38.6 | [Report](../../../visual-analysis/campaign-20261223T121526Z-f11d0245-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T121526Z-f11d0245-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T121526Z-f11d0245-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T121526Z-f11d0245-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T121526Z-f11d0245-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 60.00% on 5 tasks, valid format 60.00% | 0.622 | 0.0383 | not recorded | [Report](../../../visual-analysis/campaign-20261223T114621Z-df87c9f2-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T114621Z-df87c9f2-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T114621Z-df87c9f2-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T114621Z-df87c9f2-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T114621Z-df87c9f2-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.622 | 0.0549 | not recorded | [Report](../../../visual-analysis/campaign-20261223T114621Z-df87c9f2-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T114621Z-df87c9f2-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T114621Z-df87c9f2-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T114621Z-df87c9f2-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T114621Z-df87c9f2-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.485 | 0.0342 | 47.9 | [Report](../../../visual-analysis/campaign-20261223T113955Z-b3732802-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T113955Z-b3732802-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T113955Z-b3732802-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T113955Z-b3732802-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T113955Z-b3732802-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.498 | 0.0356 | 47.4 | [Report](../../../visual-analysis/campaign-20261223T113955Z-b3732802-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T113955Z-b3732802-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T113955Z-b3732802-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T113955Z-b3732802-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T113955Z-b3732802-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 0.612 | 0.0309 | 46.5 | [Report](../../../visual-analysis/campaign-20261223T113021Z-a3ebf182-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T113021Z-a3ebf182-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T113021Z-a3ebf182-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T113021Z-a3ebf182-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T113021Z-a3ebf182-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.655 | 0.0337 | 43.4 | [Report](../../../visual-analysis/campaign-20261223T113021Z-a3ebf182-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T113021Z-a3ebf182-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T113021Z-a3ebf182-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T113021Z-a3ebf182-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T113021Z-a3ebf182-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 0.607 | 0.0302 | 47.1 | [Report](../../../visual-analysis/campaign-20261223T112428Z-d14140fe-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T112428Z-d14140fe-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T112428Z-d14140fe-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T112428Z-d14140fe-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T112428Z-d14140fe-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.606 | 0.0295 | 47.1 | [Report](../../../visual-analysis/campaign-20261223T112428Z-d14140fe-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T112428Z-d14140fe-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T112428Z-d14140fe-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T112428Z-d14140fe-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T112428Z-d14140fe-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.186 | 0.0376 | 144 | [Report](../../../visual-analysis/campaign-20261223T110114Z-bce315c7-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T110114Z-bce315c7-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T110114Z-bce315c7-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T110114Z-bce315c7-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T110114Z-bce315c7-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.332 | 0.0782 | 145 | [Report](../../../visual-analysis/campaign-20261223T110114Z-bce315c7-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T110114Z-bce315c7-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T110114Z-bce315c7-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T110114Z-bce315c7-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T110114Z-bce315c7-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.575 | 0.389 | not recorded | [Report](../../../visual-analysis/campaign-20261220T185851Z-d45375ab-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T185851Z-d45375ab-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T185851Z-d45375ab-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T185851Z-d45375ab-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T185851Z-d45375ab-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.66 | 0.362 | not recorded | [Report](../../../visual-analysis/campaign-20261220T185851Z-d45375ab-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T185851Z-d45375ab-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T185851Z-d45375ab-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T185851Z-d45375ab-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T185851Z-d45375ab-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.366 | 0.237 | 150 | [Report](../../../visual-analysis/campaign-20261220T185230Z-7e890d92-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T185230Z-7e890d92-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T185230Z-7e890d92-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T185230Z-7e890d92-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T185230Z-7e890d92-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.458 | 0.241 | 122 | [Report](../../../visual-analysis/campaign-20261220T185230Z-7e890d92-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T185230Z-7e890d92-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T185230Z-7e890d92-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T185230Z-7e890d92-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T185230Z-7e890d92-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.677 | 0.0276 | not recorded | [Report](../../../visual-analysis/campaign-20261220T183245Z-80e75e85-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T183245Z-80e75e85-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T183245Z-80e75e85-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T183245Z-80e75e85-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T183245Z-80e75e85-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 100.00% | 0.191 | 0.0839 | not recorded | [Report](../../../visual-analysis/campaign-20261220T183245Z-80e75e85-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T183245Z-80e75e85-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T183245Z-80e75e85-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T183245Z-80e75e85-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T183245Z-80e75e85-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.688 | 0.0202 | 215 | [Report](../../../visual-analysis/campaign-20261220T182148Z-39594b2b-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T182148Z-39594b2b-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T182148Z-39594b2b-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T182148Z-39594b2b-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T182148Z-39594b2b-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 20.00% on 5 tasks, valid format 100.00% | 0.166 | 0.0681 | 194 | [Report](../../../visual-analysis/campaign-20261220T182148Z-39594b2b-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T182148Z-39594b2b-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T182148Z-39594b2b-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T182148Z-39594b2b-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T182148Z-39594b2b-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.747 | 0.0227 | 240 | [Report](../../../visual-analysis/campaign-20261220T181707Z-f5bcb98f-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T181707Z-f5bcb98f-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T181707Z-f5bcb98f-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T181707Z-f5bcb98f-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T181707Z-f5bcb98f-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 100.00% | 0.159 | 0.071 | 209 | [Report](../../../visual-analysis/campaign-20261220T181707Z-f5bcb98f-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T181707Z-f5bcb98f-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T181707Z-f5bcb98f-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T181707Z-f5bcb98f-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T181707Z-f5bcb98f-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 2.18 | 1.89 | not recorded | [Report](../../../visual-analysis/campaign-20261220T161307Z-f2ae26fb-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T161307Z-f2ae26fb-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T161307Z-f2ae26fb-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T161307Z-f2ae26fb-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T161307Z-f2ae26fb-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 2.14 | 1.84 | not recorded | [Report](../../../visual-analysis/campaign-20261220T161307Z-f2ae26fb-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T161307Z-f2ae26fb-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T161307Z-f2ae26fb-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T161307Z-f2ae26fb-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T161307Z-f2ae26fb-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 1.4 | 1.13 | 96.9 | [Report](../../../visual-analysis/campaign-20261220T160151Z-604842de-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T160151Z-604842de-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T160151Z-604842de-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T160151Z-604842de-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T160151Z-604842de-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.439 | 0.242 | 79.7 | [Report](../../../visual-analysis/campaign-20261220T160151Z-604842de-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T160151Z-604842de-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T160151Z-604842de-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T160151Z-604842de-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T160151Z-604842de-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 2.03 | 1.71 | 85.5 | [Report](../../../visual-analysis/campaign-20261220T155031Z-98b609b9-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T155031Z-98b609b9-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T155031Z-98b609b9-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T155031Z-98b609b9-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T155031Z-98b609b9-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 2.09 | 1.76 | 83.2 | [Report](../../../visual-analysis/campaign-20261220T155031Z-98b609b9-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T155031Z-98b609b9-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T155031Z-98b609b9-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T155031Z-98b609b9-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T155031Z-98b609b9-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 1.69 | 1.41 | 99.8 | [Report](../../../visual-analysis/campaign-20261220T154025Z-19b7922f-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T154025Z-19b7922f-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T154025Z-19b7922f-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T154025Z-19b7922f-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T154025Z-19b7922f-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 1.7 | 1.41 | 99.6 | [Report](../../../visual-analysis/campaign-20261220T154025Z-19b7922f-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T154025Z-19b7922f-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T154025Z-19b7922f-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T154025Z-19b7922f-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T154025Z-19b7922f-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b-swa-compress · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.949 | 0.263 | 30.7 | [Report](../../../visual-analysis/campaign-20261219T014822Z-7b206549-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261219T014822Z-7b206549-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261219T014822Z-7b206549-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261219T014822Z-7b206549-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261219T014822Z-7b206549-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron3-33b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 0.19 | 0.0581 | not recorded | [Report](../../../visual-analysis/campaign-20261219T012442Z-951c1322-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261219T012442Z-951c1322-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261219T012442Z-951c1322-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261219T012442Z-951c1322-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261219T012442Z-951c1322-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.811 | 0.185 | not recorded | [Report](../../../visual-analysis/campaign-20261219T012318Z-4914542f-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261219T012318Z-4914542f-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261219T012318Z-4914542f-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261219T012318Z-4914542f-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261219T012318Z-4914542f-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 6.39 | 5.96 | not recorded | [Report](../../../visual-analysis/campaign-20261219T012046Z-6a474593-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261219T012046Z-6a474593-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261219T012046Z-6a474593-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261219T012046Z-6a474593-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261219T012046Z-6a474593-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma3-12b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.561 | 0.134 | not recorded | [Report](../../../visual-analysis/campaign-20261219T011909Z-57c7c101-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261219T011909Z-57c7c101-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261219T011909Z-57c7c101-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261219T011909Z-57c7c101-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261219T011909Z-57c7c101-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma3-12b-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.556 | 0.159 | not recorded | [Report](../../../visual-analysis/campaign-20261219T011909Z-57c7c101-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261219T011909Z-57c7c101-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261219T011909Z-57c7c101-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261219T011909Z-57c7c101-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261219T011909Z-57c7c101-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | granite3.2-vision-2b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 80.00% | 0.109 | 0.017 | not recorded | [Report](../../../visual-analysis/campaign-20261219T011755Z-e5cb219d-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261219T011755Z-e5cb219d-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261219T011755Z-e5cb219d-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261219T011755Z-e5cb219d-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261219T011755Z-e5cb219d-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | granite3.2-vision-2b · koboldcpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 80.00% | 0.524 | 0.524 | not recorded | [Report](../../../visual-analysis/campaign-20261219T000942Z-1c9d64c5-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261219T000942Z-1c9d64c5-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261219T000942Z-1c9d64c5-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261219T000942Z-1c9d64c5-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261219T000942Z-1c9d64c5-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma3-12b · koboldcpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.708 | 0.523 | not recorded | [Report](../../../visual-analysis/campaign-20261219T000815Z-452b358c-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261219T000815Z-452b358c-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261219T000815Z-452b358c-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261219T000815Z-452b358c-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261219T000815Z-452b358c-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma3-12b-json · koboldcpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.565 | 0.523 | not recorded | [Report](../../../visual-analysis/campaign-20261219T000815Z-452b358c-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261219T000815Z-452b358c-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261219T000815Z-452b358c-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261219T000815Z-452b358c-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261219T000815Z-452b358c-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b · koboldcpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.709 | 0.523 | not recorded | [Report](../../../visual-analysis/campaign-20261219T000656Z-ac93df22-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261219T000656Z-ac93df22-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261219T000656Z-ac93df22-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261219T000656Z-ac93df22-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261219T000656Z-ac93df22-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · koboldcpp | evaluate · failed (1 failed warmup) | 5 tasks × 2 measured attempts | 8/10 | exact task 20.00% on 5 tasks, valid format 20.00% | 0.534 | 0.524 | not recorded | [Report](../../../visual-analysis/campaign-20261218T233131Z-5cdf1057-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T233131Z-5cdf1057-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T233131Z-5cdf1057-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T233131Z-5cdf1057-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T233131Z-5cdf1057-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · koboldcpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.911 | 0.523 | not recorded | [Report](../../../visual-analysis/campaign-20261218T231241Z-6068b05b-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T231241Z-6068b05b-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T231241Z-6068b05b-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T231241Z-6068b05b-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T231241Z-6068b05b-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | granite3.2-vision-2b · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 1.85 | 0.0174 | 140 | [Report](../../../visual-analysis/campaign-20261218T230153Z-3dc73601-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T230153Z-3dc73601-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T230153Z-3dc73601-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T230153Z-3dc73601-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T230153Z-3dc73601-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | granite3.2-vision-2b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 80.00% | 0.0994 | 0.0119 | 299 | [Report](../../../visual-analysis/campaign-20261218T230107Z-fec4c827-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T230107Z-fec4c827-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T230107Z-fec4c827-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T230107Z-fec4c827-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T230107Z-fec4c827-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma3-12b · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.547 | 0.0393 | 65.7 | [Report](../../../visual-analysis/campaign-20261218T230004Z-ea077309-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T230004Z-ea077309-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T230004Z-ea077309-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T230004Z-ea077309-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T230004Z-ea077309-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma3-12b-json · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.53 | 0.084 | 67 | [Report](../../../visual-analysis/campaign-20261218T230004Z-ea077309-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T230004Z-ea077309-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T230004Z-ea077309-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T230004Z-ea077309-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T230004Z-ea077309-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma3-12b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.546 | 0.129 | 80.2 | [Report](../../../visual-analysis/campaign-20261218T225859Z-639c49cc-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T225859Z-639c49cc-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T225859Z-639c49cc-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T225859Z-639c49cc-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T225859Z-639c49cc-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma3-12b-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.53 | 0.154 | 80.2 | [Report](../../../visual-analysis/campaign-20261218T225859Z-639c49cc-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T225859Z-639c49cc-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T225859Z-639c49cc-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T225859Z-639c49cc-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T225859Z-639c49cc-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 5.53 | 5.06 | 38.3 | [Report](../../../visual-analysis/campaign-20261218T224543Z-11c63cdd-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T224543Z-11c63cdd-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T224543Z-11c63cdd-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T224543Z-11c63cdd-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T224543Z-11c63cdd-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 0.176 | 0.0517 | 210 | [Report](../../../visual-analysis/campaign-20261218T223131Z-96c0a12a-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T223131Z-96c0a12a-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T223131Z-96c0a12a-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T223131Z-96c0a12a-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T223131Z-96c0a12a-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 3.58 | 0.18 | 6.15 | [Report](../../../visual-analysis/campaign-20261218T221601Z-8beccb74-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T221601Z-8beccb74-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T221601Z-8beccb74-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T221601Z-8beccb74-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T221601Z-8beccb74-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.79 | 0.169 | 34.2 | [Report](../../../visual-analysis/campaign-20261218T215320Z-9904acaf-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T215320Z-9904acaf-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T215320Z-9904acaf-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T215320Z-9904acaf-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T215320Z-9904acaf-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 1.03 | 0.105 | 27.8 | [Report](../../../visual-analysis/campaign-20261218T213820Z-72a901cc-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T213820Z-72a901cc-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T213820Z-72a901cc-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T213820Z-72a901cc-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T213820Z-72a901cc-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.799 | 0.186 | 34.2 | [Report](../../../visual-analysis/campaign-20261218T210641Z-3f4c7eec-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T210641Z-3f4c7eec-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T210641Z-3f4c7eec-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T210641Z-3f4c7eec-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T210641Z-3f4c7eec-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 3.67 | 3.15 | 38.4 | [Report](../../../visual-analysis/campaign-20261218T204641Z-f3741360-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T204641Z-f3741360-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T204641Z-f3741360-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T204641Z-f3741360-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T204641Z-f3741360-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma3-12b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.551 | 0.14 | 79.6 | [Report](../../../visual-analysis/campaign-20261218T203935Z-0254cdc4-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T203935Z-0254cdc4-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T203935Z-0254cdc4-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T203935Z-0254cdc4-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T203935Z-0254cdc4-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma3-12b-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.406 | 0.145 | 81.1 | [Report](../../../visual-analysis/campaign-20261218T203935Z-0254cdc4-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T203935Z-0254cdc4-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T203935Z-0254cdc4-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T203935Z-0254cdc4-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T203935Z-0254cdc4-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | granite3.2-vision-2b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 80.00% | 0.108 | 0.0207 | 298 | [Report](../../../visual-analysis/campaign-20261218T203247Z-6abf03ce-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T203247Z-6abf03ce-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T203247Z-6abf03ce-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T203247Z-6abf03ce-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T203247Z-6abf03ce-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
