# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-models-koboldcpp-qwen3-embedding-0.6b`. Experiment run: `embed-embedding-models-1`. Measured code: `4b66d4a90cf6b6b16a2d64dc416c2bd57eeaa80b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-17aa05f97b3b | all categories | 284 / 284 | 0.6205 | 0.4511 / 0.6487 / 0.7525 | 0.6066 | 214 / 228 | 5.852 | 651.3 |
| embed-embedding-models-1-17aa05f97b3b | legal-summarization-test | 284 / 284 | 0.6205 | 0.4511 / 0.6487 / 0.7525 | 0.6066 | 214 / 228 |  |  |
| embed-embedding-models-1-1f40ae9b8517 | all categories | 24 / 24 | 0.9553 | 0.8194 / 1 / 1 | 0.9458 | 227 / 250 | 5.757 | 216 |
| embed-embedding-models-1-1f40ae9b8517 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 226 / 251 |  |  |
| embed-embedding-models-1-1f40ae9b8517 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 230 / 255 |  |  |
| embed-embedding-models-1-1f40ae9b8517 | multi-relevant | 4 / 4 | 0.9775 | 0.4167 / 1 / 1 | 1 | 224 / 241 |  |  |
| embed-embedding-models-1-1f40ae9b8517 | negation | 4 / 4 | 0.8467 | 0.75 / 1 / 1 | 0.8 | 235 / 246 |  |  |
| embed-embedding-models-1-1f40ae9b8517 | numeric-detail | 4 / 4 | 0.9077 | 0.75 / 1 / 1 | 0.875 | 228 / 245 |  |  |
| embed-embedding-models-1-1f40ae9b8517 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 226 / 254 |  |  |
| embed-embedding-models-1-f43339a0725a | all categories | 300 / 300 | 0.6974 | 0.5276 / 0.7788 / 0.8343 | 0.6581 | 178 / 196 | 5.352 | 1763 |
| embed-embedding-models-1-f43339a0725a | scifact-test | 300 / 300 | 0.6974 | 0.5276 / 0.7788 / 0.8343 | 0.6581 | 178 / 196 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-17aa05f97b3b | none | 0 | 0 | 6496 | changed / changed | 0.3447 | Qwen3-Embedding-0.6B-Q8_0 |
| embed-embedding-models-1-1f40ae9b8517 | none | 0 | 0 | 194 | changed / changed | 0.2352 | Qwen3-Embedding-0.6B-Q8_0 |
| embed-embedding-models-1-f43339a0725a | none | 0 | 0 | 10127 | changed / changed | 0.3948 | Qwen3-Embedding-0.6B-Q8_0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| koboldcpp-qwen3-embedding-0.6b-original | raider-windows | windows-11-native | koboldcpp | qwen3-embedding-0.6b | succeeded |
| koboldcpp-qwen3-embedding-0.6b-scifact | raider-windows | windows-11-native | koboldcpp | qwen3-embedding-0.6b | succeeded |
| koboldcpp-qwen3-embedding-0.6b-legal | raider-windows | windows-11-native | koboldcpp | qwen3-embedding-0.6b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | qwen3-embedding-0.6b | hard-negative | 12 | 0 | 12/12 | unavailable | 0.2264 | unavailable | `1f40ae9b8517` |
| koboldcpp | qwen3-embedding-0.6b | legal-summarization-test | 852 | 0 | 438/852 | unavailable | 0.2142 | unavailable | `17aa05f97b3b` |
| koboldcpp | qwen3-embedding-0.6b | lexical | 12 | 0 | 12/12 | unavailable | 0.2305 | unavailable | `1f40ae9b8517` |
| koboldcpp | qwen3-embedding-0.6b | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.2239 | unavailable | `1f40ae9b8517` |
| koboldcpp | qwen3-embedding-0.6b | negation | 12 | 0 | 9/12 | unavailable | 0.2348 | unavailable | `1f40ae9b8517` |
| koboldcpp | qwen3-embedding-0.6b | numeric-detail | 12 | 0 | 9/12 | unavailable | 0.2279 | unavailable | `1f40ae9b8517` |
| koboldcpp | qwen3-embedding-0.6b | paraphrase | 12 | 0 | 12/12 | unavailable | 0.2259 | unavailable | `1f40ae9b8517` |
| koboldcpp | qwen3-embedding-0.6b | scifact-test | 900 | 0 | 501/900 | unavailable | 0.1781 | unavailable | `f43339a0725a` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
