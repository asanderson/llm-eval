# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-step6-ik_llama.cpp-qwen3-embedding-4b`. Experiment run: `embed-embedding-models-1`. Measured code: `3f3ef78401bf4b27fdaa3181b815bf7a68455026`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-6ebd0a5a890e | all categories | 284 / 284 | 0.6629 | 0.4863 / 0.7208 / 0.7873 | 0.6419 | 33.5 / 37.1 | 43.96 | 4893 |
| embed-embedding-models-1-6ebd0a5a890e | legal-summarization-test | 284 / 284 | 0.6629 | 0.4863 / 0.7208 / 0.7873 | 0.6419 | 33.5 / 37.1 |  |  |
| embed-embedding-models-1-a742f448ea7f | all categories | 24 / 24 | 0.9462 | 0.7778 / 1 / 1 | 0.9306 | 28.1 / 36 | 60.59 | 2273 |
| embed-embedding-models-1-a742f448ea7f | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 28.2 / 29.9 |  |  |
| embed-embedding-models-1-a742f448ea7f | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 28.1 / 34.6 |  |  |
| embed-embedding-models-1-a742f448ea7f | multi-relevant | 4 / 4 | 0.9867 | 0.4167 / 1 / 1 | 1 | 27.7 / 35.7 |  |  |
| embed-embedding-models-1-a742f448ea7f | negation | 4 / 4 | 0.7827 | 0.5 / 1 / 1 | 0.7083 | 28 / 29.2 |  |  |
| embed-embedding-models-1-a742f448ea7f | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 28.7 / 36 |  |  |
| embed-embedding-models-1-a742f448ea7f | paraphrase | 4 / 4 | 0.9077 | 0.75 / 1 / 1 | 0.875 | 28.1 / 34.7 |  |  |
| embed-embedding-models-1-aec27d91adb0 | all categories | 300 / 300 | 0.7857 | 0.6174 / 0.8722 / 0.925 | 0.7447 | 29.3 / 36.7 | 23.24 | 7653 |
| embed-embedding-models-1-aec27d91adb0 | scifact-test | 300 / 300 | 0.7857 | 0.6174 / 0.8722 / 0.925 | 0.7447 | 29.3 / 36.7 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-6ebd0a5a890e | none | 0 | 0 | 6496 | changed / changed | 0.2471 | qwen3-embedding-4b-q8 |
| embed-embedding-models-1-a742f448ea7f | none | 0 | 0 | 194 | changed / changed | 0.2213 | qwen3-embedding-4b-q8 |
| embed-embedding-models-1-aec27d91adb0 | none | 0 | 0 | 10127 | changed / changed | 0.1994 | qwen3-embedding-4b-q8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-qwen3-embedding-4b-original | raider-windows | windows-11-native | ik_llama.cpp | qwen3-embedding-4b | succeeded |
| ik_llama.cpp-qwen3-embedding-4b-scifact | raider-windows | windows-11-native | ik_llama.cpp | qwen3-embedding-4b | succeeded |
| ik_llama.cpp-qwen3-embedding-4b-legal | raider-windows | windows-11-native | ik_llama.cpp | qwen3-embedding-4b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | qwen3-embedding-4b | hard-negative | 12 | 0 | 12/12 | unavailable | 0.02816 | unavailable | `a742f448ea7f` |
| ik_llama.cpp | qwen3-embedding-4b | legal-summarization-test | 852 | 0 | 459/852 | unavailable | 0.03346 | unavailable | `6ebd0a5a890e` |
| ik_llama.cpp | qwen3-embedding-4b | lexical | 12 | 0 | 12/12 | unavailable | 0.0281 | unavailable | `a742f448ea7f` |
| ik_llama.cpp | qwen3-embedding-4b | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.02771 | unavailable | `a742f448ea7f` |
| ik_llama.cpp | qwen3-embedding-4b | negation | 12 | 0 | 6/12 | unavailable | 0.02804 | unavailable | `a742f448ea7f` |
| ik_llama.cpp | qwen3-embedding-4b | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.0287 | unavailable | `a742f448ea7f` |
| ik_llama.cpp | qwen3-embedding-4b | paraphrase | 12 | 0 | 9/12 | unavailable | 0.0281 | unavailable | `a742f448ea7f` |
| ik_llama.cpp | qwen3-embedding-4b | scifact-test | 900 | 0 | 582/900 | unavailable | 0.02926 | unavailable | `aec27d91adb0` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261215T131505Z-49e5dbbf-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
