# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-models-koboldcpp-nomic-embed-text-v2-moe`. Experiment run: `embed-embedding-models-1`. Measured code: `4b66d4a90cf6b6b16a2d64dc416c2bd57eeaa80b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-3b12e258ff9b | all categories | 24 / 24 | 0.9713 | 0.8611 / 1 / 1 | 0.9722 | 62.8 / 66 | 128.9 | 5754 |
| embed-embedding-models-1-3b12e258ff9b | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 62.9 / 64.7 |  |  |
| embed-embedding-models-1-3b12e258ff9b | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 63 / 65.3 |  |  |
| embed-embedding-models-1-3b12e258ff9b | multi-relevant | 4 / 4 | 0.953 | 0.4167 / 1 / 1 | 1 | 63 / 66.4 |  |  |
| embed-embedding-models-1-3b12e258ff9b | negation | 4 / 4 | 0.875 | 0.75 / 1 / 1 | 0.8333 | 62.6 / 65.5 |  |  |
| embed-embedding-models-1-3b12e258ff9b | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 62.8 / 65.6 |  |  |
| embed-embedding-models-1-3b12e258ff9b | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 63 / 64.1 |  |  |
| embed-embedding-models-1-9d0ef8313983 | all categories | 300 / 300 | 0.6689 | 0.5108 / 0.7268 / 0.8022 | 0.6313 | 26.8 / 41 | 113.2 | 2.111e+04 |
| embed-embedding-models-1-9d0ef8313983 | scifact-test | 300 / 300 | 0.6689 | 0.5108 / 0.7268 / 0.8022 | 0.6313 | 26.8 / 41 |  |  |
| embed-embedding-models-1-a10621d41113 | all categories | 284 / 284 | 0.6528 | 0.4715 / 0.696 / 0.7949 | 0.6311 | 70.5 / 72.9 | 114.2 | 1.184e+04 |
| embed-embedding-models-1-a10621d41113 | legal-summarization-test | 284 / 284 | 0.6528 | 0.4715 / 0.696 / 0.7949 | 0.6311 | 70.5 / 72.9 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-3b12e258ff9b | none | 0 | 0 | 211 | changed / changed | 0.09565 | nomic-embed-text-v2-moe.Q8_0 |
| embed-embedding-models-1-9d0ef8313983 | 732 | 4959 | 0 | 749 | changed / changed | 0.05484 | nomic-embed-text-v2-moe.Q8_0 |
| embed-embedding-models-1-a10621d41113 | 1536 | 34 | 0 | 1553 | changed / changed | 0.0511 | nomic-embed-text-v2-moe.Q8_0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| koboldcpp-nomic-embed-text-v2-moe-original | raider-windows | windows-11-native | koboldcpp | nomic-embed-text-v2-moe | succeeded |
| koboldcpp-nomic-embed-text-v2-moe-scifact | raider-windows | windows-11-native | koboldcpp | nomic-embed-text-v2-moe | succeeded |
| koboldcpp-nomic-embed-text-v2-moe-legal | raider-windows | windows-11-native | koboldcpp | nomic-embed-text-v2-moe | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | nomic-embed-text-v2-moe | hard-negative | 12 | 0 | 12/12 | unavailable | 0.06287 | unavailable | `3b12e258ff9b` |
| koboldcpp | nomic-embed-text-v2-moe | legal-summarization-test | 852 | 0 | 447/852 | unavailable | 0.07052 | unavailable | `a10621d41113` |
| koboldcpp | nomic-embed-text-v2-moe | lexical | 12 | 0 | 12/12 | unavailable | 0.06295 | unavailable | `3b12e258ff9b` |
| koboldcpp | nomic-embed-text-v2-moe | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.063 | unavailable | `3b12e258ff9b` |
| koboldcpp | nomic-embed-text-v2-moe | negation | 12 | 0 | 9/12 | unavailable | 0.06259 | unavailable | `3b12e258ff9b` |
| koboldcpp | nomic-embed-text-v2-moe | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.06279 | unavailable | `3b12e258ff9b` |
| koboldcpp | nomic-embed-text-v2-moe | paraphrase | 12 | 0 | 12/12 | unavailable | 0.06296 | unavailable | `3b12e258ff9b` |
| koboldcpp | nomic-embed-text-v2-moe | scifact-test | 900 | 0 | 480/900 | unavailable | 0.02685 | unavailable | `9d0ef8313983` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
