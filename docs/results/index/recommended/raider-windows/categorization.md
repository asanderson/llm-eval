# categorization on raider-windows

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-02 · gemma4-31b on ollama. 8 tasks × 3 measured attempts. 24/24 requests completed and 24/24 checks passed.

[Report](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/resolved-config.json) · [CSV](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/raw/measurements.jsonl.gz)

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](categorization.json).

For the newest listed job (ollama-gemma4-31b) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1 --job categorization-categorization-1-ee57b8111787
```

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Checks passed | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-02 | gemma4-31b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | 24/24 | 0.609 | 0.211 | 35.2 | [Report](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | gemma4-31b · ollama | multi-label · failed | 6 tasks × 3 measured attempts | 18/18 | 18/18 | 0.698 | 0.21 | 34.8 | [Report](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-02 | gemma4-31b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | 24/24 | 0.582 | 0.21 | 35.4 | [Report](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | gemma4-31b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | 18/18 | 0.71 | 0.223 | 34.8 | [Report](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-02 | muse-glimmer-30b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | 24/24 | 2.52 | 2.22 | 39.2 | [Report](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | muse-glimmer-30b · ollama | multi-label · failed | 6 tasks × 3 measured attempts | 12/18 | 12/18 | 3.05 | 2.73 | 39.2 | [Report](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/raw/measurements.jsonl.gz) |
