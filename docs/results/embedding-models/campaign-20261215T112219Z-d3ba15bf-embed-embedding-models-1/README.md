# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-step6-llama.cpp-voyage-4-nano`. Experiment run: `embed-embedding-models-1`. Measured code: `3f3ef78401bf4b27fdaa3181b815bf7a68455026`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-84fc913f9bcf | all categories | 284 / 284 | 0.7212 | 0.5457 / 0.7557 / 0.8498 | 0.7046 | 9.34 / 25.4 | 152.4 | 1.772e+04 |
| embed-embedding-models-1-84fc913f9bcf | legal-summarization-test | 284 / 284 | 0.7212 | 0.5457 / 0.7557 / 0.8498 | 0.7046 | 9.34 / 25.4 |  |  |
| embed-embedding-models-1-8baeab1d9680 | all categories | 24 / 24 | 0.9717 | 0.8611 / 1 / 1 | 0.9667 | 13.6 / 29.4 | 172.2 | 7306 |
| embed-embedding-models-1-8baeab1d9680 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 13.8 / 28.7 |  |  |
| embed-embedding-models-1-8baeab1d9680 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 13 / 28.9 |  |  |
| embed-embedding-models-1-8baeab1d9680 | multi-relevant | 4 / 4 | 0.9838 | 0.4167 / 1 / 1 | 1 | 13.3 / 29.3 |  |  |
| embed-embedding-models-1-8baeab1d9680 | negation | 4 / 4 | 0.8467 | 0.75 / 1 / 1 | 0.8 | 13.9 / 29.1 |  |  |
| embed-embedding-models-1-8baeab1d9680 | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 16.7 / 31 |  |  |
| embed-embedding-models-1-8baeab1d9680 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 13.6 / 28.7 |  |  |
| embed-embedding-models-1-eff407c578f5 | all categories | 300 / 300 | 0.7497 | 0.6172 / 0.7941 / 0.8659 | 0.719 | 23.9 / 34.2 | 114.6 | 3.831e+04 |
| embed-embedding-models-1-eff407c578f5 | scifact-test | 300 / 300 | 0.7497 | 0.6172 / 0.7941 / 0.8659 | 0.719 | 23.9 / 34.2 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-84fc913f9bcf | none | 0 | 0 | 6534 | changed / changed | 0.07331 | voyage-4-nano-q8 |
| embed-embedding-models-1-8baeab1d9680 | none | 0 | 0 | 232 | changed / changed | 0.03775 | voyage-4-nano-q8 |
| embed-embedding-models-1-eff407c578f5 | none | 0 | 0 | 10165 | changed / changed | 0.03534 | voyage-4-nano-q8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-voyage-4-nano-original | raider-windows | windows-11-native | llama.cpp | voyage-4-nano | succeeded |
| llama.cpp-voyage-4-nano-scifact | raider-windows | windows-11-native | llama.cpp | voyage-4-nano | succeeded |
| llama.cpp-voyage-4-nano-legal | raider-windows | windows-11-native | llama.cpp | voyage-4-nano | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | voyage-4-nano | hard-negative | 12 | 0 | 12/12 | unavailable | 0.01375 | unavailable | `8baeab1d9680` |
| llama.cpp | voyage-4-nano | legal-summarization-test | 852 | 0 | 525/852 | unavailable | 0.009342 | unavailable | `84fc913f9bcf` |
| llama.cpp | voyage-4-nano | lexical | 12 | 0 | 12/12 | unavailable | 0.01299 | unavailable | `8baeab1d9680` |
| llama.cpp | voyage-4-nano | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.01335 | unavailable | `8baeab1d9680` |
| llama.cpp | voyage-4-nano | negation | 12 | 0 | 9/12 | unavailable | 0.01395 | unavailable | `8baeab1d9680` |
| llama.cpp | voyage-4-nano | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.01666 | unavailable | `8baeab1d9680` |
| llama.cpp | voyage-4-nano | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01362 | unavailable | `8baeab1d9680` |
| llama.cpp | voyage-4-nano | scifact-test | 900 | 0 | 582/900 | unavailable | 0.02394 | unavailable | `eff407c578f5` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261215T112219Z-d3ba15bf-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
