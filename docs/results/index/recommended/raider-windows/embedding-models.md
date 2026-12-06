# embedding-models on raider-windows

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-05 · nomic-embed-text-v1.5 on ollama. 284 tasks × 3 measured attempts. 852/852 measured requests completed. nDCG@10 61.47% on 284 queries, recall@10 76.30%, 147 passages/s indexed.

[Report](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/resolved-config.json) · [CSV](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/raw/measurements.jsonl.gz)

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](embedding-models.json).

For the newest listed job (ollama-nomic-embed-text-v1.5-legal) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1 --job embed-embedding-models-1-b5353e391d19
```

<details><summary>Copy the input command for another job</summary>

2026-12-05 · nomic-embed-text-v1.5 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1 --job embed-embedding-models-1-18e2d3bd4530
```

2026-12-05 · nomic-embed-text-v1.5 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1 --job embed-embedding-models-1-f9f1015098ca
```

</details>

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Task quality | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-05 | nomic-embed-text-v1.5 · ollama | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 61.47% on 284 queries, recall@10 76.30%, 147 passages/s indexed | 0.0255 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | nomic-embed-text-v1.5 · ollama | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 92.71% on 24 queries, recall@10 100.00%, 178 passages/s indexed | 0.0112 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | nomic-embed-text-v1.5 · ollama | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 70.49% on 300 queries, recall@10 84.29%, 130 passages/s indexed | 0.0287 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/raw/measurements.jsonl.gz) |
