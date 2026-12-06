# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-models-koboldcpp-bge-m3`. Experiment run: `embed-embedding-models-1`. Measured code: `4b66d4a90cf6b6b16a2d64dc416c2bd57eeaa80b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-1cd20b6cfca1 | all categories | 300 / 300 | 0.6427 | 0.4818 / 0.7149 / 0.7801 | 0.6079 | 33.4 / 127 | 32.97 | 1.237e+04 |
| embed-embedding-models-1-1cd20b6cfca1 | scifact-test | 300 / 300 | 0.6427 | 0.4818 / 0.7149 / 0.7801 | 0.6079 | 33.4 / 127 |  |  |
| embed-embedding-models-1-238cbaec3436 | all categories | 284 / 284 | 0.636 | 0.4558 / 0.6773 / 0.7666 | 0.6206 | 61.1 / 69.5 | 46.11 | 5753 |
| embed-embedding-models-1-238cbaec3436 | legal-summarization-test | 284 / 284 | 0.636 | 0.4558 / 0.6773 / 0.7666 | 0.6206 | 61.1 / 69.5 |  |  |
| embed-embedding-models-1-ad7224cc1f38 | all categories | 24 / 24 | 0.9798 | 0.8611 / 1 / 1 | 0.9792 | 62.9 / 71.6 | 52.12 | 2118 |
| embed-embedding-models-1-ad7224cc1f38 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 65.4 / 71.9 |  |  |
| embed-embedding-models-1-ad7224cc1f38 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 60.2 / 64.9 |  |  |
| embed-embedding-models-1-ad7224cc1f38 | multi-relevant | 4 / 4 | 0.9712 | 0.4167 / 1 / 1 | 1 | 70.5 / 72.5 |  |  |
| embed-embedding-models-1-ad7224cc1f38 | negation | 4 / 4 | 0.9077 | 0.75 / 1 / 1 | 0.875 | 62.4 / 64.6 |  |  |
| embed-embedding-models-1-ad7224cc1f38 | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 61.9 / 63.9 |  |  |
| embed-embedding-models-1-ad7224cc1f38 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 63.3 / 64.4 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-1cd20b6cfca1 | none | 0 | 0 | 10127 | changed / changed | 0.4778 | bge-m3-F16 |
| embed-embedding-models-1-238cbaec3436 | none | 0 | 0 | 6496 | changed / changed | 0.1674 | bge-m3-F16 |
| embed-embedding-models-1-ad7224cc1f38 | none | 0 | 0 | 194 | changed / changed | 0.2156 | bge-m3-F16 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| koboldcpp-bge-m3-original | raider-windows | windows-11-native | koboldcpp | bge-m3 | succeeded |
| koboldcpp-bge-m3-scifact | raider-windows | windows-11-native | koboldcpp | bge-m3 | succeeded |
| koboldcpp-bge-m3-legal | raider-windows | windows-11-native | koboldcpp | bge-m3 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | bge-m3 | hard-negative | 12 | 0 | 12/12 | unavailable | 0.06544 | unavailable | `ad7224cc1f38` |
| koboldcpp | bge-m3 | legal-summarization-test | 852 | 0 | 441/852 | unavailable | 0.06107 | unavailable | `238cbaec3436` |
| koboldcpp | bge-m3 | lexical | 12 | 0 | 12/12 | unavailable | 0.06025 | unavailable | `ad7224cc1f38` |
| koboldcpp | bge-m3 | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.07052 | unavailable | `ad7224cc1f38` |
| koboldcpp | bge-m3 | negation | 12 | 0 | 9/12 | unavailable | 0.06243 | unavailable | `ad7224cc1f38` |
| koboldcpp | bge-m3 | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.06193 | unavailable | `ad7224cc1f38` |
| koboldcpp | bge-m3 | paraphrase | 12 | 0 | 12/12 | unavailable | 0.06327 | unavailable | `ad7224cc1f38` |
| koboldcpp | bge-m3 | scifact-test | 900 | 0 | 459/900 | unavailable | 0.03336 | unavailable | `1cd20b6cfca1` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
