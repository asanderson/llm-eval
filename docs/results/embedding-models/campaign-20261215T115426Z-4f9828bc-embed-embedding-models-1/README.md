# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-step6-llama.cpp-granite-embedding-english-r2`. Experiment run: `embed-embedding-models-1`. Measured code: `3f3ef78401bf4b27fdaa3181b815bf7a68455026`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-52c6a6856a79 | all categories | 284 / 284 | 0.6238 | 0.4492 / 0.6632 / 0.771 | 0.6027 | 7.9 / 24.2 | 140.9 | 1.589e+04 |
| embed-embedding-models-1-52c6a6856a79 | legal-summarization-test | 284 / 284 | 0.6238 | 0.4492 / 0.6632 / 0.771 | 0.6027 | 7.9 / 24.2 |  |  |
| embed-embedding-models-1-c00395d47919 | all categories | 24 / 24 | 0.9247 | 0.7778 / 0.9167 / 1 | 0.9097 | 14.7 / 16.6 | 175.8 | 6568 |
| embed-embedding-models-1-c00395d47919 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.8 / 16.1 |  |  |
| embed-embedding-models-1-c00395d47919 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 12.2 / 15.5 |  |  |
| embed-embedding-models-1-c00395d47919 | multi-relevant | 4 / 4 | 0.9622 | 0.4167 / 1 / 1 | 1 | 14.7 / 16.5 |  |  |
| embed-embedding-models-1-c00395d47919 | negation | 4 / 4 | 0.7468 | 0.5 / 0.75 / 1 | 0.6667 | 14.5 / 16.4 |  |  |
| embed-embedding-models-1-c00395d47919 | numeric-detail | 4 / 4 | 0.8391 | 0.75 / 0.75 / 1 | 0.7917 | 14.7 / 15.6 |  |  |
| embed-embedding-models-1-c00395d47919 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 15 / 17 |  |  |
| embed-embedding-models-1-e0ff6fc8a7d1 | all categories | 300 / 300 | 0.7587 | 0.5993 / 0.8391 / 0.8917 | 0.7213 | 24.6 / 29.3 | 105.8 | 3.237e+04 |
| embed-embedding-models-1-e0ff6fc8a7d1 | scifact-test | 300 / 300 | 0.7587 | 0.5993 / 0.8391 / 0.8917 | 0.7213 | 24.6 / 29.3 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-52c6a6856a79 | none | 0 | 0 | 6496 | changed / changed | 0.04604 | granite-embedding-english-r2-q8 |
| embed-embedding-models-1-c00395d47919 | none | 0 | 0 | 194 | changed / changed | 0.03205 | granite-embedding-english-r2-q8 |
| embed-embedding-models-1-e0ff6fc8a7d1 | none | 0 | 0 | 10127 | changed / changed | 0.04209 | granite-embedding-english-r2-q8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-granite-embedding-english-r2-original | raider-windows | windows-11-native | llama.cpp | granite-embedding-english-r2 | succeeded |
| llama.cpp-granite-embedding-english-r2-scifact | raider-windows | windows-11-native | llama.cpp | granite-embedding-english-r2 | succeeded |
| llama.cpp-granite-embedding-english-r2-legal | raider-windows | windows-11-native | llama.cpp | granite-embedding-english-r2 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | granite-embedding-english-r2 | hard-negative | 12 | 0 | 12/12 | unavailable | 0.01479 | unavailable | `c00395d47919` |
| llama.cpp | granite-embedding-english-r2 | legal-summarization-test | 852 | 0 | 426/852 | unavailable | 0.007902 | unavailable | `52c6a6856a79` |
| llama.cpp | granite-embedding-english-r2 | lexical | 12 | 0 | 12/12 | unavailable | 0.01219 | unavailable | `c00395d47919` |
| llama.cpp | granite-embedding-english-r2 | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.01472 | unavailable | `c00395d47919` |
| llama.cpp | granite-embedding-english-r2 | negation | 12 | 0 | 6/12 | unavailable | 0.01447 | unavailable | `c00395d47919` |
| llama.cpp | granite-embedding-english-r2 | numeric-detail | 12 | 0 | 9/12 | unavailable | 0.01466 | unavailable | `c00395d47919` |
| llama.cpp | granite-embedding-english-r2 | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01498 | unavailable | `c00395d47919` |
| llama.cpp | granite-embedding-english-r2 | scifact-test | 900 | 0 | 567/900 | unavailable | 0.02461 | unavailable | `e0ff6fc8a7d1` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261215T115426Z-4f9828bc-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
