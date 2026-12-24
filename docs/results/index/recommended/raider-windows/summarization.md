# summarization on raider-windows

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-24 · muse-glimmer-1.5-30b-effort-low on ik_llama.cpp. 4 tasks × 3 measured attempts. 12/12 measured requests completed. 1/4 proxy passes, 4 awaiting human review.

[Report](../../../summarization/campaign-20261224T030611Z-bbd12137-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261224T030611Z-bbd12137-summarization-summarization-1/resolved-config.json) · [CSV](../../../summarization/campaign-20261224T030611Z-bbd12137-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261224T030611Z-bbd12137-summarization-summarization-1/raw/measurements.jsonl.gz)

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](summarization.json).

For the newest listed job (ik_llama.cpp-muse-glimmer-1.5-30b-effort-low) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261224T030611Z-bbd12137-summarization-summarization-1 --job summarization-summarization-1-d8ffb4ccd327
```

<details><summary>Copy the input command for another job</summary>

2026-12-24 · muse-glimmer-1.5-30b-effort-low-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261224T030611Z-bbd12137-summarization-summarization-1 --job summarization-summarization-1-072849b12bc2
```

2026-12-24 · muse-glimmer-1.5-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261224T024746Z-f8996124-summarization-summarization-1 --job summarization-summarization-1-e77f71fb82f9
```

2026-12-24 · muse-glimmer-1.5-30b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261224T024746Z-f8996124-summarization-summarization-1 --job summarization-summarization-1-297b02e11b97
```

2026-12-24 · muse-glimmer-1.5-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261224T023318Z-e1288d0b-summarization-summarization-1 --job summarization-summarization-1-7a8fcb170e70
```

2026-12-24 · muse-glimmer-1.5-30b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261224T023318Z-e1288d0b-summarization-summarization-1 --job summarization-summarization-1-2c0876a4b88e
```

2026-12-23 · muse-glimmer-1.5-30b-effort-low · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T211603Z-92293c82-summarization-summarization-1 --job summarization-summarization-1-52549a0b2e13
```

2026-12-23 · muse-glimmer-1.5-30b-effort-low-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T211603Z-92293c82-summarization-summarization-1 --job summarization-summarization-1-f4d2f6cb0cf4
```

2026-12-23 · muse-glimmer-1.5-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T205158Z-f3901261-summarization-summarization-1 --job summarization-summarization-1-9e50038ed4e6
```

2026-12-23 · muse-glimmer-1.5-30b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T205158Z-f3901261-summarization-summarization-1 --job summarization-summarization-1-052d814d19d2
```

2026-12-23 · muse-glimmer-1.5-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T185502Z-a1d6ab37-summarization-summarization-1 --job summarization-summarization-1-e77f71fb82f9
```

2026-12-23 · muse-glimmer-1.5-30b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T185502Z-a1d6ab37-summarization-summarization-1 --job summarization-summarization-1-297b02e11b97
```

2026-12-23 · muse-glimmer-1.5-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T184000Z-69a8bfe7-summarization-summarization-1 --job summarization-summarization-1-9c35f2ab7c93
```

2026-12-23 · muse-glimmer-1.5-30b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T184000Z-69a8bfe7-summarization-summarization-1 --job summarization-summarization-1-dff14af6484f
```

2026-12-23 · muse-glimmer-1.5-30b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T182754Z-5bf727fd-summarization-summarization-1 --job summarization-summarization-1-f11468746dab
```

2026-12-23 · muse-glimmer-1.5-30b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T182754Z-5bf727fd-summarization-summarization-1 --job summarization-summarization-1-1f40a44f9214
```

2026-12-23 · medgemma2-e4b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T170327Z-dfc7aa22-summarization-summarization-1 --job summarization-summarization-1-119c1c22667c
```

2026-12-23 · medgemma2-e4b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T170327Z-dfc7aa22-summarization-summarization-1 --job summarization-summarization-1-586789f13094
```

2026-12-23 · medgemma2-e4b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T165947Z-330f4912-summarization-summarization-1 --job summarization-summarization-1-e83a72b645ea
```

2026-12-23 · medgemma2-e4b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T165947Z-330f4912-summarization-summarization-1 --job summarization-summarization-1-9a5cd540d01d
```

2026-12-23 · deepseek-r1-32b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T150854Z-3de3ab71-summarization-summarization-1 --job summarization-summarization-1-0a575383f1d6
```

2026-12-23 · deepseek-r1-32b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T150854Z-3de3ab71-summarization-summarization-1 --job summarization-summarization-1-a350dc16f039
```

2026-12-23 · deepseek-r1-32b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T145024Z-48bc2a78-summarization-summarization-1 --job summarization-summarization-1-624de4576133
```

2026-12-23 · deepseek-r1-32b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T145024Z-48bc2a78-summarization-summarization-1 --job summarization-summarization-1-92951d46e62d
```

2026-12-23 · gemma4-26b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T141451Z-b2e3616d-summarization-summarization-1 --job summarization-summarization-1-1144be884187
```

2026-12-23 · gemma4-26b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T141451Z-b2e3616d-summarization-summarization-1 --job summarization-summarization-1-62c0bc580ff9
```

2026-12-23 · gemma4-26b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T141255Z-7f0a97cd-summarization-summarization-1 --job summarization-summarization-1-bd335a81afe9
```

2026-12-23 · gemma4-26b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T141255Z-7f0a97cd-summarization-summarization-1 --job summarization-summarization-1-afc86268854b
```

2026-12-23 · medgemma2-26b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T134333Z-dd2b0ff4-summarization-summarization-1 --job summarization-summarization-1-3fb5a6e10953
```

2026-12-23 · medgemma2-26b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T134333Z-dd2b0ff4-summarization-summarization-1 --job summarization-summarization-1-b52d7d976886
```

2026-12-23 · medgemma2-26b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T134110Z-fcedb571-summarization-summarization-1 --job summarization-summarization-1-b53a9362a79f
```

2026-12-23 · medgemma2-26b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T134110Z-fcedb571-summarization-summarization-1 --job summarization-summarization-1-2b0fb4db55c7
```

2026-12-23 · qwen3.8-27b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T125948Z-1b6da656-summarization-summarization-1 --job summarization-summarization-1-9cb48c53a6c2
```

2026-12-23 · qwen3.8-27b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T125948Z-1b6da656-summarization-summarization-1 --job summarization-summarization-1-733da82e0de1
```

2026-12-23 · qwen3.8-27b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T125445Z-ec437032-summarization-summarization-1 --job summarization-summarization-1-a5fa4745686c
```

2026-12-23 · qwen3.8-27b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T125445Z-ec437032-summarization-summarization-1 --job summarization-summarization-1-eac3565c539d
```

2026-12-23 · gemma3-27b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T115807Z-8aef676c-summarization-summarization-1 --job summarization-summarization-1-d2f99c9c5a13
```

2026-12-23 · gemma3-27b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T115807Z-8aef676c-summarization-summarization-1 --job summarization-summarization-1-775b42df101f
```

2026-12-23 · gemma3-27b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T115309Z-bf1cde6a-summarization-summarization-1 --job summarization-summarization-1-955779ee52fb
```

2026-12-23 · gemma3-27b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T115309Z-bf1cde6a-summarization-summarization-1 --job summarization-summarization-1-03eb25bc78f6
```

2026-12-23 · mistral-small3.1-24b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T111505Z-3a80687c-summarization-summarization-1 --job summarization-summarization-1-b25d303c6ab6
```

2026-12-23 · mistral-small3.1-24b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T111505Z-3a80687c-summarization-summarization-1 --job summarization-summarization-1-93f5b8134089
```

2026-12-23 · mistral-small3.1-24b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T111048Z-676e4822-summarization-summarization-1 --job summarization-summarization-1-1534a1a3804b
```

2026-12-23 · mistral-small3.1-24b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T111048Z-676e4822-summarization-summarization-1 --job summarization-summarization-1-199efcf8b46a
```

2026-12-20 · laguna-xs-2.1-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T200427Z-f9fcf489-summarization-summarization-1 --job summarization-summarization-1-b15b0dc41080
```

2026-12-20 · laguna-xs-2.1-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T200427Z-f9fcf489-summarization-summarization-1 --job summarization-summarization-1-8ca1e9ad4cc2
```

2026-12-20 · laguna-xs-2.1-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T200244Z-9162bb0e-summarization-summarization-1 --job summarization-summarization-1-e4fd811b5f36
```

2026-12-20 · laguna-xs-2.1-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T200244Z-9162bb0e-summarization-summarization-1 --job summarization-summarization-1-7fdef5390e3f
```

2026-12-20 · phi4-reasoning-plus · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T191252Z-efd64c02-summarization-summarization-1 --job summarization-summarization-1-e42661bbd65c
```

2026-12-20 · phi4-reasoning-plus-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T191252Z-efd64c02-summarization-summarization-1 --job summarization-summarization-1-ad293e09e500
```

2026-12-20 · phi4-reasoning-plus · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T190615Z-69208b7d-summarization-summarization-1 --job summarization-summarization-1-8e356f69c832
```

2026-12-20 · phi4-reasoning-plus-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T190615Z-69208b7d-summarization-summarization-1 --job summarization-summarization-1-a98ccfd2bf90
```

2026-12-20 · medgemma2-e4b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T184311Z-9c0ef422-summarization-summarization-1 --job summarization-summarization-1-119c1c22667c
```

2026-12-20 · medgemma2-e4b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T184311Z-9c0ef422-summarization-summarization-1 --job summarization-summarization-1-586789f13094
```

2026-12-20 · medgemma2-e4b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T183858Z-1e5ebc0c-summarization-summarization-1 --job summarization-summarization-1-e83a72b645ea
```

2026-12-20 · medgemma2-e4b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T183858Z-1e5ebc0c-summarization-summarization-1 --job summarization-summarization-1-9a5cd540d01d
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T181006Z-6c838584-summarization-summarization-1 --job summarization-summarization-1-97714d075dad
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T181006Z-6c838584-summarization-summarization-1 --job summarization-summarization-1-eaea652650b3
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T180652Z-8fe654af-summarization-summarization-1 --job summarization-summarization-1-8a6adfbbe517
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T180652Z-8fe654af-summarization-summarization-1 --job summarization-summarization-1-ed790af4d451
```

2026-12-20 · summllama3.1-8b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T164333Z-bc654f2d-summarization-summarization-1 --job summarization-summarization-1-92d942332213
```

2026-12-20 · summllama3.1-8b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T164333Z-bc654f2d-summarization-summarization-1 --job summarization-summarization-1-4eb16d83fbe8
```

2026-12-20 · summllama3.1-8b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T164206Z-b3a42e30-summarization-summarization-1 --job summarization-summarization-1-b8825a023c7f
```

2026-12-20 · summllama3.1-8b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T164206Z-b3a42e30-summarization-summarization-1 --job summarization-summarization-1-265e02c3e2b6
```

2026-12-20 · dr-tulu2-4b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T162705Z-033c9430-summarization-summarization-1 --job summarization-summarization-1-30a4670c1e93
```

2026-12-20 · dr-tulu2-4b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T162705Z-033c9430-summarization-summarization-1 --job summarization-summarization-1-71e7650bb110
```

2026-12-20 · summllama3.2-3b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T161655Z-cfe7a19d-summarization-summarization-1 --job summarization-summarization-1-cd77fb0ef82c
```

2026-12-20 · summllama3.2-3b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T161655Z-cfe7a19d-summarization-summarization-1 --job summarization-summarization-1-97766cd88079
```

2026-12-20 · summllama3.2-3b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T161542Z-3f8a256b-summarization-summarization-1 --job summarization-summarization-1-b443e2f11986
```

2026-12-20 · summllama3.2-3b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T161542Z-3f8a256b-summarization-summarization-1 --job summarization-summarization-1-29a4ecc120f3
```

2026-12-20 · inkling-2-mini-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T152633Z-6026e43a-summarization-summarization-1 --job summarization-summarization-1-c4855b5ed443
```

2026-12-20 · inkling-2-mini-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T152633Z-6026e43a-summarization-summarization-1 --job summarization-summarization-1-79585a0b7f17
```

2026-12-20 · inkling-2-mini-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T151805Z-43556910-summarization-summarization-1 --job summarization-summarization-1-cb9673f2f6e4
```

2026-12-20 · inkling-2-mini-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T151805Z-43556910-summarization-summarization-1 --job summarization-summarization-1-13fd2973beab
```

2026-12-20 · nemotron-3-nano-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T140603Z-852cf8a1-summarization-summarization-1 --job summarization-summarization-1-5dcbae5fae54
```

2026-12-20 · nemotron-3-nano-30b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T140603Z-852cf8a1-summarization-summarization-1 --job summarization-summarization-1-e418842ef2c5
```

2026-12-20 · nemotron-3-nano-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T135017Z-f3d6fcaa-summarization-summarization-1 --job summarization-summarization-1-7bfeaa6b9c0a
```

2026-12-20 · nemotron-3-nano-30b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T135017Z-f3d6fcaa-summarization-summarization-1 --job summarization-summarization-1-ef2046703d1d
```

2026-12-20 · gpt-oss-20b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T131128Z-4dd83738-summarization-summarization-1 --job summarization-summarization-1-0c91a3a2378a
```

2026-12-20 · gpt-oss-20b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T131128Z-4dd83738-summarization-summarization-1 --job summarization-summarization-1-516a571ef7f0
```

2026-12-20 · gpt-oss-20b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T130800Z-72038bf5-summarization-summarization-1 --job summarization-summarization-1-a318963a5576
```

2026-12-20 · gpt-oss-20b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T130800Z-72038bf5-summarization-summarization-1 --job summarization-summarization-1-fa8a7f6aef9d
```

2026-12-18 · inkling-2-mini-latest · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T174715Z-fbfc42f2-summarization-summarization-1 --job summarization-summarization-1-92ce9ae40430
```

2026-12-18 · inkling-2-mini-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T174715Z-fbfc42f2-summarization-summarization-1 --job summarization-summarization-1-6fad52a77e1c
```

2026-12-18 · gemma4-26b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T174217Z-3a9ff65c-summarization-summarization-1 --job summarization-summarization-1-cc203a9dd47f
```

2026-12-18 · gemma4-26b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T174217Z-3a9ff65c-summarization-summarization-1 --job summarization-summarization-1-5b408805473e
```

2026-12-18 · qwen3.8-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T173049Z-5e3abe00-summarization-summarization-1 --job summarization-summarization-1-a3be8c6952d6
```

2026-12-18 · qwen3.8-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T173049Z-5e3abe00-summarization-summarization-1 --job summarization-summarization-1-60ef0e6bd315
```

2026-12-18 · qwen3.8-27b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T172505Z-ef2495d3-summarization-summarization-1 --job summarization-summarization-1-dc561203263f
```

2026-12-18 · qwen3.8-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T172505Z-ef2495d3-summarization-summarization-1 --job summarization-summarization-1-d1686175bf7f
```

2026-12-18 · muse-glimmer-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T170358Z-85543440-summarization-summarization-1 --job summarization-summarization-1-30e4bb3292c3
```

2026-12-18 · nemotron3-33b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T164122Z-63e3590a-summarization-summarization-1 --job summarization-summarization-1-86a1c629318f
```

2026-12-18 · nemotron3-33b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T164122Z-63e3590a-summarization-summarization-1 --job summarization-summarization-1-b79e5bd85761
```

2026-12-18 · nemotron-3.5-lightning-latest · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T163813Z-28961b9b-summarization-summarization-1 --job summarization-summarization-1-5a7b4edfa950
```

2026-12-18 · nemotron-3.5-lightning-latest-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T163813Z-28961b9b-summarization-summarization-1 --job summarization-summarization-1-8bc69ec99ac6
```

2026-12-18 · llama3.1-8b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T163522Z-91b640d4-summarization-summarization-1 --job summarization-summarization-1-50f60351f621
```

2026-12-18 · llama3.1-8b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T163522Z-91b640d4-summarization-summarization-1 --job summarization-summarization-1-79934d99e951
```

2026-12-18 · gemma4-31b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T163011Z-897b6135-summarization-summarization-1 --job summarization-summarization-1-10c46ae4299c
```

2026-12-18 · gemma4-31b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T163011Z-897b6135-summarization-summarization-1 --job summarization-summarization-1-000a81f5339e
```

2026-12-17 · gemma4-31b-swa-compress · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261217T024926Z-69f50dd7-summarization-summarization-1 --job summarization-summarization-1-724a66bd867d
```

2026-12-17 · gemma4-31b-swa-compress-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261217T024926Z-69f50dd7-summarization-summarization-1 --job summarization-summarization-1-0ea8a47d9e8c
```

2026-12-15 · muse-glimmer-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261215T162950Z-d33fb3ca-summarization-summarization-1 --job summarization-summarization-1-14b570531b01
```

2026-12-15 · muse-glimmer-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261215T161843Z-01090fc6-summarization-summarization-1 --job summarization-summarization-1-bb00c2fa54db
```

2026-12-15 · nemotron3-33b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261215T161401Z-1d28133f-summarization-summarization-1 --job summarization-summarization-1-681df503fd9e
```

2026-12-15 · nemotron3-33b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261215T161401Z-1d28133f-summarization-summarization-1 --job summarization-summarization-1-c87469652ff6
```

2026-12-15 · nemotron3-33b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261215T161137Z-8cd43b65-summarization-summarization-1 --job summarization-summarization-1-66f990083327
```

2026-12-15 · nemotron3-33b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261215T161137Z-8cd43b65-summarization-summarization-1 --job summarization-summarization-1-ba65385af031
```

2026-12-15 · nemotron-3.5-lightning-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261215T160946Z-869ea239-summarization-summarization-1 --job summarization-summarization-1-0191d96c1e0a
```

2026-12-15 · nemotron-3.5-lightning-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261215T160946Z-869ea239-summarization-summarization-1 --job summarization-summarization-1-4fcd38ef3ab2
```

2026-12-15 · nemotron-3.5-lightning-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261215T160759Z-95c8eff7-summarization-summarization-1 --job summarization-summarization-1-b2c6afbed10e
```

2026-12-15 · nemotron-3.5-lightning-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261215T160759Z-95c8eff7-summarization-summarization-1 --job summarization-summarization-1-4fe58b101eeb
```

2026-12-15 · llama3.1-8b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261215T160616Z-dc62a2d0-summarization-summarization-1 --job summarization-summarization-1-3e6d7f3b9207
```

2026-12-15 · llama3.1-8b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261215T160616Z-dc62a2d0-summarization-summarization-1 --job summarization-summarization-1-0481038817cb
```

2026-12-15 · llama3.1-8b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261215T160456Z-2f89247c-summarization-summarization-1 --job summarization-summarization-1-b4e56b13145d
```

2026-12-15 · llama3.1-8b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261215T160456Z-2f89247c-summarization-summarization-1 --job summarization-summarization-1-ac2066cedf11
```

2026-12-15 · gemma4-31b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261215T154902Z-7fee3d71-summarization-summarization-1 --job summarization-summarization-1-b4126ffed20e
```

2026-12-15 · gemma4-31b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261215T154902Z-7fee3d71-summarization-summarization-1 --job summarization-summarization-1-c3e3a5702803
```

2026-12-15 · gemma4-31b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261215T153902Z-2a3d91e6-summarization-summarization-1 --job summarization-summarization-1-64cbe03e627f
```

2026-12-15 · gemma4-31b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261215T153902Z-2a3d91e6-summarization-summarization-1 --job summarization-summarization-1-261a3d9f4465
```

2026-12-10 · laguna-xs-2.1-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T235810Z-dd2a93c4-summarization-summarization-1 --job summarization-summarization-1-76b8417a0f7c
```

2026-12-10 · laguna-xs-2.1-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T235810Z-dd2a93c4-summarization-summarization-1 --job summarization-summarization-1-32fa00cdb4ea
```

2026-12-10 · laguna-xs-2.1-latest · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T235552Z-fdd1c9b1-summarization-summarization-1 --job summarization-summarization-1-60c2bcdb1ff7
```

2026-12-10 · laguna-xs-2.1-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T235552Z-fdd1c9b1-summarization-summarization-1 --job summarization-summarization-1-75a5eacdd897
```

2026-12-10 · deepseek-r1-32b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T232927Z-6ac3ceb1-summarization-summarization-1 --job summarization-summarization-1-6d075d3cd44d
```

2026-12-10 · deepseek-r1-32b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T232927Z-6ac3ceb1-summarization-summarization-1 --job summarization-summarization-1-8587be902f7c
```

2026-12-10 · deepseek-r1-32b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T230953Z-8006ce32-summarization-summarization-1 --job summarization-summarization-1-fa17ca8c084b
```

2026-12-10 · deepseek-r1-32b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T230953Z-8006ce32-summarization-summarization-1 --job summarization-summarization-1-9579590f2721
```

2026-12-10 · gemma4-26b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T223900Z-327c9a11-summarization-summarization-1 --job summarization-summarization-1-9cb574ea2ca4
```

2026-12-10 · gemma4-26b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T223900Z-327c9a11-summarization-summarization-1 --job summarization-summarization-1-08dba435b4c1
```

2026-12-10 · gemma4-26b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T223604Z-617631aa-summarization-summarization-1 --job summarization-summarization-1-cc203a9dd47f
```

2026-12-10 · gemma4-26b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T223604Z-617631aa-summarization-summarization-1 --job summarization-summarization-1-5b408805473e
```

2026-12-10 · qwen3.8-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T221917Z-d2284961-summarization-summarization-1 --job summarization-summarization-1-a3be8c6952d6
```

2026-12-10 · qwen3.8-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T221917Z-d2284961-summarization-summarization-1 --job summarization-summarization-1-60ef0e6bd315
```

2026-12-10 · qwen3.8-27b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T221538Z-e7748562-summarization-summarization-1 --job summarization-summarization-1-dc561203263f
```

2026-12-10 · qwen3.8-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T221538Z-e7748562-summarization-summarization-1 --job summarization-summarization-1-d1686175bf7f
```

2026-12-10 · medgemma2-26b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T215842Z-2ce0daaf-summarization-summarization-1 --job summarization-summarization-1-efd3597750b1
```

2026-12-10 · medgemma2-26b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T215842Z-2ce0daaf-summarization-summarization-1 --job summarization-summarization-1-7849a5479ab9
```

2026-12-10 · medgemma2-26b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T215518Z-4bca8207-summarization-summarization-1 --job summarization-summarization-1-ae3b1d9d64b9
```

2026-12-10 · medgemma2-26b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T215518Z-4bca8207-summarization-summarization-1 --job summarization-summarization-1-9b0d68940710
```

2026-12-10 · gemma3-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T213646Z-2cc2dfd1-summarization-summarization-1 --job summarization-summarization-1-f30e6297c143
```

2026-12-10 · gemma3-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T213646Z-2cc2dfd1-summarization-summarization-1 --job summarization-summarization-1-e836ac790e1f
```

2026-12-10 · gemma3-27b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T213048Z-79c8a780-summarization-summarization-1 --job summarization-summarization-1-51048c03fa70
```

2026-12-10 · gemma3-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T213048Z-79c8a780-summarization-summarization-1 --job summarization-summarization-1-20b326682c5e
```

2026-12-10 · mistral-small3.1-24b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T211217Z-f8051fc7-summarization-summarization-1 --job summarization-summarization-1-14d25a48b236
```

2026-12-10 · mistral-small3.1-24b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T211217Z-f8051fc7-summarization-summarization-1 --job summarization-summarization-1-7665711103d2
```

2026-12-10 · mistral-small3.1-24b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T210721Z-5a8217b1-summarization-summarization-1 --job summarization-summarization-1-189e281991e7
```

2026-12-10 · mistral-small3.1-24b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T210721Z-5a8217b1-summarization-summarization-1 --job summarization-summarization-1-e70da62568d6
```

2026-12-10 · kimi-vl-a3b-thinking-2506 · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T204133Z-590aa8ac-summarization-summarization-1 --job summarization-summarization-1-b293343df464
```

2026-12-10 · kimi-vl-a3b-thinking-2506-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T204133Z-590aa8ac-summarization-summarization-1 --job summarization-summarization-1-418792448c61
```

2026-12-10 · kimi-vl-a3b-thinking-2506 · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T203831Z-a26d4180-summarization-summarization-1 --job summarization-summarization-1-76a51a8eb9f7
```

2026-12-10 · kimi-vl-a3b-thinking-2506-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T203831Z-a26d4180-summarization-summarization-1 --job summarization-summarization-1-36a6aeb23e3f
```

2026-12-10 · phi4-reasoning-plus · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T202919Z-95936b6b-summarization-summarization-1 --job summarization-summarization-1-707c6bfa6e16
```

2026-12-10 · phi4-reasoning-plus-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T202919Z-95936b6b-summarization-summarization-1 --job summarization-summarization-1-4ff03afb08af
```

2026-12-10 · phi4-reasoning-plus · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T202159Z-013ca41a-summarization-summarization-1 --job summarization-summarization-1-305446697da0
```

2026-12-10 · phi4-reasoning-plus-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T202159Z-013ca41a-summarization-summarization-1 --job summarization-summarization-1-b2f88ac35a9a
```

2026-12-10 · medgemma2-e4b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T195554Z-756f0de6-summarization-summarization-1 --job summarization-summarization-1-7c49f82efa7a
```

2026-12-10 · medgemma2-e4b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T195554Z-756f0de6-summarization-summarization-1 --job summarization-summarization-1-2e9e88aea42f
```

2026-12-10 · medgemma2-e4b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T195207Z-d2ee5f46-summarization-summarization-1 --job summarization-summarization-1-d9476666c984
```

2026-12-10 · medgemma2-e4b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T195207Z-d2ee5f46-summarization-summarization-1 --job summarization-summarization-1-0308a53c2b2e
```

2026-12-10 · summllama3.1-8b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T193720Z-052e50c7-summarization-summarization-1 --job summarization-summarization-1-286973659d81
```

2026-12-10 · summllama3.1-8b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T193720Z-052e50c7-summarization-summarization-1 --job summarization-summarization-1-02beb8a8279b
```

2026-12-10 · summllama3.1-8b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T193557Z-12d7acff-summarization-summarization-1 --job summarization-summarization-1-2d4460994f06
```

2026-12-10 · summllama3.1-8b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T193557Z-12d7acff-summarization-summarization-1 --job summarization-summarization-1-2db615280b1b
```

2026-12-10 · dr-tulu2-4b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T193327Z-67609e57-summarization-summarization-1 --job summarization-summarization-1-4dd2a098296e
```

2026-12-10 · dr-tulu2-4b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T193327Z-67609e57-summarization-summarization-1 --job summarization-summarization-1-3cc9fd497ad8
```

2026-12-10 · dr-tulu2-4b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T193137Z-077821a6-summarization-summarization-1 --job summarization-summarization-1-85e3ed5edc20
```

2026-12-10 · dr-tulu2-4b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T193137Z-077821a6-summarization-summarization-1 --job summarization-summarization-1-5ecddfeedc0f
```

2026-12-10 · nemotron-3-nano-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T192518Z-6614bd5d-summarization-summarization-1 --job summarization-summarization-1-01c4c4c1db2f
```

2026-12-10 · nemotron-3-nano-30b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T192518Z-6614bd5d-summarization-summarization-1 --job summarization-summarization-1-cbd50778f352
```

2026-12-10 · nemotron-3-nano-30b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T191937Z-452066a1-summarization-summarization-1 --job summarization-summarization-1-31df4b0fd499
```

2026-12-10 · nemotron-3-nano-30b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T191937Z-452066a1-summarization-summarization-1 --job summarization-summarization-1-015c0d434f97
```

2026-12-10 · inkling-2-mini-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T191143Z-5156cf34-summarization-summarization-1 --job summarization-summarization-1-7caa9101d84e
```

2026-12-10 · inkling-2-mini-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T191143Z-5156cf34-summarization-summarization-1 --job summarization-summarization-1-4851b5009b0a
```

2026-12-10 · inkling-2-mini-latest · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T190443Z-50a5afb6-summarization-summarization-1 --job summarization-summarization-1-92ce9ae40430
```

2026-12-10 · inkling-2-mini-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T190443Z-50a5afb6-summarization-summarization-1 --job summarization-summarization-1-6fad52a77e1c
```

2026-12-10 · gpt-oss-20b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T185819Z-18a567c0-summarization-summarization-1 --job summarization-summarization-1-94ea9287f3b7
```

2026-12-10 · gpt-oss-20b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T185819Z-18a567c0-summarization-summarization-1 --job summarization-summarization-1-5555b9079be4
```

2026-12-10 · gpt-oss-20b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T185528Z-fd018f7b-summarization-summarization-1 --job summarization-summarization-1-d8138ba14220
```

2026-12-10 · gpt-oss-20b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T185528Z-fd018f7b-summarization-summarization-1 --job summarization-summarization-1-79c78dd31bdb
```

2026-12-10 · summllama3.2-3b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T185245Z-a5710b00-summarization-summarization-1 --job summarization-summarization-1-fcae74079e70
```

2026-12-10 · summllama3.2-3b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T185245Z-a5710b00-summarization-summarization-1 --job summarization-summarization-1-dc5408105622
```

2026-12-10 · summllama3.2-3b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T184802Z-d053d7cb-summarization-summarization-1 --job summarization-summarization-1-d6bb4dd07346
```

2026-12-10 · summllama3.2-3b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T184802Z-d053d7cb-summarization-summarization-1 --job summarization-summarization-1-3a68d6d4384f
```

2026-12-10 · muse-glimmer-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T172230Z-98edbf19-summarization-summarization-1 --job summarization-summarization-1-986559521b76
```

2026-12-10 · nemotron3-33b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T163417Z-51df458c-summarization-summarization-1 --job summarization-summarization-1-36db5cee16b5
```

2026-12-10 · nemotron3-33b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T163417Z-51df458c-summarization-summarization-1 --job summarization-summarization-1-197bc71f6d1e
```

2026-12-10 · nemotron-3.5-lightning-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T155255Z-3d94135c-summarization-summarization-1 --job summarization-summarization-1-5847d26eb495
```

2026-12-10 · nemotron-3.5-lightning-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T155255Z-3d94135c-summarization-summarization-1 --job summarization-summarization-1-76c30705f102
```

2026-12-10 · llama3.1-8b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T154959Z-515e9d85-summarization-summarization-1 --job summarization-summarization-1-98071d66a0fb
```

2026-12-10 · llama3.1-8b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T154959Z-515e9d85-summarization-summarization-1 --job summarization-summarization-1-b29f0973e5a4
```

2026-12-10 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T154714Z-ddce9b39-summarization-summarization-1 --job summarization-summarization-1-f7c3caf1531d
```

2026-12-10 · gemma4-31b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T154714Z-ddce9b39-summarization-summarization-1 --job summarization-summarization-1-51601c66c246
```

2026-12-06 · muse-glimmer-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261206T212543Z-00c6af3b-summarization-summarization-1 --job summarization-summarization-1-986559521b76
```

2026-12-06 · nemotron3-33b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261206T211556Z-289ef8c4-summarization-summarization-1 --job summarization-summarization-1-36db5cee16b5
```

2026-12-06 · nemotron3-33b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261206T211556Z-289ef8c4-summarization-summarization-1 --job summarization-summarization-1-197bc71f6d1e
```

2026-12-06 · nemotron-3.5-lightning-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261206T211239Z-5aa66d5d-summarization-summarization-1 --job summarization-summarization-1-5847d26eb495
```

2026-12-06 · nemotron-3.5-lightning-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261206T211239Z-5aa66d5d-summarization-summarization-1 --job summarization-summarization-1-76c30705f102
```

2026-12-06 · llama3.1-8b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261206T211108Z-472651a2-summarization-summarization-1 --job summarization-summarization-1-98071d66a0fb
```

2026-12-06 · llama3.1-8b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261206T211108Z-472651a2-summarization-summarization-1 --job summarization-summarization-1-b29f0973e5a4
```

2026-12-06 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261206T210701Z-d8fd577f-summarization-summarization-1 --job summarization-summarization-1-f7c3caf1531d
```

2026-12-06 · gemma4-31b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261206T210701Z-d8fd577f-summarization-summarization-1 --job summarization-summarization-1-51601c66c246
```

2026-12-03 · llama3.1-8b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1 --job summarization-summarization-1-972697305412
```

2026-12-03 · llama3.1-8b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1 --job summarization-summarization-1-0b82b3de2b62
```

2026-12-03 · nemotron-3.5-lightning-latest · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1 --job summarization-summarization-1-600260516dde
```

2026-12-03 · nemotron-3.5-lightning-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1 --job summarization-summarization-1-eef0412959bd
```

2026-12-03 · nemotron3-33b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1 --job summarization-summarization-1-bc8cee0da84b
```

2026-12-03 · nemotron3-33b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1 --job summarization-summarization-1-c4e0892e297b
```

2026-12-02 · gemma4-31b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1 --job summarization-summarization-1-ee57b8111787
```

2026-12-02 · gemma4-31b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1 --job summarization-summarization-1-61f3f2e16b4a
```

2026-12-02 · muse-glimmer-30b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1 --job summarization-summarization-1-08b7edcefd94
```

</details>

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Task quality | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-24 | muse-glimmer-1.5-30b-effort-low · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 5.58 | 2.6 | 40.7 | [Report](../../../summarization/campaign-20261224T030611Z-bbd12137-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261224T030611Z-bbd12137-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261224T030611Z-bbd12137-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261224T030611Z-bbd12137-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261224T030611Z-bbd12137-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-effort-low-json · ik_llama.cpp | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 1/4 proxy passes, 4 awaiting human review | 3.11 | 0.19 | 39.3 | [Report](../../../summarization/campaign-20261224T030611Z-bbd12137-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261224T030611Z-bbd12137-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261224T030611Z-bbd12137-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261224T030611Z-bbd12137-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261224T030611Z-bbd12137-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.42 | 0.597 | not recorded | [Report](../../../summarization/campaign-20261224T024746Z-f8996124-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261224T024746Z-f8996124-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261224T024746Z-f8996124-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261224T024746Z-f8996124-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261224T024746Z-f8996124-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-json · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.56 | 0.589 | not recorded | [Report](../../../summarization/campaign-20261224T024746Z-f8996124-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261224T024746Z-f8996124-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261224T024746Z-f8996124-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261224T024746Z-f8996124-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261224T024746Z-f8996124-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b · ik_llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 1/4 proxy passes, 4 awaiting human review | 17.1 | 14.2 | 40.5 | [Report](../../../summarization/campaign-20261224T023318Z-e1288d0b-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261224T023318Z-e1288d0b-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261224T023318Z-e1288d0b-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261224T023318Z-e1288d0b-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261224T023318Z-e1288d0b-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-json · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261224T023318Z-e1288d0b-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261224T023318Z-e1288d0b-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261224T023318Z-e1288d0b-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261224T023318Z-e1288d0b-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261224T023318Z-e1288d0b-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-effort-low · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 5.47 | 2.59 | 41.4 | [Report](../../../summarization/campaign-20261223T211603Z-92293c82-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T211603Z-92293c82-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T211603Z-92293c82-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T211603Z-92293c82-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T211603Z-92293c82-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-effort-low-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 5.47 | 2.59 | 41.3 | [Report](../../../summarization/campaign-20261223T211603Z-92293c82-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T211603Z-92293c82-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T211603Z-92293c82-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T211603Z-92293c82-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T211603Z-92293c82-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · lmstudio | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 6/12 | 1/4 proxy passes, 4 awaiting human review | 15.7 | 12.8 | not recorded | [Report](../../../summarization/campaign-20261223T205158Z-f3901261-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T205158Z-f3901261-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T205158Z-f3901261-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T205158Z-f3901261-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T205158Z-f3901261-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · lmstudio | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 1/4 proxy passes, 4 awaiting human review | 15.7 | 12.8 | not recorded | [Report](../../../summarization/campaign-20261223T205158Z-f3901261-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T205158Z-f3901261-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T205158Z-f3901261-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T205158Z-f3901261-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T205158Z-f3901261-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.42 | 0.597 | not recorded | [Report](../../../summarization/campaign-20261223T185502Z-a1d6ab37-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T185502Z-a1d6ab37-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T185502Z-a1d6ab37-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T185502Z-a1d6ab37-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T185502Z-a1d6ab37-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.56 | 0.602 | not recorded | [Report](../../../summarization/campaign-20261223T185502Z-a1d6ab37-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T185502Z-a1d6ab37-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T185502Z-a1d6ab37-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T185502Z-a1d6ab37-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T185502Z-a1d6ab37-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 1/4 proxy passes, 4 awaiting human review | 16.8 | 13.9 | 41.1 | [Report](../../../summarization/campaign-20261223T184000Z-69a8bfe7-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T184000Z-69a8bfe7-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T184000Z-69a8bfe7-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T184000Z-69a8bfe7-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T184000Z-69a8bfe7-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 1/4 proxy passes, 4 awaiting human review | 16.8 | 13.9 | 41.1 | [Report](../../../summarization/campaign-20261223T184000Z-69a8bfe7-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T184000Z-69a8bfe7-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T184000Z-69a8bfe7-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T184000Z-69a8bfe7-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T184000Z-69a8bfe7-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 5.49 | 2.61 | 41.4 | [Report](../../../summarization/campaign-20261223T182754Z-5bf727fd-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T182754Z-5bf727fd-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T182754Z-5bf727fd-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T182754Z-5bf727fd-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T182754Z-5bf727fd-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 5.48 | 2.61 | 41.3 | [Report](../../../summarization/campaign-20261223T182754Z-5bf727fd-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T182754Z-5bf727fd-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T182754Z-5bf727fd-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T182754Z-5bf727fd-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T182754Z-5bf727fd-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T170327Z-dfc7aa22-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T170327Z-dfc7aa22-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T170327Z-dfc7aa22-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T170327Z-dfc7aa22-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T170327Z-dfc7aa22-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 2.18 | 0.0587 | 86.9 | [Report](../../../summarization/campaign-20261223T170327Z-dfc7aa22-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T170327Z-dfc7aa22-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T170327Z-dfc7aa22-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T170327Z-dfc7aa22-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T170327Z-dfc7aa22-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T165947Z-330f4912-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T165947Z-330f4912-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T165947Z-330f4912-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T165947Z-330f4912-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T165947Z-330f4912-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.32 | 0.0659 | 146 | [Report](../../../summarization/campaign-20261223T165947Z-330f4912-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T165947Z-330f4912-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T165947Z-330f4912-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T165947Z-330f4912-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T165947Z-330f4912-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T150854Z-3de3ab71-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T150854Z-3de3ab71-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T150854Z-3de3ab71-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T150854Z-3de3ab71-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T150854Z-3de3ab71-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b-json · ik_llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 0/4 proxy passes, 4 awaiting human review | 14.1 | 9.38 | 29.4 | [Report](../../../summarization/campaign-20261223T150854Z-3de3ab71-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T150854Z-3de3ab71-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T150854Z-3de3ab71-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T150854Z-3de3ab71-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T150854Z-3de3ab71-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T145024Z-48bc2a78-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T145024Z-48bc2a78-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T145024Z-48bc2a78-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T145024Z-48bc2a78-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T145024Z-48bc2a78-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b-json · llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 0/4 proxy passes, 4 awaiting human review | 12.8 | 8.57 | 32.3 | [Report](../../../summarization/campaign-20261223T145024Z-48bc2a78-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T145024Z-48bc2a78-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T145024Z-48bc2a78-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T145024Z-48bc2a78-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T145024Z-48bc2a78-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T141451Z-b2e3616d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T141451Z-b2e3616d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T141451Z-b2e3616d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T141451Z-b2e3616d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T141451Z-b2e3616d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 0.872 | 0.041 | 147 | [Report](../../../summarization/campaign-20261223T141451Z-b2e3616d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T141451Z-b2e3616d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T141451Z-b2e3616d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T141451Z-b2e3616d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T141451Z-b2e3616d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T141255Z-7f0a97cd-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T141255Z-7f0a97cd-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T141255Z-7f0a97cd-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T141255Z-7f0a97cd-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T141255Z-7f0a97cd-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 0.796 | 0.0826 | 168 | [Report](../../../summarization/campaign-20261223T141255Z-7f0a97cd-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T141255Z-7f0a97cd-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T141255Z-7f0a97cd-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T141255Z-7f0a97cd-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T141255Z-7f0a97cd-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T134333Z-dd2b0ff4-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T134333Z-dd2b0ff4-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T134333Z-dd2b0ff4-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T134333Z-dd2b0ff4-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T134333Z-dd2b0ff4-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 1.47 | 0.0485 | 128 | [Report](../../../summarization/campaign-20261223T134333Z-dd2b0ff4-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T134333Z-dd2b0ff4-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T134333Z-dd2b0ff4-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T134333Z-dd2b0ff4-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T134333Z-dd2b0ff4-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T134110Z-fcedb571-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T134110Z-fcedb571-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T134110Z-fcedb571-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T134110Z-fcedb571-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T134110Z-fcedb571-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 1.36 | 0.0935 | 144 | [Report](../../../summarization/campaign-20261223T134110Z-fcedb571-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T134110Z-fcedb571-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T134110Z-fcedb571-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T134110Z-fcedb571-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T134110Z-fcedb571-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.42 | 0.104 | 36.6 | [Report](../../../summarization/campaign-20261223T125948Z-1b6da656-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T125948Z-1b6da656-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T125948Z-1b6da656-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T125948Z-1b6da656-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T125948Z-1b6da656-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.37 | 0.106 | 37.2 | [Report](../../../summarization/campaign-20261223T125948Z-1b6da656-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T125948Z-1b6da656-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T125948Z-1b6da656-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T125948Z-1b6da656-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T125948Z-1b6da656-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.24 | 0.0855 | 38.5 | [Report](../../../summarization/campaign-20261223T125445Z-ec437032-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T125445Z-ec437032-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T125445Z-ec437032-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T125445Z-ec437032-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T125445Z-ec437032-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.25 | 0.0895 | 38.5 | [Report](../../../summarization/campaign-20261223T125445Z-ec437032-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T125445Z-ec437032-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T125445Z-ec437032-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T125445Z-ec437032-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T125445Z-ec437032-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T115807Z-8aef676c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T115807Z-8aef676c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T115807Z-8aef676c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T115807Z-8aef676c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T115807Z-8aef676c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 17.7 | 0.503 | 8.09 | [Report](../../../summarization/campaign-20261223T115807Z-8aef676c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T115807Z-8aef676c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T115807Z-8aef676c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T115807Z-8aef676c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T115807Z-8aef676c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T115309Z-bf1cde6a-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T115309Z-bf1cde6a-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T115309Z-bf1cde6a-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T115309Z-bf1cde6a-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T115309Z-bf1cde6a-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 4.19 | 0.205 | 37.1 | [Report](../../../summarization/campaign-20261223T115309Z-bf1cde6a-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T115309Z-bf1cde6a-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T115309Z-bf1cde6a-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T115309Z-bf1cde6a-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T115309Z-bf1cde6a-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T111505Z-3a80687c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T111505Z-3a80687c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T111505Z-3a80687c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T111505Z-3a80687c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T111505Z-3a80687c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.94 | 0.109 | 44.2 | [Report](../../../summarization/campaign-20261223T111505Z-3a80687c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T111505Z-3a80687c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T111505Z-3a80687c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T111505Z-3a80687c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T111505Z-3a80687c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T111048Z-676e4822-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T111048Z-676e4822-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T111048Z-676e4822-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T111048Z-676e4822-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T111048Z-676e4822-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.85 | 0.106 | 45.1 | [Report](../../../summarization/campaign-20261223T111048Z-676e4822-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T111048Z-676e4822-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T111048Z-676e4822-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T111048Z-676e4822-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T111048Z-676e4822-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 2/4 proxy passes, 4 awaiting human review | 0.591 | 0.027 | 203 | [Report](../../../summarization/campaign-20261220T200427Z-f9fcf489-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T200427Z-f9fcf489-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T200427Z-f9fcf489-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T200427Z-f9fcf489-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T200427Z-f9fcf489-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 2/4 proxy passes, 4 awaiting human review | 0.612 | 0.0227 | 194 | [Report](../../../summarization/campaign-20261220T200427Z-f9fcf489-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T200427Z-f9fcf489-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T200427Z-f9fcf489-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T200427Z-f9fcf489-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T200427Z-f9fcf489-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.89 | 0.326 | 209 | [Report](../../../summarization/campaign-20261220T200244Z-9162bb0e-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T200244Z-9162bb0e-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T200244Z-9162bb0e-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T200244Z-9162bb0e-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T200244Z-9162bb0e-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.88 | 0.315 | 207 | [Report](../../../summarization/campaign-20261220T200244Z-9162bb0e-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T200244Z-9162bb0e-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T200244Z-9162bb0e-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T200244Z-9162bb0e-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T200244Z-9162bb0e-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T191252Z-efd64c02-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T191252Z-efd64c02-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T191252Z-efd64c02-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T191252Z-efd64c02-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T191252Z-efd64c02-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.87 | 0.0495 | 60.4 | [Report](../../../summarization/campaign-20261220T191252Z-efd64c02-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T191252Z-efd64c02-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T191252Z-efd64c02-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T191252Z-efd64c02-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T191252Z-efd64c02-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T190615Z-69208b7d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T190615Z-69208b7d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T190615Z-69208b7d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T190615Z-69208b7d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T190615Z-69208b7d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.62 | 0.0442 | 69.6 | [Report](../../../summarization/campaign-20261220T190615Z-69208b7d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T190615Z-69208b7d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T190615Z-69208b7d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T190615Z-69208b7d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T190615Z-69208b7d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T184311Z-9c0ef422-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T184311Z-9c0ef422-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T184311Z-9c0ef422-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T184311Z-9c0ef422-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T184311Z-9c0ef422-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 2.27 | 0.0557 | 83 | [Report](../../../summarization/campaign-20261220T184311Z-9c0ef422-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T184311Z-9c0ef422-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T184311Z-9c0ef422-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T184311Z-9c0ef422-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T184311Z-9c0ef422-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T183858Z-1e5ebc0c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T183858Z-1e5ebc0c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T183858Z-1e5ebc0c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T183858Z-1e5ebc0c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T183858Z-1e5ebc0c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.43 | 0.107 | 145 | [Report](../../../summarization/campaign-20261220T183858Z-1e5ebc0c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T183858Z-1e5ebc0c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T183858Z-1e5ebc0c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T183858Z-1e5ebc0c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T183858Z-1e5ebc0c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T181006Z-6c838584-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T181006Z-6c838584-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T181006Z-6c838584-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T181006Z-6c838584-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T181006Z-6c838584-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.74 | 0.0411 | 200 | [Report](../../../summarization/campaign-20261220T181006Z-6c838584-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T181006Z-6c838584-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T181006Z-6c838584-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T181006Z-6c838584-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T181006Z-6c838584-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T180652Z-8fe654af-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T180652Z-8fe654af-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T180652Z-8fe654af-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T180652Z-8fe654af-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T180652Z-8fe654af-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.626 | 0.0433 | 240 | [Report](../../../summarization/campaign-20261220T180652Z-8fe654af-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T180652Z-8fe654af-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T180652Z-8fe654af-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T180652Z-8fe654af-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T180652Z-8fe654af-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.1-8b · ik_llama.cpp | evaluate · failed (3 failed warmups) | 4 tasks × 3 measured attempts | 3/12 | 0/4 proxy passes, 4 awaiting human review | 1.02 | 0.0199 | 125 | [Report](../../../summarization/campaign-20261220T164333Z-bc654f2d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T164333Z-bc654f2d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T164333Z-bc654f2d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T164333Z-bc654f2d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T164333Z-bc654f2d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.1-8b-json · ik_llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 1/4 proxy passes, 4 awaiting human review | 0.366 | 0.0272 | 120 | [Report](../../../summarization/campaign-20261220T164333Z-bc654f2d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T164333Z-bc654f2d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T164333Z-bc654f2d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T164333Z-bc654f2d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T164333Z-bc654f2d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.1-8b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 3/12 | 0/4 proxy passes, 4 awaiting human review | 1.01 | 0.0211 | 127 | [Report](../../../summarization/campaign-20261220T164206Z-b3a42e30-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T164206Z-b3a42e30-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T164206Z-b3a42e30-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T164206Z-b3a42e30-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T164206Z-b3a42e30-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.1-8b-json · llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 1/4 proxy passes, 4 awaiting human review | 0.342 | 0.017 | 124 | [Report](../../../summarization/campaign-20261220T164206Z-b3a42e30-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T164206Z-b3a42e30-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T164206Z-b3a42e30-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T164206Z-b3a42e30-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T164206Z-b3a42e30-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T162705Z-033c9430-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T162705Z-033c9430-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T162705Z-033c9430-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T162705Z-033c9430-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T162705Z-033c9430-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.948 | 0.202 | 176 | [Report](../../../summarization/campaign-20261220T162705Z-033c9430-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T162705Z-033c9430-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T162705Z-033c9430-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T162705Z-033c9430-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T162705Z-033c9430-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.2-3b · ik_llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 6/12 | 0/4 proxy passes, 4 awaiting human review | 0.553 | 0.017 | 266 | [Report](../../../summarization/campaign-20261220T161655Z-cfe7a19d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T161655Z-cfe7a19d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T161655Z-cfe7a19d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T161655Z-cfe7a19d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T161655Z-cfe7a19d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.2-3b-json · ik_llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 6/12 | 0/4 proxy passes, 4 awaiting human review | 0.578 | 0.0158 | 244 | [Report](../../../summarization/campaign-20261220T161655Z-cfe7a19d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T161655Z-cfe7a19d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T161655Z-cfe7a19d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T161655Z-cfe7a19d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T161655Z-cfe7a19d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.2-3b · llama.cpp | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 0/4 proxy passes, 4 awaiting human review | 0.599 | 0.0187 | 259 | [Report](../../../summarization/campaign-20261220T161542Z-3f8a256b-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T161542Z-3f8a256b-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T161542Z-3f8a256b-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T161542Z-3f8a256b-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T161542Z-3f8a256b-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.2-3b-json · llama.cpp | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 0/4 proxy passes, 4 awaiting human review | 0.601 | 0.0126 | 259 | [Report](../../../summarization/campaign-20261220T161542Z-3f8a256b-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T161542Z-3f8a256b-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T161542Z-3f8a256b-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T161542Z-3f8a256b-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T161542Z-3f8a256b-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 6.17 | 4.34 | 92.7 | [Report](../../../summarization/campaign-20261220T152633Z-6026e43a-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T152633Z-6026e43a-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T152633Z-6026e43a-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T152633Z-6026e43a-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T152633Z-6026e43a-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 6.54 | 4.55 | 87.4 | [Report](../../../summarization/campaign-20261220T152633Z-6026e43a-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T152633Z-6026e43a-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T152633Z-6026e43a-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T152633Z-6026e43a-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T152633Z-6026e43a-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 5.88 | 4.27 | 98.2 | [Report](../../../summarization/campaign-20261220T151805Z-43556910-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T151805Z-43556910-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T151805Z-43556910-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T151805Z-43556910-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T151805Z-43556910-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 6 | 4.39 | 98.1 | [Report](../../../summarization/campaign-20261220T151805Z-43556910-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T151805Z-43556910-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T151805Z-43556910-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T151805Z-43556910-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T151805Z-43556910-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 17 | 0.245 | 8.43 | [Report](../../../summarization/campaign-20261220T140603Z-852cf8a1-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T140603Z-852cf8a1-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T140603Z-852cf8a1-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T140603Z-852cf8a1-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T140603Z-852cf8a1-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 17 | 0.243 | 8.43 | [Report](../../../summarization/campaign-20261220T140603Z-852cf8a1-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T140603Z-852cf8a1-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T140603Z-852cf8a1-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T140603Z-852cf8a1-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T140603Z-852cf8a1-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 17 | 0.225 | 9.16 | [Report](../../../summarization/campaign-20261220T135017Z-f3d6fcaa-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T135017Z-f3d6fcaa-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T135017Z-f3d6fcaa-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T135017Z-f3d6fcaa-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T135017Z-f3d6fcaa-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 16.9 | 0.219 | 9.14 | [Report](../../../summarization/campaign-20261220T135017Z-f3d6fcaa-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T135017Z-f3d6fcaa-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T135017Z-f3d6fcaa-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T135017Z-f3d6fcaa-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T135017Z-f3d6fcaa-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.14 | 2.63 | 203 | [Report](../../../summarization/campaign-20261220T131128Z-4dd83738-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T131128Z-4dd83738-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T131128Z-4dd83738-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T131128Z-4dd83738-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T131128Z-4dd83738-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 3.36 | 2.83 | 187 | [Report](../../../summarization/campaign-20261220T131128Z-4dd83738-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T131128Z-4dd83738-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T131128Z-4dd83738-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T131128Z-4dd83738-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T131128Z-4dd83738-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b · llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.06 | 2.52 | 192 | [Report](../../../summarization/campaign-20261220T130800Z-72038bf5-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T130800Z-72038bf5-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T130800Z-72038bf5-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T130800Z-72038bf5-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T130800Z-72038bf5-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b-json · llama.cpp | evaluate · failed | 4 tasks × 3 measured attempts | 11/12 | 0/4 proxy passes, 4 awaiting human review | 3.08 | 2.63 | 192 | [Report](../../../summarization/campaign-20261220T130800Z-72038bf5-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T130800Z-72038bf5-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T130800Z-72038bf5-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T130800Z-72038bf5-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T130800Z-72038bf5-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | inkling-2-mini-latest · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 5.04 | 3.4 | 98.4 | [Report](../../../summarization/campaign-20261218T174715Z-fbfc42f2-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T174715Z-fbfc42f2-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T174715Z-fbfc42f2-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T174715Z-fbfc42f2-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T174715Z-fbfc42f2-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | inkling-2-mini-latest-json · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261218T174715Z-fbfc42f2-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T174715Z-fbfc42f2-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T174715Z-fbfc42f2-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T174715Z-fbfc42f2-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T174715Z-fbfc42f2-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-26b · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261218T174217Z-3a9ff65c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T174217Z-3a9ff65c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T174217Z-3a9ff65c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T174217Z-3a9ff65c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T174217Z-3a9ff65c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-26b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 0.969 | 0.0989 | 139 | [Report](../../../summarization/campaign-20261218T174217Z-3a9ff65c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T174217Z-3a9ff65c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T174217Z-3a9ff65c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T174217Z-3a9ff65c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T174217Z-3a9ff65c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | qwen3.8-27b · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.32 | 0.0934 | not recorded | [Report](../../../summarization/campaign-20261218T173049Z-5e3abe00-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T173049Z-5e3abe00-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T173049Z-5e3abe00-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T173049Z-5e3abe00-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T173049Z-5e3abe00-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | qwen3.8-27b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.32 | 0.0917 | not recorded | [Report](../../../summarization/campaign-20261218T173049Z-5e3abe00-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T173049Z-5e3abe00-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T173049Z-5e3abe00-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T173049Z-5e3abe00-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T173049Z-5e3abe00-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | qwen3.8-27b · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.27 | 0.107 | 38.5 | [Report](../../../summarization/campaign-20261218T172505Z-ef2495d3-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T172505Z-ef2495d3-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T172505Z-ef2495d3-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T172505Z-ef2495d3-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T172505Z-ef2495d3-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | qwen3.8-27b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.25 | 0.0958 | 38.6 | [Report](../../../summarization/campaign-20261218T172505Z-ef2495d3-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T172505Z-ef2495d3-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T172505Z-ef2495d3-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T172505Z-ef2495d3-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T172505Z-ef2495d3-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · koboldcpp | evaluate · failed (3 failed warmups) | 4 tasks × 3 measured attempts | 3/12 | 0/4 proxy passes, 4 awaiting human review | 3 | 0.598 | not recorded | [Report](../../../summarization/campaign-20261218T170358Z-85543440-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T170358Z-85543440-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T170358Z-85543440-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T170358Z-85543440-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T170358Z-85543440-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · koboldcpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 1/4 proxy passes, 4 awaiting human review | 3.62 | 2.81 | not recorded | [Report](../../../summarization/campaign-20261218T164122Z-63e3590a-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T164122Z-63e3590a-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T164122Z-63e3590a-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T164122Z-63e3590a-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T164122Z-63e3590a-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.23 | 0.597 | not recorded | [Report](../../../summarization/campaign-20261218T164122Z-63e3590a-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T164122Z-63e3590a-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T164122Z-63e3590a-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T164122Z-63e3590a-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T164122Z-63e3590a-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.942 | 0.597 | not recorded | [Report](../../../summarization/campaign-20261218T163813Z-28961b9b-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T163813Z-28961b9b-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T163813Z-28961b9b-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T163813Z-28961b9b-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T163813Z-28961b9b-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.09 | 0.598 | not recorded | [Report](../../../summarization/campaign-20261218T163813Z-28961b9b-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T163813Z-28961b9b-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T163813Z-28961b9b-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T163813Z-28961b9b-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T163813Z-28961b9b-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · koboldcpp | evaluate · failed (3 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261218T163522Z-91b640d4-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T163522Z-91b640d4-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T163522Z-91b640d4-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T163522Z-91b640d4-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T163522Z-91b640d4-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.938 | 0.59 | not recorded | [Report](../../../summarization/campaign-20261218T163522Z-91b640d4-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T163522Z-91b640d4-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T163522Z-91b640d4-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T163522Z-91b640d4-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T163522Z-91b640d4-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · koboldcpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261218T163011Z-897b6135-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T163011Z-897b6135-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T163011Z-897b6135-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T163011Z-897b6135-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T163011Z-897b6135-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 4.22 | 0.599 | not recorded | [Report](../../../summarization/campaign-20261218T163011Z-897b6135-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T163011Z-897b6135-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T163011Z-897b6135-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T163011Z-897b6135-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T163011Z-897b6135-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-17 | gemma4-31b-swa-compress · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261217T024926Z-69f50dd7-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261217T024926Z-69f50dd7-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261217T024926Z-69f50dd7-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261217T024926Z-69f50dd7-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261217T024926Z-69f50dd7-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-17 | gemma4-31b-swa-compress-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 4.45 | 0.278 | 29 | [Report](../../../summarization/campaign-20261217T024926Z-69f50dd7-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261217T024926Z-69f50dd7-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261217T024926Z-69f50dd7-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261217T024926Z-69f50dd7-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261217T024926Z-69f50dd7-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | muse-glimmer-30b · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261215T162950Z-d33fb3ca-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261215T162950Z-d33fb3ca-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261215T162950Z-d33fb3ca-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261215T162950Z-d33fb3ca-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261215T162950Z-d33fb3ca-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | muse-glimmer-30b · llama.cpp | evaluate · failed (3 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 1/4 proxy passes, 4 awaiting human review | 18 | 15.1 | 38.4 | [Report](../../../summarization/campaign-20261215T161843Z-01090fc6-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261215T161843Z-01090fc6-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261215T161843Z-01090fc6-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261215T161843Z-01090fc6-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261215T161843Z-01090fc6-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron3-33b · ik_llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 1/4 proxy passes, 4 awaiting human review | 1.16 | 0.104 | 116 | [Report](../../../summarization/campaign-20261215T161401Z-1d28133f-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261215T161401Z-1d28133f-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261215T161401Z-1d28133f-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261215T161401Z-1d28133f-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261215T161401Z-1d28133f-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron3-33b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.23 | 0.113 | 110 | [Report](../../../summarization/campaign-20261215T161401Z-1d28133f-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261215T161401Z-1d28133f-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261215T161401Z-1d28133f-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261215T161401Z-1d28133f-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261215T161401Z-1d28133f-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron3-33b · llama.cpp | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 1/4 proxy passes, 4 awaiting human review | 0.645 | 0.0558 | 209 | [Report](../../../summarization/campaign-20261215T161137Z-8cd43b65-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261215T161137Z-8cd43b65-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261215T161137Z-8cd43b65-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261215T161137Z-8cd43b65-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261215T161137Z-8cd43b65-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron3-33b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.65 | 0.0626 | 205 | [Report](../../../summarization/campaign-20261215T161137Z-8cd43b65-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261215T161137Z-8cd43b65-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261215T161137Z-8cd43b65-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261215T161137Z-8cd43b65-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261215T161137Z-8cd43b65-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron-3.5-lightning-latest · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.14 | 0.108 | 117 | [Report](../../../summarization/campaign-20261215T160946Z-869ea239-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261215T160946Z-869ea239-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261215T160946Z-869ea239-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261215T160946Z-869ea239-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261215T160946Z-869ea239-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron-3.5-lightning-latest-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.19 | 0.107 | 110 | [Report](../../../summarization/campaign-20261215T160946Z-869ea239-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261215T160946Z-869ea239-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261215T160946Z-869ea239-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261215T160946Z-869ea239-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261215T160946Z-869ea239-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron-3.5-lightning-latest · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.643 | 0.0444 | 208 | [Report](../../../summarization/campaign-20261215T160759Z-95c8eff7-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261215T160759Z-95c8eff7-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261215T160759Z-95c8eff7-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261215T160759Z-95c8eff7-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261215T160759Z-95c8eff7-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron-3.5-lightning-latest-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.647 | 0.0451 | 207 | [Report](../../../summarization/campaign-20261215T160759Z-95c8eff7-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261215T160759Z-95c8eff7-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261215T160759Z-95c8eff7-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261215T160759Z-95c8eff7-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261215T160759Z-95c8eff7-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llama3.1-8b · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261215T160616Z-dc62a2d0-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261215T160616Z-dc62a2d0-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261215T160616Z-dc62a2d0-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261215T160616Z-dc62a2d0-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261215T160616Z-dc62a2d0-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llama3.1-8b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.9 | 0.0243 | 120 | [Report](../../../summarization/campaign-20261215T160616Z-dc62a2d0-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261215T160616Z-dc62a2d0-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261215T160616Z-dc62a2d0-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261215T160616Z-dc62a2d0-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261215T160616Z-dc62a2d0-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llama3.1-8b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261215T160456Z-2f89247c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261215T160456Z-2f89247c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261215T160456Z-2f89247c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261215T160456Z-2f89247c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261215T160456Z-2f89247c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llama3.1-8b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.01 | 0.02 | 126 | [Report](../../../summarization/campaign-20261215T160456Z-2f89247c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261215T160456Z-2f89247c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261215T160456Z-2f89247c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261215T160456Z-2f89247c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261215T160456Z-2f89247c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | gemma4-31b · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261215T154902Z-7fee3d71-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261215T154902Z-7fee3d71-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261215T154902Z-7fee3d71-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261215T154902Z-7fee3d71-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261215T154902Z-7fee3d71-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | gemma4-31b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 22.3 | 0.741 | 5.62 | [Report](../../../summarization/campaign-20261215T154902Z-7fee3d71-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261215T154902Z-7fee3d71-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261215T154902Z-7fee3d71-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261215T154902Z-7fee3d71-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261215T154902Z-7fee3d71-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | gemma4-31b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261215T153902Z-2a3d91e6-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261215T153902Z-2a3d91e6-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261215T153902Z-2a3d91e6-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261215T153902Z-2a3d91e6-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261215T153902Z-2a3d91e6-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | gemma4-31b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 3.97 | 0.266 | 32.7 | [Report](../../../summarization/campaign-20261215T153902Z-2a3d91e6-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261215T153902Z-2a3d91e6-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261215T153902Z-2a3d91e6-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261215T153902Z-2a3d91e6-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261215T153902Z-2a3d91e6-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | laguna-xs-2.1-latest · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 2/4 proxy passes, 4 awaiting human review | 0.648 | 0.0525 | not recorded | [Report](../../../summarization/campaign-20261210T235810Z-dd2a93c4-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T235810Z-dd2a93c4-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T235810Z-dd2a93c4-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T235810Z-dd2a93c4-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T235810Z-dd2a93c4-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | laguna-xs-2.1-latest-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 2/4 proxy passes, 4 awaiting human review | 0.653 | 0.053 | not recorded | [Report](../../../summarization/campaign-20261210T235810Z-dd2a93c4-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T235810Z-dd2a93c4-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T235810Z-dd2a93c4-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T235810Z-dd2a93c4-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T235810Z-dd2a93c4-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | laguna-xs-2.1-latest · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.618 | 0.0632 | 212 | [Report](../../../summarization/campaign-20261210T235552Z-fdd1c9b1-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T235552Z-fdd1c9b1-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T235552Z-fdd1c9b1-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T235552Z-fdd1c9b1-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T235552Z-fdd1c9b1-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | laguna-xs-2.1-latest-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.619 | 0.0542 | 210 | [Report](../../../summarization/campaign-20261210T235552Z-fdd1c9b1-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T235552Z-fdd1c9b1-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T235552Z-fdd1c9b1-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T235552Z-fdd1c9b1-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T235552Z-fdd1c9b1-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | deepseek-r1-32b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261210T232927Z-6ac3ceb1-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T232927Z-6ac3ceb1-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T232927Z-6ac3ceb1-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T232927Z-6ac3ceb1-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T232927Z-6ac3ceb1-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | deepseek-r1-32b-json · lmstudio | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 0/4 proxy passes, 4 awaiting human review | 20.8 | 15.8 | not recorded | [Report](../../../summarization/campaign-20261210T232927Z-6ac3ceb1-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T232927Z-6ac3ceb1-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T232927Z-6ac3ceb1-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T232927Z-6ac3ceb1-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T232927Z-6ac3ceb1-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | deepseek-r1-32b · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261210T230953Z-8006ce32-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T230953Z-8006ce32-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T230953Z-8006ce32-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T230953Z-8006ce32-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T230953Z-8006ce32-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | deepseek-r1-32b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 18.2 | 11.8 | 24.4 | [Report](../../../summarization/campaign-20261210T230953Z-8006ce32-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T230953Z-8006ce32-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T230953Z-8006ce32-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T230953Z-8006ce32-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T230953Z-8006ce32-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-26b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261210T223900Z-327c9a11-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T223900Z-327c9a11-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T223900Z-327c9a11-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T223900Z-327c9a11-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T223900Z-327c9a11-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-26b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 0.879 | 0.0946 | not recorded | [Report](../../../summarization/campaign-20261210T223900Z-327c9a11-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T223900Z-327c9a11-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T223900Z-327c9a11-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T223900Z-327c9a11-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T223900Z-327c9a11-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-26b · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261210T223604Z-617631aa-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T223604Z-617631aa-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T223604Z-617631aa-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T223604Z-617631aa-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T223604Z-617631aa-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-26b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 0.562 | 0.0829 | 256 | [Report](../../../summarization/campaign-20261210T223604Z-617631aa-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T223604Z-617631aa-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T223604Z-617631aa-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T223604Z-617631aa-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T223604Z-617631aa-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | qwen3.8-27b · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.36 | 0.107 | not recorded | [Report](../../../summarization/campaign-20261210T221917Z-d2284961-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T221917Z-d2284961-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T221917Z-d2284961-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T221917Z-d2284961-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T221917Z-d2284961-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | qwen3.8-27b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.41 | 0.109 | not recorded | [Report](../../../summarization/campaign-20261210T221917Z-d2284961-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T221917Z-d2284961-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T221917Z-d2284961-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T221917Z-d2284961-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T221917Z-d2284961-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | qwen3.8-27b · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.18 | 0.113 | 115 | [Report](../../../summarization/campaign-20261210T221538Z-e7748562-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T221538Z-e7748562-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T221538Z-e7748562-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T221538Z-e7748562-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T221538Z-e7748562-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | qwen3.8-27b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.18 | 0.116 | 114 | [Report](../../../summarization/campaign-20261210T221538Z-e7748562-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T221538Z-e7748562-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T221538Z-e7748562-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T221538Z-e7748562-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T221538Z-e7748562-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-26b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261210T215842Z-2ce0daaf-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T215842Z-2ce0daaf-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T215842Z-2ce0daaf-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T215842Z-2ce0daaf-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T215842Z-2ce0daaf-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-26b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 1.44 | 0.0977 | not recorded | [Report](../../../summarization/campaign-20261210T215842Z-2ce0daaf-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T215842Z-2ce0daaf-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T215842Z-2ce0daaf-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T215842Z-2ce0daaf-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T215842Z-2ce0daaf-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-26b · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261210T215518Z-4bca8207-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T215518Z-4bca8207-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T215518Z-4bca8207-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T215518Z-4bca8207-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T215518Z-4bca8207-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-26b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 1.41 | 0.0935 | 137 | [Report](../../../summarization/campaign-20261210T215518Z-4bca8207-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T215518Z-4bca8207-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T215518Z-4bca8207-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T215518Z-4bca8207-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T215518Z-4bca8207-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma3-27b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261210T213646Z-2cc2dfd1-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T213646Z-2cc2dfd1-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T213646Z-2cc2dfd1-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T213646Z-2cc2dfd1-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T213646Z-2cc2dfd1-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma3-27b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 4.21 | 0.236 | not recorded | [Report](../../../summarization/campaign-20261210T213646Z-2cc2dfd1-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T213646Z-2cc2dfd1-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T213646Z-2cc2dfd1-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T213646Z-2cc2dfd1-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T213646Z-2cc2dfd1-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma3-27b · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261210T213048Z-79c8a780-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T213048Z-79c8a780-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T213048Z-79c8a780-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T213048Z-79c8a780-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T213048Z-79c8a780-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma3-27b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.89 | 0.163 | 36.5 | [Report](../../../summarization/campaign-20261210T213048Z-79c8a780-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T213048Z-79c8a780-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T213048Z-79c8a780-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T213048Z-79c8a780-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T213048Z-79c8a780-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | mistral-small3.1-24b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261210T211217Z-f8051fc7-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T211217Z-f8051fc7-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T211217Z-f8051fc7-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T211217Z-f8051fc7-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T211217Z-f8051fc7-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | mistral-small3.1-24b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.98 | 0.104 | not recorded | [Report](../../../summarization/campaign-20261210T211217Z-f8051fc7-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T211217Z-f8051fc7-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T211217Z-f8051fc7-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T211217Z-f8051fc7-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T211217Z-f8051fc7-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | mistral-small3.1-24b · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261210T210721Z-5a8217b1-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T210721Z-5a8217b1-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T210721Z-5a8217b1-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T210721Z-5a8217b1-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T210721Z-5a8217b1-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | mistral-small3.1-24b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.29 | 0.0545 | 45.5 | [Report](../../../summarization/campaign-20261210T210721Z-5a8217b1-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T210721Z-5a8217b1-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T210721Z-5a8217b1-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T210721Z-5a8217b1-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T210721Z-5a8217b1-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | kimi-vl-a3b-thinking-2506 · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261210T204133Z-590aa8ac-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T204133Z-590aa8ac-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T204133Z-590aa8ac-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T204133Z-590aa8ac-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T204133Z-590aa8ac-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | kimi-vl-a3b-thinking-2506-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.744 | 0.0598 | not recorded | [Report](../../../summarization/campaign-20261210T204133Z-590aa8ac-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T204133Z-590aa8ac-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T204133Z-590aa8ac-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T204133Z-590aa8ac-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T204133Z-590aa8ac-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | kimi-vl-a3b-thinking-2506 · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261210T203831Z-a26d4180-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T203831Z-a26d4180-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T203831Z-a26d4180-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T203831Z-a26d4180-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T203831Z-a26d4180-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | kimi-vl-a3b-thinking-2506-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.648 | 0.0684 | 238 | [Report](../../../summarization/campaign-20261210T203831Z-a26d4180-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T203831Z-a26d4180-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T203831Z-a26d4180-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T203831Z-a26d4180-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T203831Z-a26d4180-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | phi4-reasoning-plus · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261210T202919Z-95936b6b-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T202919Z-95936b6b-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T202919Z-95936b6b-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T202919Z-95936b6b-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T202919Z-95936b6b-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | phi4-reasoning-plus-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.65 | 0.0435 | not recorded | [Report](../../../summarization/campaign-20261210T202919Z-95936b6b-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T202919Z-95936b6b-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T202919Z-95936b6b-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T202919Z-95936b6b-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T202919Z-95936b6b-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | phi4-reasoning-plus · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261210T202159Z-013ca41a-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T202159Z-013ca41a-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T202159Z-013ca41a-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T202159Z-013ca41a-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T202159Z-013ca41a-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | phi4-reasoning-plus-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.86 | 0.0567 | 61.1 | [Report](../../../summarization/campaign-20261210T202159Z-013ca41a-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T202159Z-013ca41a-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T202159Z-013ca41a-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T202159Z-013ca41a-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T202159Z-013ca41a-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-e4b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261210T195554Z-756f0de6-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T195554Z-756f0de6-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T195554Z-756f0de6-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T195554Z-756f0de6-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T195554Z-756f0de6-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-e4b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.36 | 0.0632 | not recorded | [Report](../../../summarization/campaign-20261210T195554Z-756f0de6-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T195554Z-756f0de6-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T195554Z-756f0de6-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T195554Z-756f0de6-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T195554Z-756f0de6-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-e4b · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261210T195207Z-d2ee5f46-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T195207Z-d2ee5f46-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T195207Z-d2ee5f46-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T195207Z-d2ee5f46-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T195207Z-d2ee5f46-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-e4b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.32 | 0.0736 | 146 | [Report](../../../summarization/campaign-20261210T195207Z-d2ee5f46-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T195207Z-d2ee5f46-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T195207Z-d2ee5f46-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T195207Z-d2ee5f46-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T195207Z-d2ee5f46-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | summllama3.1-8b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261210T193720Z-052e50c7-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T193720Z-052e50c7-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T193720Z-052e50c7-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T193720Z-052e50c7-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T193720Z-052e50c7-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | summllama3.1-8b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.18 | 0.0231 | not recorded | [Report](../../../summarization/campaign-20261210T193720Z-052e50c7-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T193720Z-052e50c7-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T193720Z-052e50c7-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T193720Z-052e50c7-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T193720Z-052e50c7-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | summllama3.1-8b · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261210T193557Z-12d7acff-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T193557Z-12d7acff-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T193557Z-12d7acff-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T193557Z-12d7acff-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T193557Z-12d7acff-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | summllama3.1-8b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.892 | 0.0287 | 124 | [Report](../../../summarization/campaign-20261210T193557Z-12d7acff-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T193557Z-12d7acff-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T193557Z-12d7acff-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T193557Z-12d7acff-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T193557Z-12d7acff-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | dr-tulu2-4b · lmstudio | evaluate · failed (3 failed warmups) | 4 tasks × 3 measured attempts | 3/12 | 0/4 proxy passes, 4 awaiting human review | 1.09 | 0.0333 | not recorded | [Report](../../../summarization/campaign-20261210T193327Z-67609e57-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T193327Z-67609e57-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T193327Z-67609e57-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T193327Z-67609e57-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T193327Z-67609e57-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | dr-tulu2-4b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.821 | 0.0391 | not recorded | [Report](../../../summarization/campaign-20261210T193327Z-67609e57-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T193327Z-67609e57-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T193327Z-67609e57-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T193327Z-67609e57-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T193327Z-67609e57-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | dr-tulu2-4b · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261210T193137Z-077821a6-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T193137Z-077821a6-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T193137Z-077821a6-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T193137Z-077821a6-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T193137Z-077821a6-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | dr-tulu2-4b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.793 | 0.0547 | 180 | [Report](../../../summarization/campaign-20261210T193137Z-077821a6-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T193137Z-077821a6-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T193137Z-077821a6-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T193137Z-077821a6-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T193137Z-077821a6-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron-3-nano-30b · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 6.23 | 0.107 | not recorded | [Report](../../../summarization/campaign-20261210T192518Z-6614bd5d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T192518Z-6614bd5d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T192518Z-6614bd5d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T192518Z-6614bd5d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T192518Z-6614bd5d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron-3-nano-30b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 6.22 | 0.106 | not recorded | [Report](../../../summarization/campaign-20261210T192518Z-6614bd5d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T192518Z-6614bd5d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T192518Z-6614bd5d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T192518Z-6614bd5d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T192518Z-6614bd5d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron-3-nano-30b · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 2.26 | 0.062 | 69.5 | [Report](../../../summarization/campaign-20261210T191937Z-452066a1-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T191937Z-452066a1-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T191937Z-452066a1-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T191937Z-452066a1-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T191937Z-452066a1-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron-3-nano-30b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 2.27 | 0.0622 | 69.2 | [Report](../../../summarization/campaign-20261210T191937Z-452066a1-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T191937Z-452066a1-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T191937Z-452066a1-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T191937Z-452066a1-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T191937Z-452066a1-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | inkling-2-mini-latest · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 6.49 | 5.02 | not recorded | [Report](../../../summarization/campaign-20261210T191143Z-5156cf34-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T191143Z-5156cf34-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T191143Z-5156cf34-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T191143Z-5156cf34-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T191143Z-5156cf34-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | inkling-2-mini-latest-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 6.52 | 5.03 | not recorded | [Report](../../../summarization/campaign-20261210T191143Z-5156cf34-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T191143Z-5156cf34-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T191143Z-5156cf34-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T191143Z-5156cf34-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T191143Z-5156cf34-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | inkling-2-mini-latest · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.14 | 2.27 | 155 | [Report](../../../summarization/campaign-20261210T190443Z-50a5afb6-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T190443Z-50a5afb6-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T190443Z-50a5afb6-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T190443Z-50a5afb6-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T190443Z-50a5afb6-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | inkling-2-mini-latest-json · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261210T190443Z-50a5afb6-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T190443Z-50a5afb6-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T190443Z-50a5afb6-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T190443Z-50a5afb6-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T190443Z-50a5afb6-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gpt-oss-20b · lmstudio | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 1/4 proxy passes, 4 awaiting human review | 2.99 | 2.49 | not recorded | [Report](../../../summarization/campaign-20261210T185819Z-18a567c0-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T185819Z-18a567c0-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T185819Z-18a567c0-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T185819Z-18a567c0-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T185819Z-18a567c0-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gpt-oss-20b-json · lmstudio | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 1/4 proxy passes, 4 awaiting human review | 3.2 | 2.7 | not recorded | [Report](../../../summarization/campaign-20261210T185819Z-18a567c0-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T185819Z-18a567c0-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T185819Z-18a567c0-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T185819Z-18a567c0-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T185819Z-18a567c0-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gpt-oss-20b · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.635 | 0.0967 | 199 | [Report](../../../summarization/campaign-20261210T185528Z-fd018f7b-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T185528Z-fd018f7b-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T185528Z-fd018f7b-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T185528Z-fd018f7b-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T185528Z-fd018f7b-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gpt-oss-20b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.65 | 0.104 | 198 | [Report](../../../summarization/campaign-20261210T185528Z-fd018f7b-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T185528Z-fd018f7b-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T185528Z-fd018f7b-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T185528Z-fd018f7b-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T185528Z-fd018f7b-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | summllama3.2-3b · lmstudio | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 0/4 proxy passes, 4 awaiting human review | 0.579 | 0.0132 | not recorded | [Report](../../../summarization/campaign-20261210T185245Z-a5710b00-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T185245Z-a5710b00-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T185245Z-a5710b00-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T185245Z-a5710b00-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T185245Z-a5710b00-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | summllama3.2-3b-json · lmstudio | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 0/4 proxy passes, 4 awaiting human review | 0.582 | 0.0158 | not recorded | [Report](../../../summarization/campaign-20261210T185245Z-a5710b00-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T185245Z-a5710b00-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T185245Z-a5710b00-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T185245Z-a5710b00-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T185245Z-a5710b00-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | summllama3.2-3b · ollama | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 0/4 proxy passes, 4 awaiting human review | 0.565 | 0.0266 | 261 | [Report](../../../summarization/campaign-20261210T184802Z-d053d7cb-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T184802Z-d053d7cb-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T184802Z-d053d7cb-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T184802Z-d053d7cb-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T184802Z-d053d7cb-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | summllama3.2-3b-json · ollama | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 0/4 proxy passes, 4 awaiting human review | 0.565 | 0.036 | 262 | [Report](../../../summarization/campaign-20261210T184802Z-d053d7cb-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T184802Z-d053d7cb-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T184802Z-d053d7cb-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T184802Z-d053d7cb-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T184802Z-d053d7cb-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | muse-glimmer-30b · lmstudio | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 1/4 proxy passes, 4 awaiting human review | 18.9 | 15.9 | not recorded | [Report](../../../summarization/campaign-20261210T172230Z-98edbf19-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T172230Z-98edbf19-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T172230Z-98edbf19-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T172230Z-98edbf19-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T172230Z-98edbf19-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron3-33b · lmstudio | evaluate · failed (3 failed warmups) | 4 tasks × 3 measured attempts | 3/12 | 0/4 proxy passes, 4 awaiting human review | 82 | 0.653 | not recorded | [Report](../../../summarization/campaign-20261210T163417Z-51df458c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T163417Z-51df458c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T163417Z-51df458c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T163417Z-51df458c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T163417Z-51df458c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron3-33b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 82.1 | 0.682 | not recorded | [Report](../../../summarization/campaign-20261210T163417Z-51df458c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T163417Z-51df458c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T163417Z-51df458c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T163417Z-51df458c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T163417Z-51df458c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron-3.5-lightning-latest · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 76.1 | 0.05 | not recorded | [Report](../../../summarization/campaign-20261210T155255Z-3d94135c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T155255Z-3d94135c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T155255Z-3d94135c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T155255Z-3d94135c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T155255Z-3d94135c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron-3.5-lightning-latest-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 76.4 | 0.0429 | not recorded | [Report](../../../summarization/campaign-20261210T155255Z-3d94135c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T155255Z-3d94135c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T155255Z-3d94135c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T155255Z-3d94135c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T155255Z-3d94135c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | llama3.1-8b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261210T154959Z-515e9d85-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T154959Z-515e9d85-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T154959Z-515e9d85-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T154959Z-515e9d85-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T154959Z-515e9d85-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | llama3.1-8b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.887 | 0.0194 | not recorded | [Report](../../../summarization/campaign-20261210T154959Z-515e9d85-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T154959Z-515e9d85-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T154959Z-515e9d85-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T154959Z-515e9d85-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T154959Z-515e9d85-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-31b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261210T154714Z-ddce9b39-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T154714Z-ddce9b39-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T154714Z-ddce9b39-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T154714Z-ddce9b39-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T154714Z-ddce9b39-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-31b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 4.12 | 0.292 | not recorded | [Report](../../../summarization/campaign-20261210T154714Z-ddce9b39-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T154714Z-ddce9b39-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261210T154714Z-ddce9b39-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261210T154714Z-ddce9b39-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T154714Z-ddce9b39-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | muse-glimmer-30b · lmstudio | evaluate · failed | 4 tasks × 3 measured attempts | 9/12 | 0/4 proxy passes, 4 awaiting human review | 22.3 | 18.6 | not recorded | [Report](../../../summarization/campaign-20261206T212543Z-00c6af3b-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261206T212543Z-00c6af3b-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261206T212543Z-00c6af3b-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261206T212543Z-00c6af3b-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261206T212543Z-00c6af3b-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | nemotron3-33b · lmstudio | evaluate · failed (3 failed warmups) | 4 tasks × 3 measured attempts | 3/12 | 0/4 proxy passes, 4 awaiting human review | 5.1 | 0.0981 | not recorded | [Report](../../../summarization/campaign-20261206T211556Z-289ef8c4-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261206T211556Z-289ef8c4-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261206T211556Z-289ef8c4-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261206T211556Z-289ef8c4-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261206T211556Z-289ef8c4-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | nemotron3-33b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 5.03 | 0.115 | not recorded | [Report](../../../summarization/campaign-20261206T211556Z-289ef8c4-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261206T211556Z-289ef8c4-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261206T211556Z-289ef8c4-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261206T211556Z-289ef8c4-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261206T211556Z-289ef8c4-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | nemotron-3.5-lightning-latest · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 4.48 | 0.0489 | not recorded | [Report](../../../summarization/campaign-20261206T211239Z-5aa66d5d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261206T211239Z-5aa66d5d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261206T211239Z-5aa66d5d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261206T211239Z-5aa66d5d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261206T211239Z-5aa66d5d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | nemotron-3.5-lightning-latest-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 4.32 | 0.0473 | not recorded | [Report](../../../summarization/campaign-20261206T211239Z-5aa66d5d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261206T211239Z-5aa66d5d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261206T211239Z-5aa66d5d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261206T211239Z-5aa66d5d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261206T211239Z-5aa66d5d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | llama3.1-8b · lmstudio | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 0/4 proxy passes, 4 awaiting human review | 0.985 | 0.0249 | not recorded | [Report](../../../summarization/campaign-20261206T211108Z-472651a2-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261206T211108Z-472651a2-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261206T211108Z-472651a2-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261206T211108Z-472651a2-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261206T211108Z-472651a2-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | llama3.1-8b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 0.89 | 0.0231 | not recorded | [Report](../../../summarization/campaign-20261206T211108Z-472651a2-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261206T211108Z-472651a2-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261206T211108Z-472651a2-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261206T211108Z-472651a2-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261206T211108Z-472651a2-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | gemma4-31b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261206T210701Z-d8fd577f-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261206T210701Z-d8fd577f-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261206T210701Z-d8fd577f-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261206T210701Z-d8fd577f-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261206T210701Z-d8fd577f-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | gemma4-31b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 5.23 | 0.344 | not recorded | [Report](../../../summarization/campaign-20261206T210701Z-d8fd577f-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261206T210701Z-d8fd577f-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261206T210701Z-d8fd577f-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261206T210701Z-d8fd577f-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261206T210701Z-d8fd577f-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | llama3.1-8b · ollama | evaluate · failed (3 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | llama3.1-8b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.644 | 0.0331 | 127 | [Report](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron-3.5-lightning-latest · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.793 | 0.0692 | 172 | [Report](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron-3.5-lightning-latest-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.807 | 0.0647 | 169 | [Report](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron3-33b · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.38 | 0.0876 | 104 | [Report](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron3-33b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.39 | 0.0813 | 102 | [Report](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | gemma4-31b · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | gemma4-31b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 3.81 | 0.208 | 33 | [Report](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | muse-glimmer-30b · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 9.21 | 5.49 | 38.9 | [Report](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/raw/measurements.jsonl.gz) |
