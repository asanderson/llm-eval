# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-models-koboldcpp-lfm2.5-embedding-350m`. Experiment run: `embed-embedding-models-1`. Measured code: `4b66d4a90cf6b6b16a2d64dc416c2bd57eeaa80b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-72a2dc93c21e | all categories | 284 / 284 | 0.6115 | 0.4401 / 0.6454 / 0.7547 | 0.5955 | 83.5 / 87.4 | 49.74 | 4637 |
| embed-embedding-models-1-72a2dc93c21e | legal-summarization-test | 284 / 284 | 0.6115 | 0.4401 / 0.6454 / 0.7547 | 0.5955 | 83.5 / 87.4 |  |  |
| embed-embedding-models-1-c44983e88b0c | all categories | 24 / 24 | 0.9539 | 0.8194 / 1 / 1 | 0.9458 | 77.7 / 81.5 | 52.21 | 2047 |
| embed-embedding-models-1-c44983e88b0c | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 77.7 / 81.4 |  |  |
| embed-embedding-models-1-c44983e88b0c | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 77.7 / 79.9 |  |  |
| embed-embedding-models-1-c44983e88b0c | multi-relevant | 4 / 4 | 0.9687 | 0.4167 / 1 / 1 | 1 | 77.8 / 83.9 |  |  |
| embed-embedding-models-1-c44983e88b0c | negation | 4 / 4 | 0.7544 | 0.5 / 1 / 1 | 0.675 | 78.1 / 79.3 |  |  |
| embed-embedding-models-1-c44983e88b0c | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 77.7 / 82.1 |  |  |
| embed-embedding-models-1-c44983e88b0c | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 76.9 / 81.7 |  |  |
| embed-embedding-models-1-db7682edd575 | all categories | 300 / 300 | 0.7034 | 0.5515 / 0.7783 / 0.8396 | 0.6671 | 39.6 / 52.6 | 42.14 | 9580 |
| embed-embedding-models-1-db7682edd575 | scifact-test | 300 / 300 | 0.7034 | 0.5515 / 0.7783 / 0.8396 | 0.6671 | 39.6 / 52.6 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-72a2dc93c21e | 1536 | 34 | 0 | 1546 | changed / changed | 0.06315 | LFM2.5-Embedding-350M-Q8_0 |
| embed-embedding-models-1-c44983e88b0c | none | 0 | 0 | 204 | changed / changed | 0.08307 | LFM2.5-Embedding-350M-Q8_0 |
| embed-embedding-models-1-db7682edd575 | 1118 | 3910 | 0 | 1128 | changed / changed | 0.04208 | LFM2.5-Embedding-350M-Q8_0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| koboldcpp-lfm2.5-embedding-350m-original | raider-windows | windows-11-native | koboldcpp | lfm2.5-embedding-350m | succeeded |
| koboldcpp-lfm2.5-embedding-350m-scifact | raider-windows | windows-11-native | koboldcpp | lfm2.5-embedding-350m | succeeded |
| koboldcpp-lfm2.5-embedding-350m-legal | raider-windows | windows-11-native | koboldcpp | lfm2.5-embedding-350m | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | lfm2.5-embedding-350m | hard-negative | 12 | 0 | 12/12 | unavailable | 0.07774 | unavailable | `c44983e88b0c` |
| koboldcpp | lfm2.5-embedding-350m | legal-summarization-test | 852 | 0 | 426/852 | unavailable | 0.08353 | unavailable | `72a2dc93c21e` |
| koboldcpp | lfm2.5-embedding-350m | lexical | 12 | 0 | 12/12 | unavailable | 0.07769 | unavailable | `c44983e88b0c` |
| koboldcpp | lfm2.5-embedding-350m | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.07778 | unavailable | `c44983e88b0c` |
| koboldcpp | lfm2.5-embedding-350m | negation | 12 | 0 | 6/12 | unavailable | 0.07809 | unavailable | `c44983e88b0c` |
| koboldcpp | lfm2.5-embedding-350m | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.07775 | unavailable | `c44983e88b0c` |
| koboldcpp | lfm2.5-embedding-350m | paraphrase | 12 | 0 | 12/12 | unavailable | 0.07685 | unavailable | `c44983e88b0c` |
| koboldcpp | lfm2.5-embedding-350m | scifact-test | 900 | 0 | 522/900 | unavailable | 0.03964 | unavailable | `db7682edd575` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
