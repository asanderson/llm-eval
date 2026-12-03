# summarization on raider-windows

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-02 · gemma4-31b-json on ollama. 4 tasks × 3 measured attempts. 12/12 requests completed and 0/12 checks passed.

[Report](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/resolved-config.json) · [CSV](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/raw/measurements.jsonl.gz)

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](summarization.json).

For the newest listed job (ollama-gemma4-31b) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1 --job summarization-summarization-1-ee57b8111787
```

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Checks passed | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-02 | gemma4-31b · ollama | evaluate · failed | 4 tasks × 3 measured attempts | 0/12 | 0/12 | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | gemma4-31b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/12 | 3.81 | 0.208 | 33 | [Report](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | muse-glimmer-30b · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 3/12 | 9.21 | 5.49 | 38.9 | [Report](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/raw/measurements.jsonl.gz) |
