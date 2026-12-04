# summarization on raider-windows

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-03 · llama3.1-8b-json on ollama. 4 tasks × 3 measured attempts. 12/12 measured requests completed. 1/4 proxy passes, 4 awaiting human review.

[Report](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/resolved-config.json) · [CSV](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/raw/measurements.jsonl.gz)

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](summarization.json).

For the newest listed job (ollama-llama3.1-8b) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1 --job summarization-summarization-1-972697305412
```

<details><summary>Copy the input command for another job</summary>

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
| 2026-12-03 | llama3.1-8b · ollama | evaluate · failed (3 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | llama3.1-8b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.644 | 0.0331 | 127 | [Report](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron-3.5-lightning-latest · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.793 | 0.0692 | 172 | [Report](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron-3.5-lightning-latest-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.807 | 0.0647 | 169 | [Report](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron3-33b · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.38 | 0.0876 | 104 | [Report](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron3-33b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.39 | 0.0813 | 102 | [Report](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | gemma4-31b · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | gemma4-31b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 3.81 | 0.208 | 33 | [Report](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | muse-glimmer-30b · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 9.21 | 5.49 | 38.9 | [Report](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/raw/measurements.jsonl.gz) |
