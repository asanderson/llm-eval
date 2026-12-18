# model-offloading on raider-windows-20-layers

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-17 · llama33-70b on llama.cpp. 4 tasks × 3 measured attempts. 12/12 requests completed and unscored checks passed.

[Report](../../../model-offloading/campaign-20261217T133209Z-7f6c597a-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261217T133209Z-7f6c597a-offload-model-offloading-1/resolved-config.json) · [CSV](../../../model-offloading/campaign-20261217T133209Z-7f6c597a-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261217T133209Z-7f6c597a-offload-model-offloading-1/raw/measurements.jsonl.gz)

## Matched model comparisons

A group changes the model package within one publication on one hardware configuration and runtime. The suite hashes, exact prompts, measured repetitions, scorer code and recorded request settings must match. The package includes its tokenizer and template. Failed jobs and runs with incomplete controls remain in the run history.

No two successful model packages have complete matching controls in these bundles.

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](model-offloading.json).

For the newest listed job (llama33-70b-q4km) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261217T133209Z-7f6c597a-offload-model-offloading-1 --job offload-model-offloading-1-3f9bbd0237b9
```

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Checks passed | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-17 | llama33-70b · llama.cpp | matched-performance · succeeded | 4 tasks × 3 measured attempts | 12/12 | unscored | 47.6 | 15.4 | 2.41 | [Report](../../../model-offloading/campaign-20261217T133209Z-7f6c597a-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261217T133209Z-7f6c597a-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261217T133209Z-7f6c597a-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261217T133209Z-7f6c597a-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261217T133209Z-7f6c597a-offload-model-offloading-1/raw/measurements.jsonl.gz) |
