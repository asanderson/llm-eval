# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-models-koboldcpp-qwen3-embedding-4b`. Experiment run: `embed-embedding-models-1`. Measured code: `4b66d4a90cf6b6b16a2d64dc416c2bd57eeaa80b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-1e2fc7bc62b1 | all categories | 300 / 300 | 0.7869 | 0.6174 / 0.8788 / 0.925 | 0.746 | 183 / 292 | 4.97 | 1637 |
| embed-embedding-models-1-1e2fc7bc62b1 | scifact-test | 300 / 300 | 0.7869 | 0.6174 / 0.8788 / 0.925 | 0.746 | 183 / 292 |  |  |
| embed-embedding-models-1-3eb15eab73b0 | all categories | 284 / 284 | 0.6629 | 0.4886 / 0.7202 / 0.7856 | 0.6415 | 192 / 206 | 5.742 | 639.1 |
| embed-embedding-models-1-3eb15eab73b0 | legal-summarization-test | 284 / 284 | 0.6629 | 0.4886 / 0.7202 / 0.7856 | 0.6415 | 192 / 206 |  |  |
| embed-embedding-models-1-f3cf87fd8137 | all categories | 24 / 24 | 0.9462 | 0.7778 / 1 / 1 | 0.9306 | 219 / 234 | 6.034 | 226.4 |
| embed-embedding-models-1-f3cf87fd8137 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 218 / 235 |  |  |
| embed-embedding-models-1-f3cf87fd8137 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 218 / 230 |  |  |
| embed-embedding-models-1-f3cf87fd8137 | multi-relevant | 4 / 4 | 0.9867 | 0.4167 / 1 / 1 | 1 | 219 / 226 |  |  |
| embed-embedding-models-1-f3cf87fd8137 | negation | 4 / 4 | 0.7827 | 0.5 / 1 / 1 | 0.7083 | 220 / 227 |  |  |
| embed-embedding-models-1-f3cf87fd8137 | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 217 / 223 |  |  |
| embed-embedding-models-1-f3cf87fd8137 | paraphrase | 4 / 4 | 0.9077 | 0.75 / 1 / 1 | 0.875 | 221 / 246 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-1e2fc7bc62b1 | none | 0 | 0 | 10127 | changed / changed | 0.3995 | Qwen3-Embedding-4B-Q8_0 |
| embed-embedding-models-1-3eb15eab73b0 | none | 0 | 0 | 6496 | changed / changed | 0.5268 | Qwen3-Embedding-4B-Q8_0 |
| embed-embedding-models-1-f3cf87fd8137 | none | 0 | 0 | 194 | changed / changed | 0.411 | Qwen3-Embedding-4B-Q8_0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| koboldcpp-qwen3-embedding-4b-original | raider-windows | windows-11-native | koboldcpp | qwen3-embedding-4b | succeeded |
| koboldcpp-qwen3-embedding-4b-scifact | raider-windows | windows-11-native | koboldcpp | qwen3-embedding-4b | succeeded |
| koboldcpp-qwen3-embedding-4b-legal | raider-windows | windows-11-native | koboldcpp | qwen3-embedding-4b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | qwen3-embedding-4b | hard-negative | 12 | 0 | 12/12 | unavailable | 0.218 | unavailable | `f3cf87fd8137` |
| koboldcpp | qwen3-embedding-4b | legal-summarization-test | 852 | 0 | 459/852 | unavailable | 0.1921 | unavailable | `3eb15eab73b0` |
| koboldcpp | qwen3-embedding-4b | lexical | 12 | 0 | 12/12 | unavailable | 0.2184 | unavailable | `f3cf87fd8137` |
| koboldcpp | qwen3-embedding-4b | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.2186 | unavailable | `f3cf87fd8137` |
| koboldcpp | qwen3-embedding-4b | negation | 12 | 0 | 6/12 | unavailable | 0.2201 | unavailable | `f3cf87fd8137` |
| koboldcpp | qwen3-embedding-4b | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.2173 | unavailable | `f3cf87fd8137` |
| koboldcpp | qwen3-embedding-4b | paraphrase | 12 | 0 | 9/12 | unavailable | 0.2209 | unavailable | `f3cf87fd8137` |
| koboldcpp | qwen3-embedding-4b | scifact-test | 900 | 0 | 582/900 | unavailable | 0.1828 | unavailable | `1e2fc7bc62b1` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
