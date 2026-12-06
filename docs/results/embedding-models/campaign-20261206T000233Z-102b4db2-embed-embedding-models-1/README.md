# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-models-lmstudio-qwen3-embedding-4b`. Experiment run: `embed-embedding-models-1`. Measured code: `4b66d4a90cf6b6b16a2d64dc416c2bd57eeaa80b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-15c41a1f49e2 | all categories | 284 / 284 | 0.6622 | 0.4898 / 0.7179 / 0.7857 | 0.6416 | 31.8 / 42.6 | 38.5 | unavailable |
| embed-embedding-models-1-15c41a1f49e2 | legal-summarization-test | 284 / 284 | 0.6622 | 0.4898 / 0.7179 / 0.7857 | 0.6416 | 31.8 / 42.6 |  |  |
| embed-embedding-models-1-388a949ab460 | all categories | 24 / 24 | 0.9616 | 0.8194 / 1 / 1 | 0.9514 | 28.6 / 43.6 | 55.1 | unavailable |
| embed-embedding-models-1-388a949ab460 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 27.9 / 43.3 |  |  |
| embed-embedding-models-1-388a949ab460 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 31.8 / 43.5 |  |  |
| embed-embedding-models-1-388a949ab460 | multi-relevant | 4 / 4 | 0.9867 | 0.4167 / 1 / 1 | 1 | 30.1 / 43.8 |  |  |
| embed-embedding-models-1-388a949ab460 | negation | 4 / 4 | 0.7827 | 0.5 / 1 / 1 | 0.7083 | 32.5 / 43.9 |  |  |
| embed-embedding-models-1-388a949ab460 | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 31.2 / 42.5 |  |  |
| embed-embedding-models-1-388a949ab460 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 20.1 / 33.9 |  |  |
| embed-embedding-models-1-aa3d1607354a | all categories | 300 / 300 | 0.7848 | 0.6141 / 0.8755 / 0.925 | 0.7433 | 31.7 / 44.1 | 20.35 | unavailable |
| embed-embedding-models-1-aa3d1607354a | scifact-test | 300 / 300 | 0.7848 | 0.6141 / 0.8755 / 0.925 | 0.7433 | 31.7 / 44.1 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-15c41a1f49e2 | none | 0 | 0 | 6496 | changed / changed | 0.3348 | qwen3-embedding-4b-q8 |
| embed-embedding-models-1-388a949ab460 | none | 0 | 0 | 194 | changed / changed | 0.1892 | qwen3-embedding-4b-q8 |
| embed-embedding-models-1-aa3d1607354a | none | 0 | 0 | 10127 | changed / changed | 0.2284 | qwen3-embedding-4b-q8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-qwen3-embedding-4b-original | raider-windows | windows-11-native | lmstudio | qwen3-embedding-4b | succeeded |
| lmstudio-qwen3-embedding-4b-scifact | raider-windows | windows-11-native | lmstudio | qwen3-embedding-4b | succeeded |
| lmstudio-qwen3-embedding-4b-legal | raider-windows | windows-11-native | lmstudio | qwen3-embedding-4b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | qwen3-embedding-4b | hard-negative | 12 | 0 | 12/12 | unavailable | 0.02788 | unavailable | `388a949ab460` |
| lmstudio | qwen3-embedding-4b | legal-summarization-test | 852 | 0 | 462/852 | unavailable | 0.0318 | unavailable | `15c41a1f49e2` |
| lmstudio | qwen3-embedding-4b | lexical | 12 | 0 | 12/12 | unavailable | 0.03176 | unavailable | `388a949ab460` |
| lmstudio | qwen3-embedding-4b | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.03006 | unavailable | `388a949ab460` |
| lmstudio | qwen3-embedding-4b | negation | 12 | 0 | 6/12 | unavailable | 0.03249 | unavailable | `388a949ab460` |
| lmstudio | qwen3-embedding-4b | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.03117 | unavailable | `388a949ab460` |
| lmstudio | qwen3-embedding-4b | paraphrase | 12 | 0 | 12/12 | unavailable | 0.02015 | unavailable | `388a949ab460` |
| lmstudio | qwen3-embedding-4b | scifact-test | 900 | 0 | 579/900 | unavailable | 0.03169 | unavailable | `aa3d1607354a` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
