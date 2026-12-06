# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-models-koboldcpp-qwen3-embedding-8b`. Experiment run: `embed-embedding-models-1`. Measured code: `4b66d4a90cf6b6b16a2d64dc416c2bd57eeaa80b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-06ac75d64afb | all categories | 284 / 284 | 0.7052 | 0.5136 / 0.7575 / 0.8322 | 0.6854 | 180 / 198 | 5.416 | 602.8 |
| embed-embedding-models-1-06ac75d64afb | legal-summarization-test | 284 / 284 | 0.7052 | 0.5136 / 0.7575 / 0.8322 | 0.6854 | 180 / 198 |  |  |
| embed-embedding-models-1-8be16fac5c5b | all categories | 24 / 24 | 0.9598 | 0.8194 / 1 / 1 | 0.9514 | 219 / 236 | 5.751 | 215.8 |
| embed-embedding-models-1-8be16fac5c5b | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 217 / 232 |  |  |
| embed-embedding-models-1-8be16fac5c5b | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 216 / 234 |  |  |
| embed-embedding-models-1-8be16fac5c5b | multi-relevant | 4 / 4 | 0.9763 | 0.4167 / 1 / 1 | 1 | 219 / 234 |  |  |
| embed-embedding-models-1-8be16fac5c5b | negation | 4 / 4 | 0.7827 | 0.5 / 1 / 1 | 0.7083 | 219 / 233 |  |  |
| embed-embedding-models-1-8be16fac5c5b | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 227 / 239 |  |  |
| embed-embedding-models-1-8be16fac5c5b | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 218 / 233 |  |  |
| embed-embedding-models-1-ab17cf485dd3 | all categories | 300 / 300 | 0.7855 | 0.6238 / 0.8516 / 0.9206 | 0.7466 | 188 / 209 | 4.447 | 1465 |
| embed-embedding-models-1-ab17cf485dd3 | scifact-test | 300 / 300 | 0.7855 | 0.6238 / 0.8516 / 0.9206 | 0.7466 | 188 / 209 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-06ac75d64afb | none | 0 | 0 | 6496 | changed / changed | 0.6527 | Qwen3-Embedding-8B-Q8_0 |
| embed-embedding-models-1-8be16fac5c5b | none | 0 | 0 | 194 | changed / changed | 0.3521 | Qwen3-Embedding-8B-Q8_0 |
| embed-embedding-models-1-ab17cf485dd3 | none | 0 | 0 | 10127 | changed / changed | 0.5641 | Qwen3-Embedding-8B-Q8_0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| koboldcpp-qwen3-embedding-8b-original | raider-windows | windows-11-native | koboldcpp | qwen3-embedding-8b | succeeded |
| koboldcpp-qwen3-embedding-8b-scifact | raider-windows | windows-11-native | koboldcpp | qwen3-embedding-8b | succeeded |
| koboldcpp-qwen3-embedding-8b-legal | raider-windows | windows-11-native | koboldcpp | qwen3-embedding-8b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | qwen3-embedding-8b | hard-negative | 12 | 0 | 12/12 | unavailable | 0.2169 | unavailable | `8be16fac5c5b` |
| koboldcpp | qwen3-embedding-8b | legal-summarization-test | 852 | 0 | 492/852 | unavailable | 0.1802 | unavailable | `06ac75d64afb` |
| koboldcpp | qwen3-embedding-8b | lexical | 12 | 0 | 12/12 | unavailable | 0.2165 | unavailable | `8be16fac5c5b` |
| koboldcpp | qwen3-embedding-8b | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.2189 | unavailable | `8be16fac5c5b` |
| koboldcpp | qwen3-embedding-8b | negation | 12 | 0 | 6/12 | unavailable | 0.2189 | unavailable | `8be16fac5c5b` |
| koboldcpp | qwen3-embedding-8b | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.2266 | unavailable | `8be16fac5c5b` |
| koboldcpp | qwen3-embedding-8b | paraphrase | 12 | 0 | 12/12 | unavailable | 0.2184 | unavailable | `8be16fac5c5b` |
| koboldcpp | qwen3-embedding-8b | scifact-test | 900 | 0 | 588/900 | unavailable | 0.1877 | unavailable | `ab17cf485dd3` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
