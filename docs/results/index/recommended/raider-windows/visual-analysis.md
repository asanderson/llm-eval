# visual-analysis on raider-windows

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-03 · gemma3-12b-json on ollama. 5 tasks × 2 measured attempts. 10/10 measured requests completed. exact task 100.00% on 5 tasks, valid format 100.00%.

[Report](../../../visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/resolved-config.json) · [CSV](../../../visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz)

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](visual-analysis.json).

For the newest listed job (ollama-gemma3-12b-json) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-2ab761c79ff7
```

<details><summary>Copy the input command for another job</summary>

2026-12-03 · gemma3-12b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-6ae833efba7f
```

2026-12-03 · granite3.2-vision-2b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-bd0ad458daec
```

2026-12-03 · nemotron3-33b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261203T035704Z-e2784aeb-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-bc8cee0da84b
```

2026-12-02 · gemma4-31b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-ee57b8111787
```

2026-12-02 · muse-glimmer-30b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-08b7edcefd94
```

</details>

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Task quality | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-03 | gemma3-12b-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.396 | 0.155 | 84.7 | [Report](../../../visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | gemma3-12b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.535 | 0.144 | 81.6 | [Report](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | granite3.2-vision-2b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 80.00% | 0.136 | 0.0485 | 320 | [Report](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron3-33b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.34 | 0.108 | 98.7 | [Report](../../../visual-analysis/campaign-20261203T035704Z-e2784aeb-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261203T035704Z-e2784aeb-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261203T035704Z-e2784aeb-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261203T035704Z-e2784aeb-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261203T035704Z-e2784aeb-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | gemma4-31b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.795 | 0.181 | 34.6 | [Report](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | muse-glimmer-30b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 3.64 | 3.13 | 38.9 | [Report](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
