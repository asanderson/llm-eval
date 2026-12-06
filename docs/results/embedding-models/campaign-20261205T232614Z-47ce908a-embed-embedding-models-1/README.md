# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-models-lmstudio-embeddinggemma-2`. Experiment run: `embed-embedding-models-1`. Measured code: `4b66d4a90cf6b6b16a2d64dc416c2bd57eeaa80b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-16619c644d87 | all categories | 300 / 300 | 0.866 | 0.7466 / 0.9011 / 0.9509 | 0.8434 | 34.4 / 42.5 | 69.08 | unavailable |
| embed-embedding-models-1-16619c644d87 | scifact-test | 300 / 300 | 0.866 | 0.7466 / 0.9011 / 0.9509 | 0.8434 | 34.4 / 42.5 |  |  |
| embed-embedding-models-1-8991f4a7def3 | all categories | 24 / 24 | 0.9776 | 0.8611 / 1 / 1 | 0.9722 | 13.4 / 32.8 | 86.69 | unavailable |
| embed-embedding-models-1-8991f4a7def3 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 12.9 / 32.2 |  |  |
| embed-embedding-models-1-8991f4a7def3 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 25.8 / 34.3 |  |  |
| embed-embedding-models-1-8991f4a7def3 | multi-relevant | 4 / 4 | 0.9908 | 0.4167 / 1 / 1 | 1 | 13.1 / 21 |  |  |
| embed-embedding-models-1-8991f4a7def3 | negation | 4 / 4 | 0.875 | 0.75 / 1 / 1 | 0.8333 | 13.1 / 21.4 |  |  |
| embed-embedding-models-1-8991f4a7def3 | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.4 / 31.9 |  |  |
| embed-embedding-models-1-8991f4a7def3 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 13.2 / 25.9 |  |  |
| embed-embedding-models-1-edcf8028c3b6 | all categories | 284 / 284 | 0.6214 | 0.4635 / 0.6564 / 0.7371 | 0.6091 | 20.2 / 35.5 | 83.46 | unavailable |
| embed-embedding-models-1-edcf8028c3b6 | legal-summarization-test | 284 / 284 | 0.6214 | 0.4635 / 0.6564 / 0.7371 | 0.6091 | 20.2 / 35.5 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-16619c644d87 | none | 0 | 0 | 10147 | changed / changed | 0.06448 | embeddinggemma-2-q8 |
| embed-embedding-models-1-8991f4a7def3 | none | 0 | 0 | 214 | changed / changed | 0.1127 | embeddinggemma-2-q8 |
| embed-embedding-models-1-edcf8028c3b6 | none | 0 | 0 | 6516 | changed / changed | 0.1054 | embeddinggemma-2-q8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-embeddinggemma-2-original | raider-windows | windows-11-native | lmstudio | embeddinggemma-2 | succeeded |
| lmstudio-embeddinggemma-2-scifact | raider-windows | windows-11-native | lmstudio | embeddinggemma-2 | succeeded |
| lmstudio-embeddinggemma-2-legal | raider-windows | windows-11-native | lmstudio | embeddinggemma-2 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | embeddinggemma-2 | hard-negative | 12 | 0 | 12/12 | unavailable | 0.01289 | unavailable | `8991f4a7def3` |
| lmstudio | embeddinggemma-2 | legal-summarization-test | 852 | 0 | 444/852 | unavailable | 0.02021 | unavailable | `edcf8028c3b6` |
| lmstudio | embeddinggemma-2 | lexical | 12 | 0 | 12/12 | unavailable | 0.02577 | unavailable | `8991f4a7def3` |
| lmstudio | embeddinggemma-2 | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.01309 | unavailable | `8991f4a7def3` |
| lmstudio | embeddinggemma-2 | negation | 12 | 0 | 9/12 | unavailable | 0.01313 | unavailable | `8991f4a7def3` |
| lmstudio | embeddinggemma-2 | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.01435 | unavailable | `8991f4a7def3` |
| lmstudio | embeddinggemma-2 | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01325 | unavailable | `8991f4a7def3` |
| lmstudio | embeddinggemma-2 | scifact-test | 900 | 0 | 708/900 | unavailable | 0.03444 | unavailable | `16619c644d87` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
