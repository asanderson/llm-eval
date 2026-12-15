# decision-models on raider-windows

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-15 · llm-eval-nimble-v3 on ik_llama.cpp. 2 tasks × 3 measured attempts. 6/6 requests completed and 6/6 checks passed.

Each check asks whether the router selected the expected label. The timing covers the decision. Downstream answer quality and end-to-end generation cost require a different experiment.

[Report](../../../decision-models/campaign-20261215T201105Z-2c085407-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261215T201105Z-2c085407-routing-decision-models-1/resolved-config.json) · [CSV](../../../decision-models/campaign-20261215T201105Z-2c085407-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261215T201105Z-2c085407-routing-decision-models-1/raw/measurements.jsonl.gz)

## Matched model comparisons

A group changes the model package within one publication on one hardware configuration and runtime. The suite hashes, exact prompts, measured repetitions, scorer code and recorded request settings must match. The package includes its tokenizer and template. Failed jobs and runs with incomplete controls remain in the run history.

Times are descriptive. Host paging, model-specific defaults, cache reuse and independent sessions can be unobserved. Each row shows this run’s observed median among completed requests. Repeated prompts on one host do not establish uncertainty across machines or general model quality. The downloadable manifest contains each full comparison key and its inputs.

### ollama · 2026-11-15 · 018bb9abd028

Fixed workload and settings include 2 tasks × 3 measured attempts, protocol systemone, mode decision and hardware raider-windows. Backend version: not recorded. Comparison question: router label agreement on identical prompts.

| Model package | Completed | Checks passed | Wall time (median s) | Time until text appears (median s) | Backend decode (median tok/s) |
|---|---:|---:|---:|---:|---:|
| llm-eval-nimble:locked | 6/6 | 6/6 | 0.0602 | not recorded | not recorded |
| llm-eval-tev1:locked | 6/6 | 6/6 | 0.0412 | not recorded | not recorded |

Paired wall-time differences use llm-eval-nimble:locked as the alphabetically first reference. For each identical prompt, subtract the reference median from the other model’s median. The range spans the observed prompts. Negative values mean a shorter wait.

| Model package | Paired prompts | Median difference (s) | Observed range (s) |
|---|---:|---:|---:|
| llm-eval-tev1:locked | 2 | -0.0236 | -0.0323–-0.0148 |

### ollama · 2026-12-05 · 5369a659e963

Fixed workload and settings include 2 tasks × 3 measured attempts, protocol systemone, mode decision and hardware raider-windows. Backend version: not recorded. Comparison question: router label agreement on identical prompts.

| Model package | Completed | Checks passed | Wall time (median s) | Time until text appears (median s) | Backend decode (median tok/s) |
|---|---:|---:|---:|---:|---:|
| llm-eval-clef-flash:locked | 6/6 | 6/6 | 0.174 | not recorded | not recorded |
| llm-eval-clef:locked | 6/6 | 6/6 | 0.474 | not recorded | not recorded |
| llm-eval-d1-omni:locked | 6/6 | 6/6 | 0.015 | not recorded | not recorded |
| llm-eval-d1:locked | 6/6 | 6/6 | 0.018 | not recorded | not recorded |
| llm-eval-d3-4b-q8-0:locked | 6/6 | 6/6 | 0.0339 | not recorded | not recorded |
| llm-eval-d3-9b-q8-0:locked | 6/6 | 6/6 | 0.0607 | not recorded | not recorded |
| llm-eval-kev-4b-q8-0:locked | 6/6 | 6/6 | 0.0267 | not recorded | not recorded |
| llm-eval-kev-9b-q8-0:locked | 6/6 | 6/6 | 0.0331 | not recorded | not recorded |
| llm-eval-laya:locked | 6/6 | 6/6 | 0.016 | not recorded | not recorded |
| llm-eval-nimble-v3:locked | 6/6 | 6/6 | 0.0623 | not recorded | not recorded |
| llm-eval-nimble:locked | 6/6 | 6/6 | 0.0524 | not recorded | not recorded |
| llm-eval-pplx-decider:locked | 6/6 | 6/6 | 0.113 | not recorded | not recorded |
| llm-eval-tev1-0.8b:locked | 6/6 | 6/6 | 0.0213 | not recorded | not recorded |
| llm-eval-tev1:locked | 6/6 | 6/6 | 0.0448 | not recorded | not recorded |

Paired wall-time differences use llm-eval-clef-flash:locked as the alphabetically first reference. For each identical prompt, subtract the reference median from the other model’s median. The range spans the observed prompts. Negative values mean a shorter wait.

| Model package | Paired prompts | Median difference (s) | Observed range (s) |
|---|---:|---:|---:|
| llm-eval-clef:locked | 2 | 0.302 | 0.294–0.311 |
| llm-eval-d1-omni:locked | 2 | -0.156 | -0.163–-0.15 |
| llm-eval-d1:locked | 2 | -0.154 | -0.157–-0.15 |
| llm-eval-d3-4b-q8-0:locked | 2 | -0.137 | -0.144–-0.13 |
| llm-eval-d3-9b-q8-0:locked | 2 | -0.111 | -0.116–-0.106 |
| llm-eval-kev-4b-q8-0:locked | 2 | -0.145 | -0.15–-0.14 |
| llm-eval-kev-9b-q8-0:locked | 2 | -0.135 | -0.149–-0.121 |
| llm-eval-laya:locked | 2 | -0.156 | -0.163–-0.149 |
| llm-eval-nimble-v3:locked | 2 | -0.114 | -0.126–-0.102 |
| llm-eval-nimble:locked | 2 | -0.12 | -0.126–-0.113 |
| llm-eval-pplx-decider:locked | 2 | -0.0495 | -0.0554–-0.0436 |
| llm-eval-tev1-0.8b:locked | 2 | -0.15 | -0.162–-0.139 |
| llm-eval-tev1:locked | 2 | -0.127 | -0.134–-0.119 |

### ollama · 2026-11-08 · 6c73b6de9709

Fixed workload and settings include 2 tasks × 3 measured attempts, protocol systemone, mode decision and hardware raider-windows. Backend version: not recorded. Comparison question: router label agreement on identical prompts.

| Model package | Completed | Checks passed | Wall time (median s) | Time until text appears (median s) | Backend decode (median tok/s) |
|---|---:|---:|---:|---:|---:|
| llm-eval-nimble:locked | 6/6 | 6/6 | 0.0496 | not recorded | not recorded |
| llm-eval-tev1:locked | 6/6 | 6/6 | 0.0284 | not recorded | not recorded |

Paired wall-time differences use llm-eval-nimble:locked as the alphabetically first reference. For each identical prompt, subtract the reference median from the other model’s median. The range spans the observed prompts. Negative values mean a shorter wait.

| Model package | Paired prompts | Median difference (s) | Observed range (s) |
|---|---:|---:|---:|
| llm-eval-tev1:locked | 2 | -0.0214 | -0.0222–-0.0206 |

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](decision-models.json).

For the newest listed job (ik-llama-cpp-nimble-v3) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261215T201105Z-2c085407-routing-decision-models-1 --job routing-decision-models-1-ad4c187debcb
```

<details><summary>Copy the input command for another job</summary>

2026-12-15 · llm-eval-nimble · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261215T201036Z-97a68e8f-routing-decision-models-1 --job routing-decision-models-1-85e0c62d90e9
```

2026-12-15 · llm-eval-kev-9b-q8-0 · llama.cpp

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261215T201008Z-1279263f-routing-decision-models-1 --job routing-decision-models-1-69c14e78e652
```

2026-12-15 · llm-eval-kev-4b-q8-0 · llama.cpp

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261215T200937Z-85d89ff6-routing-decision-models-1 --job routing-decision-models-1-7860a2891ff3
```

2026-12-15 · llm-eval-d3-9b-q8-0 · llama.cpp

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261215T200912Z-7ad0ed2c-routing-decision-models-1 --job routing-decision-models-1-e77ad5a05631
```

2026-12-15 · llm-eval-d3-4b-q8-0 · llama.cpp

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261215T200840Z-66e9b5a3-routing-decision-models-1 --job routing-decision-models-1-a39b774b5422
```

2026-12-15 · llm-eval-laya · llama.cpp

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261215T200817Z-a054fac6-routing-decision-models-1 --job routing-decision-models-1-56c5a49672fa
```

2026-12-15 · llm-eval-d1-omni · llama.cpp

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261215T200800Z-097b9e94-routing-decision-models-1 --job routing-decision-models-1-040c31df9cf9
```

2026-12-15 · llm-eval-d1 · llama.cpp

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261215T200744Z-f3e7d24c-routing-decision-models-1 --job routing-decision-models-1-20784872fd99
```

2026-12-15 · llm-eval-clef-flash · llama.cpp

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261215T200723Z-15510d63-routing-decision-models-1 --job routing-decision-models-1-2af5aa5fa59f
```

2026-12-15 · llm-eval-clef · llama.cpp

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261215T200649Z-c7356724-routing-decision-models-1 --job routing-decision-models-1-10e633472f71
```

2026-12-15 · llm-eval-pplx-decider · llama.cpp

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261215T200558Z-5c440ebe-routing-decision-models-1 --job routing-decision-models-1-b50f21851b07
```

2026-12-15 · llm-eval-nimble-v3 · llama.cpp

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261215T200513Z-e48f80e4-routing-decision-models-1 --job routing-decision-models-1-bf420a05a76e
```

2026-12-15 · llm-eval-tev1-0.8b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261215T200442Z-f951b86d-routing-decision-models-1 --job routing-decision-models-1-a8e1ce9cd7a8
```

2026-12-15 · llm-eval-tev1 · llama.cpp

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261215T200424Z-bde497ee-routing-decision-models-1 --job routing-decision-models-1-5ec7f64b4ffb
```

2026-12-15 · llm-eval-nimble · llama.cpp

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261215T200359Z-d3f2f9d4-routing-decision-models-1 --job routing-decision-models-1-2fe757eed826
```

2026-12-05 · llm-eval-clef-flash:locked · ollama

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1 --job routing-decision-models-1-53692552efaa
```

2026-12-05 · llm-eval-clef:locked · ollama

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1 --job routing-decision-models-1-a1e2ba931f57
```

2026-12-05 · llm-eval-d1-omni:locked · ollama

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1 --job routing-decision-models-1-90cc75dfb194
```

2026-12-05 · llm-eval-d1:locked · ollama

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1 --job routing-decision-models-1-5ade21e0220c
```

2026-12-05 · llm-eval-d3-4b-q8-0:locked · ollama

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1 --job routing-decision-models-1-b292eafaafa5
```

2026-12-05 · llm-eval-d3-9b-q8-0:locked · ollama

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1 --job routing-decision-models-1-abe4b38f4468
```

2026-12-05 · llm-eval-kev-4b-q8-0:locked · ollama

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1 --job routing-decision-models-1-5ef4489def37
```

2026-12-05 · llm-eval-kev-9b-q8-0:locked · ollama

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1 --job routing-decision-models-1-74eb85d60232
```

2026-12-05 · llm-eval-laya:locked · ollama

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1 --job routing-decision-models-1-092a8887aaae
```

2026-12-05 · llm-eval-nimble-v3:locked · ollama

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1 --job routing-decision-models-1-03dec26b1639
```

2026-12-05 · llm-eval-nimble:locked · ollama

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1 --job routing-decision-models-1-389a241fd7b8
```

2026-12-05 · llm-eval-pplx-decider:locked · ollama

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1 --job routing-decision-models-1-7e8302fbb63e
```

2026-12-05 · llm-eval-tev1-0.8b:locked · ollama

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1 --job routing-decision-models-1-e1434f47a6fe
```

2026-12-05 · llm-eval-tev1:locked · ollama

```sh
llm-eval result-inputs --input docs/results/decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1 --job routing-decision-models-1-25eff864a7d1
```

2026-11-15 · llm-eval-nimble:locked · ollama

```sh
llm-eval result-inputs --input docs/results/llm-routing/campaign-20261115T130420Z-a4e6c761-routing-llm-routing-1 --job routing-llm-routing-1-389a241fd7b8
```

2026-11-15 · llm-eval-tev1:locked · ollama

```sh
llm-eval result-inputs --input docs/results/llm-routing/campaign-20261115T130420Z-a4e6c761-routing-llm-routing-1 --job routing-llm-routing-1-25eff864a7d1
```

2026-11-08 · llm-eval-nimble:locked · ollama

```sh
llm-eval result-inputs --input docs/results/llm-routing/campaign-20261108T035738Z-332b0246-routing-llm-routing-1 --job routing-llm-routing-1-389a241fd7b8
```

2026-11-08 · llm-eval-tev1:locked · ollama

```sh
llm-eval result-inputs --input docs/results/llm-routing/campaign-20261108T035738Z-332b0246-routing-llm-routing-1 --job routing-llm-routing-1-25eff864a7d1
```

</details>

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Checks passed | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-15 | llm-eval-nimble-v3 · ik_llama.cpp | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0617 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261215T201105Z-2c085407-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261215T201105Z-2c085407-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261215T201105Z-2c085407-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261215T201105Z-2c085407-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261215T201105Z-2c085407-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llm-eval-nimble · ik_llama.cpp | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.064 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261215T201036Z-97a68e8f-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261215T201036Z-97a68e8f-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261215T201036Z-97a68e8f-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261215T201036Z-97a68e8f-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261215T201036Z-97a68e8f-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llm-eval-kev-9b-q8-0 · llama.cpp | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0315 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261215T201008Z-1279263f-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261215T201008Z-1279263f-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261215T201008Z-1279263f-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261215T201008Z-1279263f-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261215T201008Z-1279263f-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llm-eval-kev-4b-q8-0 · llama.cpp | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0316 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261215T200937Z-85d89ff6-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261215T200937Z-85d89ff6-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261215T200937Z-85d89ff6-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261215T200937Z-85d89ff6-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261215T200937Z-85d89ff6-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llm-eval-d3-9b-q8-0 · llama.cpp | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0493 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261215T200912Z-7ad0ed2c-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261215T200912Z-7ad0ed2c-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261215T200912Z-7ad0ed2c-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261215T200912Z-7ad0ed2c-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261215T200912Z-7ad0ed2c-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llm-eval-d3-4b-q8-0 · llama.cpp | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0403 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261215T200840Z-66e9b5a3-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261215T200840Z-66e9b5a3-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261215T200840Z-66e9b5a3-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261215T200840Z-66e9b5a3-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261215T200840Z-66e9b5a3-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llm-eval-laya · llama.cpp | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.016 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261215T200817Z-a054fac6-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261215T200817Z-a054fac6-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261215T200817Z-a054fac6-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261215T200817Z-a054fac6-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261215T200817Z-a054fac6-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llm-eval-d1-omni · llama.cpp | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0309 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261215T200800Z-097b9e94-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261215T200800Z-097b9e94-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261215T200800Z-097b9e94-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261215T200800Z-097b9e94-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261215T200800Z-097b9e94-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llm-eval-d1 · llama.cpp | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0141 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261215T200744Z-f3e7d24c-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261215T200744Z-f3e7d24c-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261215T200744Z-f3e7d24c-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261215T200744Z-f3e7d24c-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261215T200744Z-f3e7d24c-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llm-eval-clef-flash · llama.cpp | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0557 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261215T200723Z-15510d63-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261215T200723Z-15510d63-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261215T200723Z-15510d63-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261215T200723Z-15510d63-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261215T200723Z-15510d63-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llm-eval-clef · llama.cpp | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.127 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261215T200649Z-c7356724-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261215T200649Z-c7356724-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261215T200649Z-c7356724-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261215T200649Z-c7356724-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261215T200649Z-c7356724-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llm-eval-pplx-decider · llama.cpp | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.112 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261215T200558Z-5c440ebe-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261215T200558Z-5c440ebe-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261215T200558Z-5c440ebe-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261215T200558Z-5c440ebe-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261215T200558Z-5c440ebe-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llm-eval-nimble-v3 · llama.cpp | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0541 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261215T200513Z-e48f80e4-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261215T200513Z-e48f80e4-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261215T200513Z-e48f80e4-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261215T200513Z-e48f80e4-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261215T200513Z-e48f80e4-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llm-eval-tev1-0.8b · llama.cpp | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0391 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261215T200442Z-f951b86d-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261215T200442Z-f951b86d-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261215T200442Z-f951b86d-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261215T200442Z-f951b86d-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261215T200442Z-f951b86d-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llm-eval-tev1 · llama.cpp | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0313 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261215T200424Z-bde497ee-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261215T200424Z-bde497ee-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261215T200424Z-bde497ee-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261215T200424Z-bde497ee-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261215T200424Z-bde497ee-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | llm-eval-nimble · llama.cpp | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0482 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261215T200359Z-d3f2f9d4-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261215T200359Z-d3f2f9d4-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261215T200359Z-d3f2f9d4-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261215T200359Z-d3f2f9d4-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261215T200359Z-d3f2f9d4-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | llm-eval-clef-flash:locked · ollama | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.174 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | llm-eval-clef:locked · ollama | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.474 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | llm-eval-d1-omni:locked · ollama | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.015 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | llm-eval-d1:locked · ollama | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.018 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | llm-eval-d3-4b-q8-0:locked · ollama | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0339 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | llm-eval-d3-9b-q8-0:locked · ollama | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0607 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | llm-eval-kev-4b-q8-0:locked · ollama | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0267 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | llm-eval-kev-9b-q8-0:locked · ollama | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0331 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | llm-eval-laya:locked · ollama | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.016 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | llm-eval-nimble-v3:locked · ollama | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0623 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | llm-eval-nimble:locked · ollama | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0524 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | llm-eval-pplx-decider:locked · ollama | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.113 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | llm-eval-tev1-0.8b:locked · ollama | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0213 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | llm-eval-tev1:locked · ollama | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0448 | not recorded | not recorded | [Report](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) · [Config](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/resolved-config.json) · [Manifest](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/manifest.json) · [CSV](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/summary.csv) · [Raw](../../../decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | llm-eval-nimble:locked · ollama | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0602 | not recorded | not recorded | [Report](../../../llm-routing/campaign-20261115T130420Z-a4e6c761-routing-llm-routing-1/README.md) · [Config](../../../llm-routing/campaign-20261115T130420Z-a4e6c761-routing-llm-routing-1/resolved-config.json) · [Manifest](../../../llm-routing/campaign-20261115T130420Z-a4e6c761-routing-llm-routing-1/manifest.json) · [CSV](../../../llm-routing/campaign-20261115T130420Z-a4e6c761-routing-llm-routing-1/summary.csv) · [Raw](../../../llm-routing/campaign-20261115T130420Z-a4e6c761-routing-llm-routing-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | llm-eval-tev1:locked · ollama | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0412 | not recorded | not recorded | [Report](../../../llm-routing/campaign-20261115T130420Z-a4e6c761-routing-llm-routing-1/README.md) · [Config](../../../llm-routing/campaign-20261115T130420Z-a4e6c761-routing-llm-routing-1/resolved-config.json) · [Manifest](../../../llm-routing/campaign-20261115T130420Z-a4e6c761-routing-llm-routing-1/manifest.json) · [CSV](../../../llm-routing/campaign-20261115T130420Z-a4e6c761-routing-llm-routing-1/summary.csv) · [Raw](../../../llm-routing/campaign-20261115T130420Z-a4e6c761-routing-llm-routing-1/raw/measurements.jsonl.gz) |
| 2026-11-08 | llm-eval-nimble:locked · ollama | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0496 | not recorded | not recorded | [Report](../../../llm-routing/campaign-20261108T035738Z-332b0246-routing-llm-routing-1/README.md) · [Config](../../../llm-routing/campaign-20261108T035738Z-332b0246-routing-llm-routing-1/resolved-config.json) · [Manifest](../../../llm-routing/campaign-20261108T035738Z-332b0246-routing-llm-routing-1/manifest.json) · [CSV](../../../llm-routing/campaign-20261108T035738Z-332b0246-routing-llm-routing-1/summary.csv) · [Raw](../../../llm-routing/campaign-20261108T035738Z-332b0246-routing-llm-routing-1/raw/measurements.jsonl.gz) |
| 2026-11-08 | llm-eval-tev1:locked · ollama | decision · succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0284 | not recorded | not recorded | [Report](../../../llm-routing/campaign-20261108T035738Z-332b0246-routing-llm-routing-1/README.md) · [Config](../../../llm-routing/campaign-20261108T035738Z-332b0246-routing-llm-routing-1/resolved-config.json) · [Manifest](../../../llm-routing/campaign-20261108T035738Z-332b0246-routing-llm-routing-1/manifest.json) · [CSV](../../../llm-routing/campaign-20261108T035738Z-332b0246-routing-llm-routing-1/summary.csv) · [Raw](../../../llm-routing/campaign-20261108T035738Z-332b0246-routing-llm-routing-1/raw/measurements.jsonl.gz) |
