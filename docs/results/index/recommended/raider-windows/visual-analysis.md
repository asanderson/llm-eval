# visual-analysis on raider-windows

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-10 · muse-glimmer-30b on lmstudio. 5 tasks × 2 measured attempts. 10/10 measured requests completed. exact task 60.00% on 5 tasks, valid format 60.00%.

[Report](../../../visual-analysis/campaign-20261210T181730Z-1e49ad16-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T181730Z-1e49ad16-visualanalysis-visual-analysis-1/resolved-config.json) · [CSV](../../../visual-analysis/campaign-20261210T181730Z-1e49ad16-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T181730Z-1e49ad16-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz)

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](visual-analysis.json).

For the newest listed job (lmstudio-muse-glimmer-30b) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T181730Z-1e49ad16-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-986559521b76
```

<details><summary>Copy the input command for another job</summary>

2026-12-10 · nemotron3-33b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T181552Z-741584bb-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-36db5cee16b5
```

2026-12-10 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T181433Z-76f6865f-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-f7c3caf1531d
```

2026-12-10 · granite3.2-vision-2b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T181335Z-61216fa3-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-fb8bfa234b16
```

2026-12-10 · gemma3-12b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-bb6fc5fed624
```

2026-12-10 · gemma3-12b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-78d5726b40ce
```

2026-12-06 · muse-glimmer-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261206T214843Z-0827cc34-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-986559521b76
```

2026-12-06 · nemotron3-33b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261206T214702Z-c9987d16-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-36db5cee16b5
```

2026-12-06 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261206T214227Z-f8c021be-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-f7c3caf1531d
```

2026-12-06 · granite3.2-vision-2b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261206T214127Z-afd8fbf2-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-fb8bfa234b16
```

2026-12-06 · gemma3-12b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-bb6fc5fed624
```

2026-12-06 · gemma3-12b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-78d5726b40ce
```

2026-12-03 · gemma3-12b-json · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-2ab761c79ff7
```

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
| 2026-12-10 | muse-glimmer-30b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 60.00% on 5 tasks, valid format 60.00% | 5.84 | 5.49 | not recorded | [Report](../../../visual-analysis/campaign-20261210T181730Z-1e49ad16-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T181730Z-1e49ad16-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T181730Z-1e49ad16-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T181730Z-1e49ad16-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T181730Z-1e49ad16-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron3-33b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 1.89 | 0.107 | not recorded | [Report](../../../visual-analysis/campaign-20261210T181552Z-741584bb-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T181552Z-741584bb-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T181552Z-741584bb-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T181552Z-741584bb-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T181552Z-741584bb-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-31b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.818 | 0.177 | not recorded | [Report](../../../visual-analysis/campaign-20261210T181433Z-76f6865f-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T181433Z-76f6865f-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T181433Z-76f6865f-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T181433Z-76f6865f-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T181433Z-76f6865f-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | granite3.2-vision-2b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 80.00% | 0.115 | 0.0233 | not recorded | [Report](../../../visual-analysis/campaign-20261210T181335Z-61216fa3-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T181335Z-61216fa3-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T181335Z-61216fa3-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T181335Z-61216fa3-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T181335Z-61216fa3-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma3-12b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.595 | 0.135 | not recorded | [Report](../../../visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma3-12b-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.553 | 0.164 | not recorded | [Report](../../../visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | muse-glimmer-30b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 8.28 | 7.83 | not recorded | [Report](../../../visual-analysis/campaign-20261206T214843Z-0827cc34-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261206T214843Z-0827cc34-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261206T214843Z-0827cc34-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261206T214843Z-0827cc34-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261206T214843Z-0827cc34-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | nemotron3-33b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 1.3 | 0.135 | not recorded | [Report](../../../visual-analysis/campaign-20261206T214702Z-c9987d16-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261206T214702Z-c9987d16-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261206T214702Z-c9987d16-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261206T214702Z-c9987d16-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261206T214702Z-c9987d16-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | gemma4-31b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 1.07 | 0.226 | not recorded | [Report](../../../visual-analysis/campaign-20261206T214227Z-f8c021be-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261206T214227Z-f8c021be-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261206T214227Z-f8c021be-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261206T214227Z-f8c021be-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261206T214227Z-f8c021be-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | granite3.2-vision-2b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 80.00% | 0.136 | 0.0331 | not recorded | [Report](../../../visual-analysis/campaign-20261206T214127Z-afd8fbf2-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261206T214127Z-afd8fbf2-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261206T214127Z-afd8fbf2-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261206T214127Z-afd8fbf2-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261206T214127Z-afd8fbf2-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | gemma3-12b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.676 | 0.149 | not recorded | [Report](../../../visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | gemma3-12b-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.666 | 0.191 | not recorded | [Report](../../../visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | gemma3-12b-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.396 | 0.155 | 84.7 | [Report](../../../visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | gemma3-12b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.535 | 0.144 | 81.6 | [Report](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | granite3.2-vision-2b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 80.00% | 0.136 | 0.0485 | 320 | [Report](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron3-33b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.34 | 0.108 | 98.7 | [Report](../../../visual-analysis/campaign-20261203T035704Z-e2784aeb-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261203T035704Z-e2784aeb-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261203T035704Z-e2784aeb-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261203T035704Z-e2784aeb-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261203T035704Z-e2784aeb-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | gemma4-31b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.795 | 0.181 | 34.6 | [Report](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | muse-glimmer-30b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 3.64 | 3.13 | 38.9 | [Report](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
