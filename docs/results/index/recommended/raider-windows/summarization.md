# summarization on raider-windows

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-10 · nemotron3-33b-json on lmstudio. 4 tasks × 3 measured attempts. 12/12 measured requests completed. 1/4 proxy passes, 4 awaiting human review.

[Report](../../../summarization/campaign-20261210T163417Z-51df458c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261210T163417Z-51df458c-summarization-summarization-1/resolved-config.json) · [CSV](../../../summarization/campaign-20261210T163417Z-51df458c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261210T163417Z-51df458c-summarization-summarization-1/raw/measurements.jsonl.gz)

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](summarization.json).

For the newest listed job (lmstudio-muse-glimmer-30b) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261210T172230Z-98edbf19-summarization-summarization-1 --job summarization-summarization-1-986559521b76
```

<details><summary>Copy the input command for another job</summary>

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
