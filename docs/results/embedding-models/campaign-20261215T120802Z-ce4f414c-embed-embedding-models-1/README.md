# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-step6-llama.cpp-nomic-embed-text-v2-moe`. Experiment run: `embed-embedding-models-1`. Measured code: `3f3ef78401bf4b27fdaa3181b815bf7a68455026`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-7fd42d0e8eab | all categories | 300 / 300 | 0.674 | 0.5208 / 0.7302 / 0.804 | 0.6371 | 26.9 / 40.6 | 192.2 | 3.584e+04 |
| embed-embedding-models-1-7fd42d0e8eab | scifact-test | 300 / 300 | 0.674 | 0.5208 / 0.7302 / 0.804 | 0.6371 | 26.9 / 40.6 |  |  |
| embed-embedding-models-1-aa0761202764 | all categories | 284 / 284 | 0.6514 | 0.4679 / 0.6955 / 0.7949 | 0.6287 | 7.48 / 22.6 | 198.8 | 2.062e+04 |
| embed-embedding-models-1-aa0761202764 | legal-summarization-test | 284 / 284 | 0.6514 | 0.4679 / 0.6955 / 0.7949 | 0.6287 | 7.48 / 22.6 |  |  |
| embed-embedding-models-1-aff2521ee6d9 | all categories | 24 / 24 | 0.9768 | 0.8611 / 1 / 1 | 0.9792 | 14.8 / 19.3 | 215.7 | 9627 |
| embed-embedding-models-1-aff2521ee6d9 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 11.8 / 15.4 |  |  |
| embed-embedding-models-1-aff2521ee6d9 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 15 / 19.3 |  |  |
| embed-embedding-models-1-aff2521ee6d9 | multi-relevant | 4 / 4 | 0.953 | 0.4167 / 1 / 1 | 1 | 14.9 / 16.9 |  |  |
| embed-embedding-models-1-aff2521ee6d9 | negation | 4 / 4 | 0.9077 | 0.75 / 1 / 1 | 0.875 | 15 / 22.2 |  |  |
| embed-embedding-models-1-aff2521ee6d9 | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.8 / 22.8 |  |  |
| embed-embedding-models-1-aff2521ee6d9 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.2 / 19.1 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-7fd42d0e8eab | 732 | 4959 | 0 | 749 | changed / changed | 0.01163 | nomic-embed-text-v2-moe-q8 |
| embed-embedding-models-1-aa0761202764 | 1536 | 34 | 0 | 1553 | changed / changed | 0.04828 | nomic-embed-text-v2-moe-q8 |
| embed-embedding-models-1-aff2521ee6d9 | none | 0 | 0 | 211 | changed / changed | 0.03232 | nomic-embed-text-v2-moe-q8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-nomic-embed-text-v2-moe-original | raider-windows | windows-11-native | llama.cpp | nomic-embed-text-v2-moe | succeeded |
| llama.cpp-nomic-embed-text-v2-moe-scifact | raider-windows | windows-11-native | llama.cpp | nomic-embed-text-v2-moe | succeeded |
| llama.cpp-nomic-embed-text-v2-moe-legal | raider-windows | windows-11-native | llama.cpp | nomic-embed-text-v2-moe | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | nomic-embed-text-v2-moe | hard-negative | 12 | 0 | 12/12 | unavailable | 0.01183 | unavailable | `aff2521ee6d9` |
| llama.cpp | nomic-embed-text-v2-moe | legal-summarization-test | 852 | 0 | 444/852 | unavailable | 0.007482 | unavailable | `aa0761202764` |
| llama.cpp | nomic-embed-text-v2-moe | lexical | 12 | 0 | 12/12 | unavailable | 0.01502 | unavailable | `aff2521ee6d9` |
| llama.cpp | nomic-embed-text-v2-moe | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.01489 | unavailable | `aff2521ee6d9` |
| llama.cpp | nomic-embed-text-v2-moe | negation | 12 | 0 | 9/12 | unavailable | 0.01501 | unavailable | `aff2521ee6d9` |
| llama.cpp | nomic-embed-text-v2-moe | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.0148 | unavailable | `aff2521ee6d9` |
| llama.cpp | nomic-embed-text-v2-moe | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01424 | unavailable | `aff2521ee6d9` |
| llama.cpp | nomic-embed-text-v2-moe | scifact-test | 900 | 0 | 489/900 | unavailable | 0.02686 | unavailable | `7fd42d0e8eab` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261215T120802Z-ce4f414c-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
