# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-models-lmstudio-nomic-embed-text-v1.5`. Experiment run: `embed-embedding-models-1`. Measured code: `4b66d4a90cf6b6b16a2d64dc416c2bd57eeaa80b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-d7666284b687 | all categories | 300 / 300 | 0.7049 | 0.5519 / 0.7715 / 0.8429 | 0.6692 | 23.1 / 36.3 | 150.2 | unavailable |
| embed-embedding-models-1-d7666284b687 | scifact-test | 300 / 300 | 0.7049 | 0.5519 / 0.7715 / 0.8429 | 0.6692 | 23.1 / 36.3 |  |  |
| embed-embedding-models-1-f37bc28b542a | all categories | 284 / 284 | 0.6147 | 0.433 / 0.6591 / 0.763 | 0.5941 | 20.8 / 28 | 171.4 | unavailable |
| embed-embedding-models-1-f37bc28b542a | legal-summarization-test | 284 / 284 | 0.6147 | 0.433 / 0.6591 / 0.763 | 0.5941 | 20.8 / 28 |  |  |
| embed-embedding-models-1-feea70f748b6 | all categories | 24 / 24 | 0.9271 | 0.7778 / 1 / 1 | 0.9181 | 14.4 / 28.9 | 200.5 | unavailable |
| embed-embedding-models-1-feea70f748b6 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14 / 29.2 |  |  |
| embed-embedding-models-1-feea70f748b6 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 13.6 / 26.4 |  |  |
| embed-embedding-models-1-feea70f748b6 | multi-relevant | 4 / 4 | 0.9329 | 0.4167 / 1 / 1 | 1 | 15.2 / 21.6 |  |  |
| embed-embedding-models-1-feea70f748b6 | negation | 4 / 4 | 0.8467 | 0.75 / 1 / 1 | 0.8 | 11.4 / 27.7 |  |  |
| embed-embedding-models-1-feea70f748b6 | numeric-detail | 4 / 4 | 0.7827 | 0.5 / 1 / 1 | 0.7083 | 14.5 / 25.8 |  |  |
| embed-embedding-models-1-feea70f748b6 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.4 / 18.9 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-d7666284b687 | none | 0 | 0 | 10144 | changed / changed | 0.0455 | nomic-embed-text-v1.5-q8 |
| embed-embedding-models-1-f37bc28b542a | none | 0 | 0 | 6513 | changed / changed | 0.05792 | nomic-embed-text-v1.5-q8 |
| embed-embedding-models-1-feea70f748b6 | none | 0 | 0 | 211 | changed / changed | 0.05191 | nomic-embed-text-v1.5-q8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-nomic-embed-text-v1.5-original | raider-windows | windows-11-native | lmstudio | nomic-embed-text-v1.5 | succeeded |
| lmstudio-nomic-embed-text-v1.5-scifact | raider-windows | windows-11-native | lmstudio | nomic-embed-text-v1.5 | succeeded |
| lmstudio-nomic-embed-text-v1.5-legal | raider-windows | windows-11-native | lmstudio | nomic-embed-text-v1.5 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | nomic-embed-text-v1.5 | hard-negative | 12 | 0 | 12/12 | unavailable | 0.01398 | unavailable | `feea70f748b6` |
| lmstudio | nomic-embed-text-v1.5 | legal-summarization-test | 852 | 0 | 417/852 | unavailable | 0.02077 | unavailable | `f37bc28b542a` |
| lmstudio | nomic-embed-text-v1.5 | lexical | 12 | 0 | 12/12 | unavailable | 0.01355 | unavailable | `feea70f748b6` |
| lmstudio | nomic-embed-text-v1.5 | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.01519 | unavailable | `feea70f748b6` |
| lmstudio | nomic-embed-text-v1.5 | negation | 12 | 0 | 9/12 | unavailable | 0.01135 | unavailable | `feea70f748b6` |
| lmstudio | nomic-embed-text-v1.5 | numeric-detail | 12 | 0 | 6/12 | unavailable | 0.0145 | unavailable | `feea70f748b6` |
| lmstudio | nomic-embed-text-v1.5 | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01439 | unavailable | `feea70f748b6` |
| lmstudio | nomic-embed-text-v1.5 | scifact-test | 900 | 0 | 522/900 | unavailable | 0.02312 | unavailable | `d7666284b687` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
