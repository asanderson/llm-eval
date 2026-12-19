# categorization on raider-wsl

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-19 · gemma4-31b-swa-compress on ik_llama.cpp. 8 tasks × 3 measured attempts. 24/24 measured requests completed. correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00%.

[Report](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/resolved-config.json) · [CSV](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/raw/measurements.jsonl.gz)

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](categorization.json).

For the newest listed job (ik_llama.cpp-gemma4-31b-swa-compress) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1 --job categorization-categorization-1-cfffedcae3c8
```

<details><summary>Copy the input command for another job</summary>

2026-12-19 · gemma4-31b-swa-compress · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2 --job categorization-categorization-2-cfffedcae3c8
```

2026-12-19 · gemma4-31b-swa-compress-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1 --job categorization-categorization-1-920b09d658dc
```

2026-12-19 · gemma4-31b-swa-compress-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2 --job categorization-categorization-2-920b09d658dc
```

2026-12-19 · nemotron3-33b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1 --job categorization-categorization-1-8842755d14bb
```

2026-12-19 · nemotron3-33b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2 --job categorization-categorization-2-8842755d14bb
```

2026-12-19 · nemotron3-33b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1 --job categorization-categorization-1-8a7dd9ded893
```

2026-12-19 · nemotron3-33b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2 --job categorization-categorization-2-8a7dd9ded893
```

2026-12-19 · nemotron-3.5-lightning-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1 --job categorization-categorization-1-ed59a8c30508
```

2026-12-19 · nemotron-3.5-lightning-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2 --job categorization-categorization-2-ed59a8c30508
```

2026-12-19 · nemotron-3.5-lightning-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1 --job categorization-categorization-1-d1a140474ff5
```

2026-12-19 · nemotron-3.5-lightning-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2 --job categorization-categorization-2-d1a140474ff5
```

2026-12-19 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1 --job categorization-categorization-1-7b51d95e10a5
```

2026-12-19 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2 --job categorization-categorization-2-7b51d95e10a5
```

2026-12-19 · gemma4-31b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1 --job categorization-categorization-1-9c1c0556f7dc
```

2026-12-19 · gemma4-31b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2 --job categorization-categorization-2-9c1c0556f7dc
```

2026-12-19 · muse-glimmer-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-1 --job categorization-categorization-1-87beda8cabd6
```

2026-12-19 · muse-glimmer-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-2 --job categorization-categorization-2-87beda8cabd6
```

2026-12-19 · llama3.1-8b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1 --job categorization-categorization-1-7d41a087f7d1
```

2026-12-19 · llama3.1-8b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2 --job categorization-categorization-2-7d41a087f7d1
```

2026-12-19 · llama3.1-8b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1 --job categorization-categorization-1-dd253c032439
```

2026-12-19 · llama3.1-8b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2 --job categorization-categorization-2-dd253c032439
```

2026-12-19 · muse-glimmer-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-1 --job categorization-categorization-1-667db5b62ed6
```

2026-12-19 · muse-glimmer-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-2 --job categorization-categorization-2-667db5b62ed6
```

2026-12-18 · nemotron3-33b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1 --job categorization-categorization-1-3d09aaf966f5
```

2026-12-18 · nemotron3-33b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2 --job categorization-categorization-2-3d09aaf966f5
```

2026-12-18 · nemotron3-33b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1 --job categorization-categorization-1-312dc4a0d22c
```

2026-12-18 · nemotron3-33b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2 --job categorization-categorization-2-312dc4a0d22c
```

2026-12-18 · nemotron-3.5-lightning-latest · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1 --job categorization-categorization-1-4cdd0b094b8d
```

2026-12-18 · nemotron-3.5-lightning-latest · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2 --job categorization-categorization-2-4cdd0b094b8d
```

2026-12-18 · nemotron-3.5-lightning-latest-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1 --job categorization-categorization-1-0916187a843d
```

2026-12-18 · nemotron-3.5-lightning-latest-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2 --job categorization-categorization-2-0916187a843d
```

2026-12-18 · llama3.1-8b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1 --job categorization-categorization-1-8526e91d7b2c
```

2026-12-18 · llama3.1-8b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2 --job categorization-categorization-2-8526e91d7b2c
```

2026-12-18 · llama3.1-8b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1 --job categorization-categorization-1-71af6035335e
```

2026-12-18 · llama3.1-8b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2 --job categorization-categorization-2-71af6035335e
```

2026-12-18 · gemma4-31b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1 --job categorization-categorization-1-391eac914092
```

2026-12-18 · gemma4-31b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2 --job categorization-categorization-2-391eac914092
```

2026-12-18 · gemma4-31b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1 --job categorization-categorization-1-1a3609edc1ac
```

2026-12-18 · gemma4-31b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2 --job categorization-categorization-2-1a3609edc1ac
```

2026-12-18 · muse-glimmer-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-1 --job categorization-categorization-1-1f5e8f62452a
```

2026-12-18 · muse-glimmer-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-2 --job categorization-categorization-2-1f5e8f62452a
```

2026-12-18 · muse-glimmer-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-1 --job categorization-categorization-1-7d56040a78ff
```

2026-12-18 · muse-glimmer-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-2 --job categorization-categorization-2-7d56040a78ff
```

2026-12-18 · nemotron3-33b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1 --job categorization-categorization-1-878d3f79fe92
```

2026-12-18 · nemotron3-33b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2 --job categorization-categorization-2-878d3f79fe92
```

2026-12-18 · nemotron3-33b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1 --job categorization-categorization-1-9e7f9f19c2a6
```

2026-12-18 · nemotron3-33b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2 --job categorization-categorization-2-9e7f9f19c2a6
```

2026-12-18 · nemotron3-33b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1 --job categorization-categorization-1-bcb86c0b4520
```

2026-12-18 · nemotron3-33b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2 --job categorization-categorization-2-bcb86c0b4520
```

2026-12-18 · nemotron3-33b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1 --job categorization-categorization-1-928c8e43c82c
```

2026-12-18 · nemotron3-33b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2 --job categorization-categorization-2-928c8e43c82c
```

2026-12-18 · nemotron-3.5-lightning-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1 --job categorization-categorization-1-a099af39fc91
```

2026-12-18 · nemotron-3.5-lightning-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2 --job categorization-categorization-2-a099af39fc91
```

2026-12-18 · nemotron-3.5-lightning-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1 --job categorization-categorization-1-f889e6315a44
```

2026-12-18 · nemotron-3.5-lightning-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2 --job categorization-categorization-2-f889e6315a44
```

2026-12-18 · nemotron-3.5-lightning-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1 --job categorization-categorization-1-2bc489417784
```

2026-12-18 · nemotron-3.5-lightning-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2 --job categorization-categorization-2-2bc489417784
```

2026-12-18 · nemotron-3.5-lightning-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1 --job categorization-categorization-1-6c30db5f4700
```

2026-12-18 · nemotron-3.5-lightning-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2 --job categorization-categorization-2-6c30db5f4700
```

2026-12-18 · llama3.1-8b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1 --job categorization-categorization-1-6a0ea99fb72c
```

2026-12-18 · llama3.1-8b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2 --job categorization-categorization-2-6a0ea99fb72c
```

2026-12-18 · llama3.1-8b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1 --job categorization-categorization-1-54e0f3b8e366
```

2026-12-18 · llama3.1-8b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2 --job categorization-categorization-2-54e0f3b8e366
```

2026-12-18 · llama3.1-8b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1 --job categorization-categorization-1-96134358ca54
```

2026-12-18 · llama3.1-8b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2 --job categorization-categorization-2-96134358ca54
```

2026-12-18 · llama3.1-8b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1 --job categorization-categorization-1-347f340931c0
```

2026-12-18 · llama3.1-8b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2 --job categorization-categorization-2-347f340931c0
```

2026-12-18 · gemma4-31b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1 --job categorization-categorization-1-1a78ed272536
```

2026-12-18 · gemma4-31b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2 --job categorization-categorization-2-1a78ed272536
```

2026-12-18 · gemma4-31b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1 --job categorization-categorization-1-f788e00fe367
```

2026-12-18 · gemma4-31b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2 --job categorization-categorization-2-f788e00fe367
```

2026-12-18 · gemma4-31b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1 --job categorization-categorization-1-e69615aff628
```

2026-12-18 · gemma4-31b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2 --job categorization-categorization-2-e69615aff628
```

2026-12-18 · gemma4-31b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1 --job categorization-categorization-1-81e1275f8a45
```

2026-12-18 · gemma4-31b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2 --job categorization-categorization-2-81e1275f8a45
```

2026-12-18 · nemotron3-33b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1 --job categorization-categorization-1-c693d1f8938e
```

2026-12-18 · nemotron3-33b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2 --job categorization-categorization-2-c693d1f8938e
```

2026-12-18 · nemotron3-33b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1 --job categorization-categorization-1-dcadbd47ced5
```

2026-12-18 · nemotron3-33b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2 --job categorization-categorization-2-dcadbd47ced5
```

2026-12-18 · nemotron-3.5-lightning-latest · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1 --job categorization-categorization-1-a974d0749c90
```

2026-12-18 · nemotron-3.5-lightning-latest · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2 --job categorization-categorization-2-a974d0749c90
```

2026-12-18 · nemotron-3.5-lightning-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1 --job categorization-categorization-1-94cfc5610806
```

2026-12-18 · nemotron-3.5-lightning-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2 --job categorization-categorization-2-94cfc5610806
```

2026-12-18 · gemma4-31b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1 --job categorization-categorization-1-94e6d3310ec5
```

2026-12-18 · gemma4-31b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2 --job categorization-categorization-2-94e6d3310ec5
```

2026-12-18 · gemma4-31b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1 --job categorization-categorization-1-7e98cb478519
```

2026-12-18 · gemma4-31b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2 --job categorization-categorization-2-7e98cb478519
```

2026-12-18 · muse-glimmer-30b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-1 --job categorization-categorization-1-877d6746fbe8
```

2026-12-18 · muse-glimmer-30b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-2 --job categorization-categorization-2-877d6746fbe8
```

2026-12-18 · llama3.1-8b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1 --job categorization-categorization-1-4c8a87d7946b
```

2026-12-18 · llama3.1-8b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2 --job categorization-categorization-2-4c8a87d7946b
```

2026-12-18 · llama3.1-8b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1 --job categorization-categorization-1-1e42f373a5a3
```

2026-12-18 · llama3.1-8b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2 --job categorization-categorization-2-1e42f373a5a3
```

</details>

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Task quality | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-19 | gemma4-31b-swa-compress · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.646 | 0.218 | 31.8 | [Report](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b-swa-compress · ik_llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 0.764 | 0.219 | 31.3 | [Report](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b-swa-compress-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.853 | 0.342 | 31 | [Report](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b-swa-compress-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.952 | 0.338 | 30.7 | [Report](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron3-33b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.135 | 0.0478 | not recorded | [Report](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron3-33b · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.156 | 0.048 | not recorded | [Report](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron3-33b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.135 | 0.0492 | not recorded | [Report](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron3-33b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.156 | 0.0485 | not recorded | [Report](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron-3.5-lightning-latest · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.114 | 0.0394 | not recorded | [Report](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron-3.5-lightning-latest · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.153 | 0.0389 | not recorded | [Report](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron-3.5-lightning-latest-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.114 | 0.0397 | not recorded | [Report](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron-3.5-lightning-latest-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.152 | 0.0393 | not recorded | [Report](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.63 | 0.245 | not recorded | [Report](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.776 | 0.245 | not recorded | [Report](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.808 | 0.359 | not recorded | [Report](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.953 | 0.359 | not recorded | [Report](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | llama3.1-8b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.126 | 0.0135 | not recorded | [Report](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | llama3.1-8b · lmstudio | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 36.11%, accepted 33.33% | 0.166 | 0.0137 | not recorded | [Report](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | llama3.1-8b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.125 | 0.0136 | not recorded | [Report](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | llama3.1-8b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.212 | 0.0368 | not recorded | [Report](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.585 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b · koboldcpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.645 | 0.523 | not recorded | [Report](../../../categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · koboldcpp | single-label · failed (2 failed warmups) | 8 tasks × 3 measured attempts | 18/24 | correct label 75.00% on 8 tasks, macro-F1 88.89%, accepted 75.00% | 0.972 | 0.817 | not recorded | [Report](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · koboldcpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.524 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · koboldcpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.524 | 0.523 | not recorded | [Report](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.524 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · koboldcpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.524 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.524 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · koboldcpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.524 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.524 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · koboldcpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.523 | 0.523 | not recorded | [Report](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.524 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · koboldcpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.524 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.636 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · koboldcpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 0.746 | 0.523 | not recorded | [Report](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.647 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · koboldcpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.788 | 0.523 | not recorded | [Report](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.126 | 0.0434 | 213 | [Report](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.143 | 0.0425 | 212 | [Report](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.126 | 0.0433 | 213 | [Report](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.143 | 0.0427 | 212 | [Report](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.103 | 0.0338 | 213 | [Report](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.139 | 0.0337 | 210 | [Report](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.104 | 0.0344 | 213 | [Report](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.139 | 0.0348 | 213 | [Report](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.123 | 0.0115 | 134 | [Report](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · ik_llama.cpp | multi-label · failed (5 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 36.11%, accepted 33.33% | 0.148 | 0.0115 | 132 | [Report](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.125 | 0.0119 | 133 | [Report](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.21 | 0.0356 | 129 | [Report](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.12 | 0.00942 | 136 | [Report](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · llama.cpp | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 36.11%, accepted 33.33% | 0.143 | 0.0094 | 135 | [Report](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.12 | 0.00954 | 135 | [Report](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.205 | 0.0329 | 131 | [Report](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 2.28 | 0.18 | 6.25 | [Report](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · ik_llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 2.83 | 0.171 | 6.25 | [Report](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 3.15 | 0.702 | 6.17 | [Report](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 3.78 | 0.696 | 6.06 | [Report](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.612 | 0.236 | 34.9 | [Report](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 0.717 | 0.234 | 34.4 | [Report](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.792 | 0.35 | 34.2 | [Report](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.927 | 0.347 | 33.9 | [Report](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.747 | 0.0846 | 27.9 | [Report](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.758 | 0.0798 | 32.8 | [Report](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.559 | 0.073 | 30.6 | [Report](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.582 | 0.0773 | 30.1 | [Report](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.295 | 0.0494 | 60.4 | [Report](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.376 | 0.0496 | 74.1 | [Report](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.227 | 0.0522 | 84.9 | [Report](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.36 | 0.0511 | 74.8 | [Report](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.65 | 0.244 | 34.9 | [Report](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · ollama | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.754 | 0.238 | 34.3 | [Report](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.646 | 0.25 | 34.8 | [Report](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.741 | 0.242 | 34.4 | [Report](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 2.54 | 2.23 | 38.7 | [Report](../../../categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · ollama | multi-label · failed (2 failed warmups) | 6 tasks × 3 measured attempts | 12/18 | exact set 66.67% on 6 tasks, macro-F1 68.89%, accepted 66.67% | 3.09 | 2.76 | 38.7 | [Report](../../../categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.118 | 0.0103 | 139 | [Report](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · ollama | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.176 | 0.0107 | 133 | [Report](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.12 | 0.0105 | 137 | [Report](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · ollama | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.169 | 0.0106 | 133 | [Report](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2/raw/measurements.jsonl.gz) |
