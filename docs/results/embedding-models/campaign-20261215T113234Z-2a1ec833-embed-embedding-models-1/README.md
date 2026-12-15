# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-step6-llama.cpp-embeddinggemma-2`. Experiment run: `embed-embedding-models-1`. Measured code: `3f3ef78401bf4b27fdaa3181b815bf7a68455026`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-45a55884c63f | all categories | 300 / 300 | 0.8625 | 0.7399 / 0.8994 / 0.9476 | 0.8398 | 26.9 / 40.5 | 72.38 | 2.287e+04 |
| embed-embedding-models-1-45a55884c63f | scifact-test | 300 / 300 | 0.8625 | 0.7399 / 0.8994 / 0.9476 | 0.8398 | 26.9 / 40.5 |  |  |
| embed-embedding-models-1-57670f3d6b20 | all categories | 24 / 24 | 0.9776 | 0.8611 / 1 / 1 | 0.9722 | 14.9 / 30.8 | 93.38 | 4068 |
| embed-embedding-models-1-57670f3d6b20 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.8 / 15.6 |  |  |
| embed-embedding-models-1-57670f3d6b20 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.6 / 30.1 |  |  |
| embed-embedding-models-1-57670f3d6b20 | multi-relevant | 4 / 4 | 0.9908 | 0.4167 / 1 / 1 | 1 | 15.3 / 19.2 |  |  |
| embed-embedding-models-1-57670f3d6b20 | negation | 4 / 4 | 0.875 | 0.75 / 1 / 1 | 0.8333 | 15 / 22.3 |  |  |
| embed-embedding-models-1-57670f3d6b20 | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.8 / 32.1 |  |  |
| embed-embedding-models-1-57670f3d6b20 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 16.5 / 30.8 |  |  |
| embed-embedding-models-1-a1c667b267b7 | all categories | 284 / 284 | 0.6199 | 0.4565 / 0.6582 / 0.7385 | 0.6065 | 22.9 / 25.8 | 86.53 | 1.015e+04 |
| embed-embedding-models-1-a1c667b267b7 | legal-summarization-test | 284 / 284 | 0.6199 | 0.4565 / 0.6582 / 0.7385 | 0.6065 | 22.9 / 25.8 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-45a55884c63f | none | 0 | 0 | 10147 | changed / changed | 0.05699 | embeddinggemma-2-q8 |
| embed-embedding-models-1-57670f3d6b20 | none | 0 | 0 | 214 | changed / changed | 0.02666 | embeddinggemma-2-q8 |
| embed-embedding-models-1-a1c667b267b7 | none | 0 | 0 | 6516 | changed / changed | 0.1014 | embeddinggemma-2-q8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-embeddinggemma-2-original | raider-windows | windows-11-native | llama.cpp | embeddinggemma-2 | succeeded |
| llama.cpp-embeddinggemma-2-scifact | raider-windows | windows-11-native | llama.cpp | embeddinggemma-2 | succeeded |
| llama.cpp-embeddinggemma-2-legal | raider-windows | windows-11-native | llama.cpp | embeddinggemma-2 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | embeddinggemma-2 | hard-negative | 12 | 0 | 12/12 | unavailable | 0.01477 | unavailable | `57670f3d6b20` |
| llama.cpp | embeddinggemma-2 | legal-summarization-test | 852 | 0 | 438/852 | unavailable | 0.0229 | unavailable | `a1c667b267b7` |
| llama.cpp | embeddinggemma-2 | lexical | 12 | 0 | 12/12 | unavailable | 0.01461 | unavailable | `57670f3d6b20` |
| llama.cpp | embeddinggemma-2 | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.01528 | unavailable | `57670f3d6b20` |
| llama.cpp | embeddinggemma-2 | negation | 12 | 0 | 9/12 | unavailable | 0.01496 | unavailable | `57670f3d6b20` |
| llama.cpp | embeddinggemma-2 | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.01484 | unavailable | `57670f3d6b20` |
| llama.cpp | embeddinggemma-2 | paraphrase | 12 | 0 | 12/12 | unavailable | 0.0165 | unavailable | `57670f3d6b20` |
| llama.cpp | embeddinggemma-2 | scifact-test | 900 | 0 | 702/900 | unavailable | 0.0269 | unavailable | `45a55884c63f` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261215T113234Z-2a1ec833-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
