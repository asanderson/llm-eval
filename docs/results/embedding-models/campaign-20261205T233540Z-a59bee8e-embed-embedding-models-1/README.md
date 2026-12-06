# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-models-lmstudio-nomic-embed-text-v2-moe`. Experiment run: `embed-embedding-models-1`. Measured code: `4b66d4a90cf6b6b16a2d64dc416c2bd57eeaa80b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-37de99b49711 | all categories | 24 / 24 | 0.9768 | 0.8611 / 1 / 1 | 0.9792 | 9.16 / 22.3 | 192.5 | unavailable |
| embed-embedding-models-1-37de99b49711 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 8.15 / 19.4 |  |  |
| embed-embedding-models-1-37de99b49711 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 12.8 / 21 |  |  |
| embed-embedding-models-1-37de99b49711 | multi-relevant | 4 / 4 | 0.953 | 0.4167 / 1 / 1 | 1 | 9.19 / 22.2 |  |  |
| embed-embedding-models-1-37de99b49711 | negation | 4 / 4 | 0.9077 | 0.75 / 1 / 1 | 0.875 | 7.47 / 20.1 |  |  |
| embed-embedding-models-1-37de99b49711 | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 8.44 / 19.4 |  |  |
| embed-embedding-models-1-37de99b49711 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.2 / 26.6 |  |  |
| embed-embedding-models-1-c308df1c735f | all categories | 284 / 284 | 0.6517 | 0.4679 / 0.6955 / 0.7993 | 0.6283 | 20.8 / 24.9 | 175.6 | unavailable |
| embed-embedding-models-1-c308df1c735f | legal-summarization-test | 284 / 284 | 0.6517 | 0.4679 / 0.6955 / 0.7993 | 0.6283 | 20.8 / 24.9 |  |  |
| embed-embedding-models-1-c70b2dd05a5a | all categories | 300 / 300 | 0.6735 | 0.5242 / 0.7302 / 0.8022 | 0.6376 | 34.3 / 42.2 | 162.8 | unavailable |
| embed-embedding-models-1-c70b2dd05a5a | scifact-test | 300 / 300 | 0.6735 | 0.5242 / 0.7302 / 0.8022 | 0.6376 | 34.3 / 42.2 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-37de99b49711 | none | 0 | 0 | 211 | changed / changed | 0.0607 | nomic-embed-text-v2-moe-q8 |
| embed-embedding-models-1-c308df1c735f | 1536 | 34 | 0 | 1553 | changed / changed | 0.0526 | nomic-embed-text-v2-moe-q8 |
| embed-embedding-models-1-c70b2dd05a5a | 732 | 4959 | 0 | 749 | changed / changed | 0.0141 | nomic-embed-text-v2-moe-q8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-nomic-embed-text-v2-moe-original | raider-windows | windows-11-native | lmstudio | nomic-embed-text-v2-moe | succeeded |
| lmstudio-nomic-embed-text-v2-moe-scifact | raider-windows | windows-11-native | lmstudio | nomic-embed-text-v2-moe | succeeded |
| lmstudio-nomic-embed-text-v2-moe-legal | raider-windows | windows-11-native | lmstudio | nomic-embed-text-v2-moe | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | nomic-embed-text-v2-moe | hard-negative | 12 | 0 | 12/12 | unavailable | 0.008152 | unavailable | `37de99b49711` |
| lmstudio | nomic-embed-text-v2-moe | legal-summarization-test | 852 | 0 | 444/852 | unavailable | 0.02079 | unavailable | `c308df1c735f` |
| lmstudio | nomic-embed-text-v2-moe | lexical | 12 | 0 | 12/12 | unavailable | 0.01276 | unavailable | `37de99b49711` |
| lmstudio | nomic-embed-text-v2-moe | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.009195 | unavailable | `37de99b49711` |
| lmstudio | nomic-embed-text-v2-moe | negation | 12 | 0 | 9/12 | unavailable | 0.007473 | unavailable | `37de99b49711` |
| lmstudio | nomic-embed-text-v2-moe | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.008435 | unavailable | `37de99b49711` |
| lmstudio | nomic-embed-text-v2-moe | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01417 | unavailable | `37de99b49711` |
| lmstudio | nomic-embed-text-v2-moe | scifact-test | 900 | 0 | 492/900 | unavailable | 0.03429 | unavailable | `c70b2dd05a5a` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
