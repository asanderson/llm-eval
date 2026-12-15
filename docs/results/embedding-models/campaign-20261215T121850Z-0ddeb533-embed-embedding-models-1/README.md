# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-step6-llama.cpp-lfm2.5-embedding-350m`. Experiment run: `embed-embedding-models-1`. Measured code: `3f3ef78401bf4b27fdaa3181b815bf7a68455026`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-6adc45cb42db | all categories | 300 / 300 | 0.7015 | 0.5515 / 0.7683 / 0.8362 | 0.6659 | 26.8 / 38.9 | 122.1 | 2.776e+04 |
| embed-embedding-models-1-6adc45cb42db | scifact-test | 300 / 300 | 0.7015 | 0.5515 / 0.7683 / 0.8362 | 0.6659 | 26.8 / 38.9 |  |  |
| embed-embedding-models-1-785452921819 | all categories | 284 / 284 | 0.6118 | 0.4401 / 0.6489 / 0.7536 | 0.5963 | 20.1 / 21.5 | 147.5 | 1.375e+04 |
| embed-embedding-models-1-785452921819 | legal-summarization-test | 284 / 284 | 0.6118 | 0.4401 / 0.6489 / 0.7536 | 0.5963 | 20.1 / 21.5 |  |  |
| embed-embedding-models-1-ffae650d2930 | all categories | 24 / 24 | 0.9539 | 0.8194 / 1 / 1 | 0.9458 | 14.4 / 19 | 183.2 | 7181 |
| embed-embedding-models-1-ffae650d2930 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14 / 16.8 |  |  |
| embed-embedding-models-1-ffae650d2930 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.9 / 19.5 |  |  |
| embed-embedding-models-1-ffae650d2930 | multi-relevant | 4 / 4 | 0.9687 | 0.4167 / 1 / 1 | 1 | 14.7 / 16.4 |  |  |
| embed-embedding-models-1-ffae650d2930 | negation | 4 / 4 | 0.7544 | 0.5 / 1 / 1 | 0.675 | 12.9 / 18.7 |  |  |
| embed-embedding-models-1-ffae650d2930 | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 13.7 / 19.3 |  |  |
| embed-embedding-models-1-ffae650d2930 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.6 / 17 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-6adc45cb42db | 1118 | 3910 | 0 | 1128 | changed / changed | 0.0231 | lfm2.5-embedding-350m-q8 |
| embed-embedding-models-1-785452921819 | 1536 | 34 | 0 | 1546 | changed / changed | 0.03626 | lfm2.5-embedding-350m-q8 |
| embed-embedding-models-1-ffae650d2930 | none | 0 | 0 | 204 | changed / changed | 0.02067 | lfm2.5-embedding-350m-q8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-lfm2.5-embedding-350m-original | raider-windows | windows-11-native | llama.cpp | lfm2.5-embedding-350m | succeeded |
| llama.cpp-lfm2.5-embedding-350m-scifact | raider-windows | windows-11-native | llama.cpp | lfm2.5-embedding-350m | succeeded |
| llama.cpp-lfm2.5-embedding-350m-legal | raider-windows | windows-11-native | llama.cpp | lfm2.5-embedding-350m | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | lfm2.5-embedding-350m | hard-negative | 12 | 0 | 12/12 | unavailable | 0.01403 | unavailable | `ffae650d2930` |
| llama.cpp | lfm2.5-embedding-350m | legal-summarization-test | 852 | 0 | 426/852 | unavailable | 0.02008 | unavailable | `785452921819` |
| llama.cpp | lfm2.5-embedding-350m | lexical | 12 | 0 | 12/12 | unavailable | 0.01485 | unavailable | `ffae650d2930` |
| llama.cpp | lfm2.5-embedding-350m | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.01472 | unavailable | `ffae650d2930` |
| llama.cpp | lfm2.5-embedding-350m | negation | 12 | 0 | 6/12 | unavailable | 0.01291 | unavailable | `ffae650d2930` |
| llama.cpp | lfm2.5-embedding-350m | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.01375 | unavailable | `ffae650d2930` |
| llama.cpp | lfm2.5-embedding-350m | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01457 | unavailable | `ffae650d2930` |
| llama.cpp | lfm2.5-embedding-350m | scifact-test | 900 | 0 | 522/900 | unavailable | 0.02676 | unavailable | `6adc45cb42db` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261215T121850Z-0ddeb533-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
