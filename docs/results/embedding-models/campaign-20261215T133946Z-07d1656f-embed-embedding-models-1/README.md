# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-step6-ik_llama.cpp-qwen3-embedding-0.6b`. Experiment run: `embed-embedding-models-1`. Measured code: `3f3ef78401bf4b27fdaa3181b815bf7a68455026`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-331f8fb9ab57 | all categories | 24 / 24 | 0.9553 | 0.8194 / 1 / 1 | 0.9458 | 14.5 / 27.6 | 105.5 | 3957 |
| embed-embedding-models-1-331f8fb9ab57 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.7 / 23.9 |  |  |
| embed-embedding-models-1-331f8fb9ab57 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 17.9 / 29.4 |  |  |
| embed-embedding-models-1-331f8fb9ab57 | multi-relevant | 4 / 4 | 0.9775 | 0.4167 / 1 / 1 | 1 | 14.4 / 23.2 |  |  |
| embed-embedding-models-1-331f8fb9ab57 | negation | 4 / 4 | 0.8467 | 0.75 / 1 / 1 | 0.8 | 15.1 / 20.4 |  |  |
| embed-embedding-models-1-331f8fb9ab57 | numeric-detail | 4 / 4 | 0.9077 | 0.75 / 1 / 1 | 0.875 | 14 / 18.6 |  |  |
| embed-embedding-models-1-331f8fb9ab57 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.5 / 22.9 |  |  |
| embed-embedding-models-1-787161b2d428 | all categories | 300 / 300 | 0.6976 | 0.5276 / 0.7772 / 0.836 | 0.6579 | 53.7 / 62 | 68.29 | 2.249e+04 |
| embed-embedding-models-1-787161b2d428 | scifact-test | 300 / 300 | 0.6976 | 0.5276 / 0.7772 / 0.836 | 0.6579 | 53.7 / 62 |  |  |
| embed-embedding-models-1-f12744bc7347 | all categories | 284 / 284 | 0.6222 | 0.4487 / 0.6508 / 0.756 | 0.609 | 20.3 / 32.2 | 92.32 | 1.028e+04 |
| embed-embedding-models-1-f12744bc7347 | legal-summarization-test | 284 / 284 | 0.6222 | 0.4487 / 0.6508 / 0.756 | 0.609 | 20.3 / 32.2 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-331f8fb9ab57 | none | 0 | 0 | 194 | changed / changed | 0.1337 | qwen3-embedding-0.6b-q8 |
| embed-embedding-models-1-787161b2d428 | none | 0 | 0 | 10127 | changed / changed | 0.05405 | qwen3-embedding-0.6b-q8 |
| embed-embedding-models-1-f12744bc7347 | none | 0 | 0 | 6496 | changed / changed | 0.1673 | qwen3-embedding-0.6b-q8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-qwen3-embedding-0.6b-original | raider-windows | windows-11-native | ik_llama.cpp | qwen3-embedding-0.6b | succeeded |
| ik_llama.cpp-qwen3-embedding-0.6b-scifact | raider-windows | windows-11-native | ik_llama.cpp | qwen3-embedding-0.6b | succeeded |
| ik_llama.cpp-qwen3-embedding-0.6b-legal | raider-windows | windows-11-native | ik_llama.cpp | qwen3-embedding-0.6b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | qwen3-embedding-0.6b | hard-negative | 12 | 0 | 12/12 | unavailable | 0.01474 | unavailable | `331f8fb9ab57` |
| ik_llama.cpp | qwen3-embedding-0.6b | legal-summarization-test | 852 | 0 | 438/852 | unavailable | 0.02028 | unavailable | `f12744bc7347` |
| ik_llama.cpp | qwen3-embedding-0.6b | lexical | 12 | 0 | 12/12 | unavailable | 0.01791 | unavailable | `331f8fb9ab57` |
| ik_llama.cpp | qwen3-embedding-0.6b | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.01437 | unavailable | `331f8fb9ab57` |
| ik_llama.cpp | qwen3-embedding-0.6b | negation | 12 | 0 | 9/12 | unavailable | 0.01511 | unavailable | `331f8fb9ab57` |
| ik_llama.cpp | qwen3-embedding-0.6b | numeric-detail | 12 | 0 | 9/12 | unavailable | 0.014 | unavailable | `331f8fb9ab57` |
| ik_llama.cpp | qwen3-embedding-0.6b | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01447 | unavailable | `331f8fb9ab57` |
| ik_llama.cpp | qwen3-embedding-0.6b | scifact-test | 900 | 0 | 501/900 | unavailable | 0.05368 | unavailable | `787161b2d428` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261215T133946Z-07d1656f-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
