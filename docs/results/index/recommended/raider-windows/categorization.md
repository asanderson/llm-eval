# categorization on raider-windows

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-10 · nemotron3-33b on lmstudio. 8 tasks × 3 measured attempts. 24/24 measured requests completed. correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50%.

[Report](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/resolved-config.json) · [CSV](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/raw/measurements.jsonl.gz)

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](categorization.json).

For the newest listed job (lmstudio-muse-glimmer-30b) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-1 --job categorization-categorization-1-986559521b76
```

<details><summary>Copy the input command for another job</summary>

2026-12-10 · muse-glimmer-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-2 --job categorization-categorization-2-986559521b76
```

2026-12-10 · nemotron3-33b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1 --job categorization-categorization-1-36db5cee16b5
```

2026-12-10 · nemotron3-33b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2 --job categorization-categorization-2-36db5cee16b5
```

2026-12-10 · nemotron3-33b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1 --job categorization-categorization-1-197bc71f6d1e
```

2026-12-10 · nemotron3-33b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2 --job categorization-categorization-2-197bc71f6d1e
```

2026-12-10 · nemotron-3.5-lightning-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1 --job categorization-categorization-1-5847d26eb495
```

2026-12-10 · nemotron-3.5-lightning-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2 --job categorization-categorization-2-5847d26eb495
```

2026-12-10 · nemotron-3.5-lightning-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1 --job categorization-categorization-1-76c30705f102
```

2026-12-10 · nemotron-3.5-lightning-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2 --job categorization-categorization-2-76c30705f102
```

2026-12-10 · llama3.1-8b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1 --job categorization-categorization-1-98071d66a0fb
```

2026-12-10 · llama3.1-8b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2 --job categorization-categorization-2-98071d66a0fb
```

2026-12-10 · llama3.1-8b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1 --job categorization-categorization-1-b29f0973e5a4
```

2026-12-10 · llama3.1-8b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2 --job categorization-categorization-2-b29f0973e5a4
```

2026-12-10 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1 --job categorization-categorization-1-f7c3caf1531d
```

2026-12-10 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2 --job categorization-categorization-2-f7c3caf1531d
```

2026-12-10 · gemma4-31b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1 --job categorization-categorization-1-51601c66c246
```

2026-12-10 · gemma4-31b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2 --job categorization-categorization-2-51601c66c246
```

2026-12-06 · muse-glimmer-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-1 --job categorization-categorization-1-986559521b76
```

2026-12-06 · muse-glimmer-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-2 --job categorization-categorization-2-986559521b76
```

2026-12-06 · nemotron3-33b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1 --job categorization-categorization-1-36db5cee16b5
```

2026-12-06 · nemotron3-33b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2 --job categorization-categorization-2-36db5cee16b5
```

2026-12-06 · nemotron3-33b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1 --job categorization-categorization-1-197bc71f6d1e
```

2026-12-06 · nemotron3-33b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2 --job categorization-categorization-2-197bc71f6d1e
```

2026-12-06 · nemotron-3.5-lightning-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1 --job categorization-categorization-1-5847d26eb495
```

2026-12-06 · nemotron-3.5-lightning-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2 --job categorization-categorization-2-5847d26eb495
```

2026-12-06 · nemotron-3.5-lightning-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1 --job categorization-categorization-1-76c30705f102
```

2026-12-06 · nemotron-3.5-lightning-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2 --job categorization-categorization-2-76c30705f102
```

2026-12-06 · llama3.1-8b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1 --job categorization-categorization-1-98071d66a0fb
```

2026-12-06 · llama3.1-8b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2 --job categorization-categorization-2-98071d66a0fb
```

2026-12-06 · llama3.1-8b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1 --job categorization-categorization-1-b29f0973e5a4
```

2026-12-06 · llama3.1-8b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2 --job categorization-categorization-2-b29f0973e5a4
```

2026-12-06 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1 --job categorization-categorization-1-f7c3caf1531d
```

2026-12-06 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2 --job categorization-categorization-2-f7c3caf1531d
```

2026-12-06 · gemma4-31b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1 --job categorization-categorization-1-51601c66c246
```

2026-12-06 · gemma4-31b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2 --job categorization-categorization-2-51601c66c246
```

2026-12-03 · llama3.1-8b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1 --job categorization-categorization-1-972697305412
```

2026-12-03 · llama3.1-8b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2 --job categorization-categorization-2-972697305412
```

2026-12-03 · llama3.1-8b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1 --job categorization-categorization-1-0b82b3de2b62
```

2026-12-03 · llama3.1-8b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2 --job categorization-categorization-2-0b82b3de2b62
```

2026-12-03 · nemotron-3.5-lightning-latest · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1 --job categorization-categorization-1-600260516dde
```

2026-12-03 · nemotron-3.5-lightning-latest · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2 --job categorization-categorization-2-600260516dde
```

2026-12-03 · nemotron-3.5-lightning-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1 --job categorization-categorization-1-eef0412959bd
```

2026-12-03 · nemotron-3.5-lightning-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2 --job categorization-categorization-2-eef0412959bd
```

2026-12-03 · nemotron3-33b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1 --job categorization-categorization-1-bc8cee0da84b
```

2026-12-03 · nemotron3-33b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2 --job categorization-categorization-2-bc8cee0da84b
```

2026-12-03 · nemotron3-33b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1 --job categorization-categorization-1-c4e0892e297b
```

2026-12-03 · nemotron3-33b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2 --job categorization-categorization-2-c4e0892e297b
```

2026-12-02 · gemma4-31b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1 --job categorization-categorization-1-ee57b8111787
```

2026-12-02 · gemma4-31b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2 --job categorization-categorization-2-ee57b8111787
```

2026-12-02 · gemma4-31b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1 --job categorization-categorization-1-61f3f2e16b4a
```

2026-12-02 · gemma4-31b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2 --job categorization-categorization-2-61f3f2e16b4a
```

2026-12-02 · muse-glimmer-30b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1 --job categorization-categorization-1-08b7edcefd94
```

2026-12-02 · muse-glimmer-30b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2 --job categorization-categorization-2-08b7edcefd94
```

</details>

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Task quality | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-10 | muse-glimmer-30b · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | muse-glimmer-30b · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron3-33b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 12.3 | 0.669 | not recorded | [Report](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron3-33b · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 14.7 | 0.674 | not recorded | [Report](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron3-33b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 11.4 | 0.623 | not recorded | [Report](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron3-33b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 14.5 | 0.667 | not recorded | [Report](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron-3.5-lightning-latest · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 8.09 | 0.0461 | not recorded | [Report](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron-3.5-lightning-latest · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 13.7 | 0.0468 | not recorded | [Report](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron-3.5-lightning-latest-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 8.68 | 0.0434 | not recorded | [Report](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron-3.5-lightning-latest-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 13.6 | 0.0474 | not recorded | [Report](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | llama3.1-8b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.129 | 0.0177 | not recorded | [Report](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | llama3.1-8b · lmstudio | multi-label · failed (5 failed warmups) | 6 tasks × 3 measured attempts | 3/18 | exact set 16.67% on 6 tasks, macro-F1 16.67%, accepted 16.67% | 0.125 | 0.0232 | not recorded | [Report](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | llama3.1-8b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.128 | 0.0177 | not recorded | [Report](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | llama3.1-8b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.224 | 0.044 | not recorded | [Report](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-31b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.625 | 0.234 | not recorded | [Report](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-31b · lmstudio | multi-label · failed | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 0.732 | 0.228 | not recorded | [Report](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-31b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.797 | 0.341 | not recorded | [Report](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-31b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.909 | 0.333 | not recorded | [Report](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-06 | muse-glimmer-30b · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | muse-glimmer-30b · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-06 | nemotron3-33b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.816 | 0.111 | not recorded | [Report](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | nemotron3-33b · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.98 | 0.105 | not recorded | [Report](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-06 | nemotron3-33b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.82 | 0.111 | not recorded | [Report](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | nemotron3-33b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.973 | 0.109 | not recorded | [Report](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-06 | nemotron-3.5-lightning-latest · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.591 | 0.0437 | not recorded | [Report](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | nemotron-3.5-lightning-latest · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.861 | 0.0456 | not recorded | [Report](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-06 | nemotron-3.5-lightning-latest-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.581 | 0.0435 | not recorded | [Report](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | nemotron-3.5-lightning-latest-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.861 | 0.0466 | not recorded | [Report](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-06 | llama3.1-8b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.157 | 0.0225 | not recorded | [Report](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | llama3.1-8b · lmstudio | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 36.11%, accepted 33.33% | 0.198 | 0.0284 | not recorded | [Report](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-06 | llama3.1-8b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.16 | 0.0188 | not recorded | [Report](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | llama3.1-8b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.266 | 0.047 | not recorded | [Report](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-06 | gemma4-31b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.727 | 0.25 | not recorded | [Report](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | gemma4-31b · lmstudio | multi-label · failed | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 0.895 | 0.263 | not recorded | [Report](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-06 | gemma4-31b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.951 | 0.392 | not recorded | [Report](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | gemma4-31b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 1.19 | 0.392 | not recorded | [Report](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-03 | llama3.1-8b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.128 | 0.0235 | 145 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | llama3.1-8b · ollama | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.171 | 0.0196 | 139 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-03 | llama3.1-8b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.131 | 0.0292 | 142 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | llama3.1-8b-json · ollama | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.176 | 0.0302 | 139 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron-3.5-lightning-latest · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.149 | 0.0528 | 155 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron-3.5-lightning-latest · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.182 | 0.0514 | 159 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron-3.5-lightning-latest-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.165 | 0.0577 | 138 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron-3.5-lightning-latest-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.206 | 0.0663 | 152 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron3-33b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.253 | 0.0758 | 96.7 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron3-33b · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.302 | 0.0873 | 97.1 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron3-33b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.231 | 0.0726 | 95 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron3-33b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.261 | 0.0736 | 96.5 | [Report](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-02 | gemma4-31b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.609 | 0.211 | 35.2 | [Report](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | gemma4-31b · ollama | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.698 | 0.21 | 34.8 | [Report](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-02 | gemma4-31b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.582 | 0.21 | 35.4 | [Report](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | gemma4-31b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.71 | 0.223 | 34.8 | [Report](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-02 | muse-glimmer-30b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 2.52 | 2.22 | 39.2 | [Report](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | muse-glimmer-30b · ollama | multi-label · failed (2 failed warmups) | 6 tasks × 3 measured attempts | 12/18 | exact set 66.67% on 6 tasks, macro-F1 68.89%, accepted 66.67% | 3.05 | 2.73 | 39.2 | [Report](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/raw/measurements.jsonl.gz) |
