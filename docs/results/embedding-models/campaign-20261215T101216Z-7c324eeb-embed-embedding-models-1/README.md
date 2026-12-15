# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-step6-llama.cpp-qwen3-embedding-8b`. Experiment run: `embed-embedding-models-1`. Measured code: `3f3ef78401bf4b27fdaa3181b815bf7a68455026`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-3a4c076de2b2 | all categories | 300 / 300 | 0.7855 | 0.6238 / 0.8516 / 0.9206 | 0.7466 | 36.6 / 46.4 | 15.54 | 5118 |
| embed-embedding-models-1-3a4c076de2b2 | scifact-test | 300 / 300 | 0.7855 | 0.6238 / 0.8516 / 0.9206 | 0.7466 | 36.6 / 46.4 |  |  |
| embed-embedding-models-1-8a76b63c1023 | all categories | 284 / 284 | 0.7052 | 0.5136 / 0.7575 / 0.8322 | 0.6854 | 33.2 / 46.1 | 31.1 | 3461 |
| embed-embedding-models-1-8a76b63c1023 | legal-summarization-test | 284 / 284 | 0.7052 | 0.5136 / 0.7575 / 0.8322 | 0.6854 | 33.2 / 46.1 |  |  |
| embed-embedding-models-1-d3312967024d | all categories | 24 / 24 | 0.9598 | 0.8194 / 1 / 1 | 0.9514 | 26.3 / 33.4 | 48.02 | 1802 |
| embed-embedding-models-1-d3312967024d | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 25.9 / 28.7 |  |  |
| embed-embedding-models-1-d3312967024d | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 26.2 / 38 |  |  |
| embed-embedding-models-1-d3312967024d | multi-relevant | 4 / 4 | 0.9763 | 0.4167 / 1 / 1 | 1 | 26.4 / 32.1 |  |  |
| embed-embedding-models-1-d3312967024d | negation | 4 / 4 | 0.7827 | 0.5 / 1 / 1 | 0.7083 | 25.2 / 30.3 |  |  |
| embed-embedding-models-1-d3312967024d | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 25.6 / 33.2 |  |  |
| embed-embedding-models-1-d3312967024d | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 27 / 34.9 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-3a4c076de2b2 | none | 0 | 0 | 10127 | changed / changed | 0.2897 | qwen3-embedding-8b-q8 |
| embed-embedding-models-1-8a76b63c1023 | none | 0 | 0 | 6496 | changed / changed | 0.3509 | qwen3-embedding-8b-q8 |
| embed-embedding-models-1-d3312967024d | none | 0 | 0 | 194 | changed / changed | 0.1937 | qwen3-embedding-8b-q8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-qwen3-embedding-8b-original | raider-windows | windows-11-native | llama.cpp | qwen3-embedding-8b | succeeded |
| llama.cpp-qwen3-embedding-8b-scifact | raider-windows | windows-11-native | llama.cpp | qwen3-embedding-8b | succeeded |
| llama.cpp-qwen3-embedding-8b-legal | raider-windows | windows-11-native | llama.cpp | qwen3-embedding-8b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | qwen3-embedding-8b | hard-negative | 12 | 0 | 12/12 | unavailable | 0.02589 | unavailable | `d3312967024d` |
| llama.cpp | qwen3-embedding-8b | legal-summarization-test | 852 | 0 | 492/852 | unavailable | 0.03323 | unavailable | `8a76b63c1023` |
| llama.cpp | qwen3-embedding-8b | lexical | 12 | 0 | 12/12 | unavailable | 0.02623 | unavailable | `d3312967024d` |
| llama.cpp | qwen3-embedding-8b | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.02641 | unavailable | `d3312967024d` |
| llama.cpp | qwen3-embedding-8b | negation | 12 | 0 | 6/12 | unavailable | 0.02518 | unavailable | `d3312967024d` |
| llama.cpp | qwen3-embedding-8b | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.02564 | unavailable | `d3312967024d` |
| llama.cpp | qwen3-embedding-8b | paraphrase | 12 | 0 | 12/12 | unavailable | 0.02702 | unavailable | `d3312967024d` |
| llama.cpp | qwen3-embedding-8b | scifact-test | 900 | 0 | 588/900 | unavailable | 0.03664 | unavailable | `3a4c076de2b2` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261215T101216Z-7c324eeb-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
