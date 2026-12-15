# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-step6-ik_llama.cpp-bge-m3`. Experiment run: `embed-embedding-models-1`. Measured code: `3f3ef78401bf4b27fdaa3181b815bf7a68455026`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-060c8ee20451 | all categories | 300 / 300 | 0.6435 | 0.4818 / 0.7199 / 0.7834 | 0.6081 | 43.3 / 56 | 73.49 | 2.757e+04 |
| embed-embedding-models-1-060c8ee20451 | scifact-test | 300 / 300 | 0.6435 | 0.4818 / 0.7199 / 0.7834 | 0.6081 | 43.3 / 56 |  |  |
| embed-embedding-models-1-644dd2835794 | all categories | 24 / 24 | 0.9798 | 0.8611 / 1 / 1 | 0.9792 | 14.6 / 20.9 | 112.5 | 4571 |
| embed-embedding-models-1-644dd2835794 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.3 / 20 |  |  |
| embed-embedding-models-1-644dd2835794 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.6 / 21.7 |  |  |
| embed-embedding-models-1-644dd2835794 | multi-relevant | 4 / 4 | 0.9712 | 0.4167 / 1 / 1 | 1 | 14.5 / 17.9 |  |  |
| embed-embedding-models-1-644dd2835794 | negation | 4 / 4 | 0.9077 | 0.75 / 1 / 1 | 0.875 | 14.7 / 20.7 |  |  |
| embed-embedding-models-1-644dd2835794 | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.4 / 16.7 |  |  |
| embed-embedding-models-1-644dd2835794 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 15.2 / 18.8 |  |  |
| embed-embedding-models-1-7ada8f761f8f | all categories | 284 / 284 | 0.6325 | 0.4488 / 0.6808 / 0.7678 | 0.617 | 20.3 / 23.2 | 99.14 | 1.237e+04 |
| embed-embedding-models-1-7ada8f761f8f | legal-summarization-test | 284 / 284 | 0.6325 | 0.4488 / 0.6808 / 0.7678 | 0.617 | 20.3 / 23.2 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-060c8ee20451 | none | 0 | 0 | 10127 | changed / changed | 0.1364 | bge-m3-f16 |
| embed-embedding-models-1-644dd2835794 | none | 0 | 0 | 194 | changed / changed | 0.0403 | bge-m3-f16 |
| embed-embedding-models-1-7ada8f761f8f | none | 0 | 0 | 6496 | changed / changed | 0.2485 | bge-m3-f16 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-bge-m3-original | raider-windows | windows-11-native | ik_llama.cpp | bge-m3 | succeeded |
| ik_llama.cpp-bge-m3-scifact | raider-windows | windows-11-native | ik_llama.cpp | bge-m3 | succeeded |
| ik_llama.cpp-bge-m3-legal | raider-windows | windows-11-native | ik_llama.cpp | bge-m3 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | bge-m3 | hard-negative | 12 | 0 | 12/12 | unavailable | 0.01433 | unavailable | `644dd2835794` |
| ik_llama.cpp | bge-m3 | legal-summarization-test | 852 | 0 | 435/852 | unavailable | 0.02027 | unavailable | `7ada8f761f8f` |
| ik_llama.cpp | bge-m3 | lexical | 12 | 0 | 12/12 | unavailable | 0.01465 | unavailable | `644dd2835794` |
| ik_llama.cpp | bge-m3 | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.01446 | unavailable | `644dd2835794` |
| ik_llama.cpp | bge-m3 | negation | 12 | 0 | 9/12 | unavailable | 0.01465 | unavailable | `644dd2835794` |
| ik_llama.cpp | bge-m3 | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.0144 | unavailable | `644dd2835794` |
| ik_llama.cpp | bge-m3 | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01517 | unavailable | `644dd2835794` |
| ik_llama.cpp | bge-m3 | scifact-test | 900 | 0 | 459/900 | unavailable | 0.04327 | unavailable | `060c8ee20451` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261215T140919Z-f9d75e50-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
