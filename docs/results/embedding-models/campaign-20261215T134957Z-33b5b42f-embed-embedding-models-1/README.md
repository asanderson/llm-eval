# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-step6-ik_llama.cpp-llama-nemotron-embed-1b-v2`. Experiment run: `embed-embedding-models-1`. Measured code: `3f3ef78401bf4b27fdaa3181b815bf7a68455026`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-0e5f12ec607e | all categories | 24 / 24 | 0.9794 | 0.8611 / 1 / 1 | 0.9792 | 13.1 / 21.2 | 135.9 | 5324 |
| embed-embedding-models-1-0e5f12ec607e | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 13.4 / 23.3 |  |  |
| embed-embedding-models-1-0e5f12ec607e | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 13 / 19.5 |  |  |
| embed-embedding-models-1-0e5f12ec607e | multi-relevant | 4 / 4 | 0.9687 | 0.4167 / 1 / 1 | 1 | 13.1 / 20.5 |  |  |
| embed-embedding-models-1-0e5f12ec607e | negation | 4 / 4 | 0.9077 | 0.75 / 1 / 1 | 0.875 | 12 / 16.4 |  |  |
| embed-embedding-models-1-0e5f12ec607e | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 13.5 / 17.2 |  |  |
| embed-embedding-models-1-0e5f12ec607e | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 13 / 20.7 |  |  |
| embed-embedding-models-1-271bf1317237 | all categories | 300 / 300 | 0.7765 | 0.6255 / 0.8346 / 0.9087 | 0.7399 | 80.6 / 92.2 | 65.41 | 2.116e+04 |
| embed-embedding-models-1-271bf1317237 | scifact-test | 300 / 300 | 0.7765 | 0.6255 / 0.8346 / 0.9087 | 0.7399 | 80.6 / 92.2 |  |  |
| embed-embedding-models-1-5c7338acf438 | all categories | 284 / 284 | 0.7134 | 0.5321 / 0.7708 / 0.8342 | 0.697 | 9.89 / 25.2 | 110.5 | 1.257e+04 |
| embed-embedding-models-1-5c7338acf438 | legal-summarization-test | 284 / 284 | 0.7134 | 0.5321 / 0.7708 / 0.8342 | 0.697 | 9.89 / 25.2 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-0e5f12ec607e | none | 0 | 0 | 203 | changed / changed | 0.04367 | llama-nemotron-embed-1b-v2-q8 |
| embed-embedding-models-1-271bf1317237 | none | 0 | 0 | 10136 | changed / changed | 0.07554 | llama-nemotron-embed-1b-v2-q8 |
| embed-embedding-models-1-5c7338acf438 | none | 0 | 0 | 6505 | changed / changed | 0.286 | llama-nemotron-embed-1b-v2-q8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-llama-nemotron-embed-1b-v2-original | raider-windows | windows-11-native | ik_llama.cpp | llama-nemotron-embed-1b-v2 | succeeded |
| ik_llama.cpp-llama-nemotron-embed-1b-v2-scifact | raider-windows | windows-11-native | ik_llama.cpp | llama-nemotron-embed-1b-v2 | succeeded |
| ik_llama.cpp-llama-nemotron-embed-1b-v2-legal | raider-windows | windows-11-native | ik_llama.cpp | llama-nemotron-embed-1b-v2 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | llama-nemotron-embed-1b-v2 | hard-negative | 12 | 0 | 12/12 | unavailable | 0.01337 | unavailable | `0e5f12ec607e` |
| ik_llama.cpp | llama-nemotron-embed-1b-v2 | legal-summarization-test | 852 | 0 | 507/852 | unavailable | 0.009892 | unavailable | `5c7338acf438` |
| ik_llama.cpp | llama-nemotron-embed-1b-v2 | lexical | 12 | 0 | 12/12 | unavailable | 0.01296 | unavailable | `0e5f12ec607e` |
| ik_llama.cpp | llama-nemotron-embed-1b-v2 | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.01308 | unavailable | `0e5f12ec607e` |
| ik_llama.cpp | llama-nemotron-embed-1b-v2 | negation | 12 | 0 | 9/12 | unavailable | 0.01197 | unavailable | `0e5f12ec607e` |
| ik_llama.cpp | llama-nemotron-embed-1b-v2 | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.01354 | unavailable | `0e5f12ec607e` |
| ik_llama.cpp | llama-nemotron-embed-1b-v2 | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01295 | unavailable | `0e5f12ec607e` |
| ik_llama.cpp | llama-nemotron-embed-1b-v2 | scifact-test | 900 | 0 | 591/900 | unavailable | 0.08059 | unavailable | `271bf1317237` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261215T134957Z-33b5b42f-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
