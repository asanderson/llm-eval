# visual-analysis on raider-wsl

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-19 · gemma4-31b-swa-compress on ik_llama.cpp. 5 tasks × 2 measured attempts. 10/10 measured requests completed. exact task 100.00% on 5 tasks, valid format 100.00%.

[Report](../../../visual-analysis/campaign-20261219T014822Z-7b206549-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261219T014822Z-7b206549-visualanalysis-visual-analysis-1/resolved-config.json) · [CSV](../../../visual-analysis/campaign-20261219T014822Z-7b206549-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261219T014822Z-7b206549-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz)

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](visual-analysis.json).

For the newest listed job (ik_llama.cpp-gemma4-31b-swa-compress) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261219T014822Z-7b206549-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-cfffedcae3c8
```

<details><summary>Copy the input command for another job</summary>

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
