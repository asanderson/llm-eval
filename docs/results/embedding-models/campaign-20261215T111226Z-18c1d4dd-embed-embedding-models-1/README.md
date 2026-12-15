# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-step6-llama.cpp-qwen3-embedding-0.6b`. Experiment run: `embed-embedding-models-1`. Measured code: `3f3ef78401bf4b27fdaa3181b815bf7a68455026`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-5c6ece744ce0 | all categories | 284 / 284 | 0.6205 | 0.4511 / 0.6487 / 0.7525 | 0.6066 | 20.1 / 23.2 | 93.9 | 1.045e+04 |
| embed-embedding-models-1-5c6ece744ce0 | legal-summarization-test | 284 / 284 | 0.6205 | 0.4511 / 0.6487 / 0.7525 | 0.6066 | 20.1 / 23.2 |  |  |
| embed-embedding-models-1-8ef47a522771 | all categories | 300 / 300 | 0.6974 | 0.5276 / 0.7788 / 0.8343 | 0.6581 | 40.8 / 52.5 | 68.37 | 2.252e+04 |
| embed-embedding-models-1-8ef47a522771 | scifact-test | 300 / 300 | 0.6974 | 0.5276 / 0.7788 / 0.8343 | 0.6581 | 40.8 / 52.5 |  |  |
| embed-embedding-models-1-cdb8b7956d68 | all categories | 24 / 24 | 0.9553 | 0.8194 / 1 / 1 | 0.9458 | 14.3 / 30.4 | 108 | 4053 |
| embed-embedding-models-1-cdb8b7956d68 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.1 / 30.8 |  |  |
| embed-embedding-models-1-cdb8b7956d68 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 13.3 / 21.3 |  |  |
| embed-embedding-models-1-cdb8b7956d68 | multi-relevant | 4 / 4 | 0.9775 | 0.4167 / 1 / 1 | 1 | 14.6 / 19.1 |  |  |
| embed-embedding-models-1-cdb8b7956d68 | negation | 4 / 4 | 0.8467 | 0.75 / 1 / 1 | 0.8 | 15.7 / 30.3 |  |  |
| embed-embedding-models-1-cdb8b7956d68 | numeric-detail | 4 / 4 | 0.9077 | 0.75 / 1 / 1 | 0.875 | 14.3 / 20.4 |  |  |
| embed-embedding-models-1-cdb8b7956d68 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 17.6 / 30.9 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-5c6ece744ce0 | none | 0 | 0 | 6496 | changed / changed | 0.1279 | qwen3-embedding-0.6b-q8 |
| embed-embedding-models-1-8ef47a522771 | none | 0 | 0 | 10127 | changed / changed | 0.04993 | qwen3-embedding-0.6b-q8 |
| embed-embedding-models-1-cdb8b7956d68 | none | 0 | 0 | 194 | changed / changed | 0.05931 | qwen3-embedding-0.6b-q8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-qwen3-embedding-0.6b-original | raider-windows | windows-11-native | llama.cpp | qwen3-embedding-0.6b | succeeded |
| llama.cpp-qwen3-embedding-0.6b-scifact | raider-windows | windows-11-native | llama.cpp | qwen3-embedding-0.6b | succeeded |
| llama.cpp-qwen3-embedding-0.6b-legal | raider-windows | windows-11-native | llama.cpp | qwen3-embedding-0.6b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | qwen3-embedding-0.6b | hard-negative | 12 | 0 | 12/12 | unavailable | 0.01406 | unavailable | `cdb8b7956d68` |
| llama.cpp | qwen3-embedding-0.6b | legal-summarization-test | 852 | 0 | 438/852 | unavailable | 0.02012 | unavailable | `5c6ece744ce0` |
| llama.cpp | qwen3-embedding-0.6b | lexical | 12 | 0 | 12/12 | unavailable | 0.01326 | unavailable | `cdb8b7956d68` |
| llama.cpp | qwen3-embedding-0.6b | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.01457 | unavailable | `cdb8b7956d68` |
| llama.cpp | qwen3-embedding-0.6b | negation | 12 | 0 | 9/12 | unavailable | 0.01575 | unavailable | `cdb8b7956d68` |
| llama.cpp | qwen3-embedding-0.6b | numeric-detail | 12 | 0 | 9/12 | unavailable | 0.01426 | unavailable | `cdb8b7956d68` |
| llama.cpp | qwen3-embedding-0.6b | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01756 | unavailable | `cdb8b7956d68` |
| llama.cpp | qwen3-embedding-0.6b | scifact-test | 900 | 0 | 501/900 | unavailable | 0.04075 | unavailable | `8ef47a522771` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261215T111226Z-18c1d4dd-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
