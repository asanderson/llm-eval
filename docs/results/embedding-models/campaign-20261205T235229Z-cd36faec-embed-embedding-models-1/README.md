# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-models-lmstudio-bge-m3`. Experiment run: `embed-embedding-models-1`. Measured code: `4b66d4a90cf6b6b16a2d64dc416c2bd57eeaa80b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-2a1759ed347e | all categories | 24 / 24 | 0.9798 | 0.8611 / 1 / 1 | 0.9792 | 13.3 / 29.8 | 102.2 | unavailable |
| embed-embedding-models-1-2a1759ed347e | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 11.7 / 19 |  |  |
| embed-embedding-models-1-2a1759ed347e | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 13.7 / 16.1 |  |  |
| embed-embedding-models-1-2a1759ed347e | multi-relevant | 4 / 4 | 0.9712 | 0.4167 / 1 / 1 | 1 | 13.7 / 25.2 |  |  |
| embed-embedding-models-1-2a1759ed347e | negation | 4 / 4 | 0.9077 | 0.75 / 1 / 1 | 0.875 | 11.8 / 22.8 |  |  |
| embed-embedding-models-1-2a1759ed347e | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.1 / 32.5 |  |  |
| embed-embedding-models-1-2a1759ed347e | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.4 / 25 |  |  |
| embed-embedding-models-1-2fd2043ae213 | all categories | 284 / 284 | 0.6313 | 0.4453 / 0.6815 / 0.7678 | 0.6152 | 18.5 / 32.9 | 91.6 | unavailable |
| embed-embedding-models-1-2fd2043ae213 | legal-summarization-test | 284 / 284 | 0.6313 | 0.4453 / 0.6815 / 0.7678 | 0.6152 | 18.5 / 32.9 |  |  |
| embed-embedding-models-1-a7cb812899e5 | all categories | 300 / 300 | 0.6435 | 0.4818 / 0.7232 / 0.7834 | 0.6082 | 48.7 / 63.8 | 72.15 | unavailable |
| embed-embedding-models-1-a7cb812899e5 | scifact-test | 300 / 300 | 0.6435 | 0.4818 / 0.7232 / 0.7834 | 0.6082 | 48.7 / 63.8 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-2a1759ed347e | none | 0 | 0 | 194 | changed / changed | 0.1156 | bge-m3-f16 |
| embed-embedding-models-1-2fd2043ae213 | none | 0 | 0 | 6496 | changed / changed | 0.1683 | bge-m3-f16 |
| embed-embedding-models-1-a7cb812899e5 | none | 0 | 0 | 10127 | changed / changed | 0.07289 | bge-m3-f16 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-bge-m3-original | raider-windows | windows-11-native | lmstudio | bge-m3 | succeeded |
| lmstudio-bge-m3-scifact | raider-windows | windows-11-native | lmstudio | bge-m3 | succeeded |
| lmstudio-bge-m3-legal | raider-windows | windows-11-native | lmstudio | bge-m3 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | bge-m3 | hard-negative | 12 | 0 | 12/12 | unavailable | 0.01175 | unavailable | `2a1759ed347e` |
| lmstudio | bge-m3 | legal-summarization-test | 852 | 0 | 432/852 | unavailable | 0.01848 | unavailable | `2fd2043ae213` |
| lmstudio | bge-m3 | lexical | 12 | 0 | 12/12 | unavailable | 0.01374 | unavailable | `2a1759ed347e` |
| lmstudio | bge-m3 | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.01365 | unavailable | `2a1759ed347e` |
| lmstudio | bge-m3 | negation | 12 | 0 | 9/12 | unavailable | 0.01175 | unavailable | `2a1759ed347e` |
| lmstudio | bge-m3 | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.01408 | unavailable | `2a1759ed347e` |
| lmstudio | bge-m3 | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01442 | unavailable | `2a1759ed347e` |
| lmstudio | bge-m3 | scifact-test | 900 | 0 | 459/900 | unavailable | 0.04872 | unavailable | `a7cb812899e5` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
