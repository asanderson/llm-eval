# summarization on raider-wsl

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-19 · gemma4-31b-swa-compress-json on ik_llama.cpp. 4 tasks × 3 measured attempts. 12/12 measured requests completed. 0/4 proxy passes, 4 awaiting human review.

[Report](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/resolved-config.json) · [CSV](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/raw/measurements.jsonl.gz)

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](summarization.json).

For the newest listed job (ik_llama.cpp-gemma4-31b-swa-compress) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1 --job summarization-summarization-1-cfffedcae3c8
```

<details><summary>Copy the input command for another job</summary>

2026-12-19 · gemma4-31b-swa-compress-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1 --job summarization-summarization-1-920b09d658dc
```

2026-12-19 · nemotron3-33b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1 --job summarization-summarization-1-8842755d14bb
```

2026-12-19 · nemotron3-33b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1 --job summarization-summarization-1-8a7dd9ded893
```

2026-12-19 · nemotron-3.5-lightning-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1 --job summarization-summarization-1-ed59a8c30508
```

2026-12-19 · nemotron-3.5-lightning-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1 --job summarization-summarization-1-d1a140474ff5
```

2026-12-19 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1 --job summarization-summarization-1-7b51d95e10a5
```

2026-12-19 · gemma4-31b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1 --job summarization-summarization-1-9c1c0556f7dc
```

2026-12-19 · muse-glimmer-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T010514Z-252762e9-summarization-summarization-1 --job summarization-summarization-1-87beda8cabd6
```

2026-12-19 · llama3.1-8b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1 --job summarization-summarization-1-7d41a087f7d1
```

2026-12-19 · llama3.1-8b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1 --job summarization-summarization-1-dd253c032439
```

2026-12-19 · muse-glimmer-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T000453Z-8a4c9c32-summarization-summarization-1 --job summarization-summarization-1-667db5b62ed6
```

2026-12-18 · nemotron3-33b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1 --job summarization-summarization-1-3d09aaf966f5
```

2026-12-18 · nemotron3-33b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1 --job summarization-summarization-1-312dc4a0d22c
```

2026-12-18 · nemotron-3.5-lightning-latest · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1 --job summarization-summarization-1-4cdd0b094b8d
```

2026-12-18 · nemotron-3.5-lightning-latest-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1 --job summarization-summarization-1-0916187a843d
```

2026-12-18 · llama3.1-8b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1 --job summarization-summarization-1-8526e91d7b2c
```

2026-12-18 · llama3.1-8b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1 --job summarization-summarization-1-71af6035335e
```

2026-12-18 · gemma4-31b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1 --job summarization-summarization-1-391eac914092
```

2026-12-18 · gemma4-31b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1 --job summarization-summarization-1-1a3609edc1ac
```

2026-12-18 · muse-glimmer-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T225218Z-ba72da2b-summarization-summarization-1 --job summarization-summarization-1-1f5e8f62452a
```

2026-12-18 · muse-glimmer-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T223938Z-143f76b3-summarization-summarization-1 --job summarization-summarization-1-7d56040a78ff
```

2026-12-18 · nemotron3-33b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1 --job summarization-summarization-1-878d3f79fe92
```

2026-12-18 · nemotron3-33b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1 --job summarization-summarization-1-9e7f9f19c2a6
```

2026-12-18 · nemotron3-33b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1 --job summarization-summarization-1-bcb86c0b4520
```

2026-12-18 · nemotron3-33b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1 --job summarization-summarization-1-928c8e43c82c
```

2026-12-18 · nemotron-3.5-lightning-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1 --job summarization-summarization-1-a099af39fc91
```

2026-12-18 · nemotron-3.5-lightning-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1 --job summarization-summarization-1-f889e6315a44
```

2026-12-18 · nemotron-3.5-lightning-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1 --job summarization-summarization-1-2bc489417784
```

2026-12-18 · nemotron-3.5-lightning-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1 --job summarization-summarization-1-6c30db5f4700
```

2026-12-18 · llama3.1-8b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1 --job summarization-summarization-1-6a0ea99fb72c
```

2026-12-18 · llama3.1-8b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1 --job summarization-summarization-1-54e0f3b8e366
```

2026-12-18 · llama3.1-8b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1 --job summarization-summarization-1-96134358ca54
```

2026-12-18 · llama3.1-8b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1 --job summarization-summarization-1-347f340931c0
```

2026-12-18 · gemma4-31b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1 --job summarization-summarization-1-1a78ed272536
```

2026-12-18 · gemma4-31b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1 --job summarization-summarization-1-f788e00fe367
```

2026-12-18 · gemma4-31b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1 --job summarization-summarization-1-e69615aff628
```

2026-12-18 · gemma4-31b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1 --job summarization-summarization-1-81e1275f8a45
```

2026-12-18 · nemotron3-33b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1 --job summarization-summarization-1-c693d1f8938e
```

2026-12-18 · nemotron3-33b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1 --job summarization-summarization-1-dcadbd47ced5
```

2026-12-18 · nemotron-3.5-lightning-latest · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1 --job summarization-summarization-1-a974d0749c90
```

2026-12-18 · nemotron-3.5-lightning-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1 --job summarization-summarization-1-94cfc5610806
```

2026-12-18 · gemma4-31b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1 --job summarization-summarization-1-94e6d3310ec5
```

2026-12-18 · gemma4-31b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1 --job summarization-summarization-1-7e98cb478519
```

2026-12-18 · muse-glimmer-30b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T204848Z-82117b91-summarization-summarization-1 --job summarization-summarization-1-877d6746fbe8
```

2026-12-18 · llama3.1-8b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1 --job summarization-summarization-1-4c8a87d7946b
```

2026-12-18 · llama3.1-8b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1 --job summarization-summarization-1-1e42f373a5a3
```

</details>

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Task quality | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-19 | gemma4-31b-swa-compress · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b-swa-compress-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 4.44 | 0.35 | 29.6 | [Report](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron3-33b · lmstudio | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 1/4 proxy passes, 4 awaiting human review | 0.682 | 0.0478 | not recorded | [Report](../../../summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron3-33b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.679 | 0.0485 | not recorded | [Report](../../../summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron-3.5-lightning-latest · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.687 | 0.0393 | not recorded | [Report](../../../summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron-3.5-lightning-latest-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.685 | 0.0388 | not recorded | [Report](../../../summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 4.1 | 0.303 | not recorded | [Report](../../../summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b · lmstudio | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 1/4 proxy passes, 4 awaiting human review | 18.7 | 15.7 | not recorded | [Report](../../../summarization/campaign-20261219T010514Z-252762e9-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T010514Z-252762e9-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T010514Z-252762e9-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T010514Z-252762e9-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T010514Z-252762e9-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | llama3.1-8b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | llama3.1-8b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.01 | 0.0132 | not recorded | [Report](../../../summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b · koboldcpp | evaluate · failed (3 failed warmups) | 4 tasks × 3 measured attempts | 3/12 | 0/4 proxy passes, 4 awaiting human review | 3.29 | 0.523 | not recorded | [Report](../../../summarization/campaign-20261219T000453Z-8a4c9c32-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T000453Z-8a4c9c32-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T000453Z-8a4c9c32-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T000453Z-8a4c9c32-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T000453Z-8a4c9c32-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · koboldcpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 1/4 proxy passes, 4 awaiting human review | 5.5 | 4.23 | not recorded | [Report](../../../summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.54 | 0.523 | not recorded | [Report](../../../summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.33 | 0.523 | not recorded | [Report](../../../summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.4 | 0.523 | not recorded | [Report](../../../summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · koboldcpp | evaluate · failed (3 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1 | 0.523 | not recorded | [Report](../../../summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · koboldcpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 4.4 | 0.523 | not recorded | [Report](../../../summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261218T225218Z-ba72da2b-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T225218Z-ba72da2b-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T225218Z-ba72da2b-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T225218Z-ba72da2b-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T225218Z-ba72da2b-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · llama.cpp | evaluate · failed (3 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 1/4 proxy passes, 4 awaiting human review | 18.2 | 15.2 | 38.1 | [Report](../../../summarization/campaign-20261218T223938Z-143f76b3-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T223938Z-143f76b3-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T223938Z-143f76b3-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T223938Z-143f76b3-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T223938Z-143f76b3-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · ik_llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 1/4 proxy passes, 4 awaiting human review | 1.26 | 0.15 | 110 | [Report](../../../summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.27 | 0.149 | 110 | [Report](../../../summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · llama.cpp | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 1/4 proxy passes, 4 awaiting human review | 0.641 | 0.0423 | 205 | [Report](../../../summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.647 | 0.0487 | 203 | [Report](../../../summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.17 | 0.0755 | 111 | [Report](../../../summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.16 | 0.0752 | 111 | [Report](../../../summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.64 | 0.034 | 206 | [Report](../../../summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.645 | 0.0335 | 205 | [Report](../../../summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · ik_llama.cpp | evaluate · failed (3 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.02 | 0.0123 | 123 | [Report](../../../summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1 | 0.00948 | 125 | [Report](../../../summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 22.6 | 0.715 | 5.55 | [Report](../../../summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 4.01 | 0.29 | 32.5 | [Report](../../../summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 5.14 | 0.0789 | 25.8 | [Report](../../../summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 6.91 | 0.0856 | 20.6 | [Report](../../../summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 2.72 | 0.0479 | 46.3 | [Report](../../../summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.16 | 0.0498 | 39.3 | [Report](../../../summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 3.88 | 0.216 | 32.6 | [Report](../../../summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 9.33 | 5.57 | 38.3 | [Report](../../../summarization/campaign-20261218T204848Z-82117b91-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T204848Z-82117b91-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T204848Z-82117b91-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T204848Z-82117b91-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T204848Z-82117b91-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · ollama | evaluate · failed (3 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.632 | 0.0134 | 126 | [Report](../../../summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1/raw/measurements.jsonl.gz) |
