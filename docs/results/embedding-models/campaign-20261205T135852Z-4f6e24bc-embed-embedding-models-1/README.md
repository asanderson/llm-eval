# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-models-ollama-nomic`. Experiment run: `embed-embedding-models-1`. Measured code: `4b66d4a90cf6b6b16a2d64dc416c2bd57eeaa80b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-18e2d3bd4530 | all categories | 24 / 24 | 0.9271 | 0.7778 / 1 / 1 | 0.9181 | 11.2 / 35.2 | 178.2 | 7221 |
| embed-embedding-models-1-18e2d3bd4530 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 9.29 / 22.8 |  |  |
| embed-embedding-models-1-18e2d3bd4530 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 15.3 / 33.9 |  |  |
| embed-embedding-models-1-18e2d3bd4530 | multi-relevant | 4 / 4 | 0.9329 | 0.4167 / 1 / 1 | 1 | 17.5 / 33 |  |  |
| embed-embedding-models-1-18e2d3bd4530 | negation | 4 / 4 | 0.8467 | 0.75 / 1 / 1 | 0.8 | 28.4 / 34.2 |  |  |
| embed-embedding-models-1-18e2d3bd4530 | numeric-detail | 4 / 4 | 0.7827 | 0.5 / 1 / 1 | 0.7083 | 10.6 / 35.6 |  |  |
| embed-embedding-models-1-18e2d3bd4530 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 10.1 / 34.7 |  |  |
| embed-embedding-models-1-b5353e391d19 | all categories | 284 / 284 | 0.6147 | 0.433 / 0.6591 / 0.763 | 0.5941 | 25.5 / 40.8 | 147.1 | 1.753e+04 |
| embed-embedding-models-1-b5353e391d19 | legal-summarization-test | 284 / 284 | 0.6147 | 0.433 / 0.6591 / 0.763 | 0.5941 | 25.5 / 40.8 |  |  |
| embed-embedding-models-1-f9f1015098ca | all categories | 300 / 300 | 0.7049 | 0.5519 / 0.7715 / 0.8429 | 0.6692 | 28.7 / 39.2 | 130 | 4.434e+04 |
| embed-embedding-models-1-f9f1015098ca | scifact-test | 300 / 300 | 0.7049 | 0.5519 / 0.7715 / 0.8429 | 0.6692 | 28.7 / 39.2 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-18e2d3bd4530 | none | 0 | 0 | 211 | changed / changed | 1.688 | nomic-embed-text-v1.5-q8 |
| embed-embedding-models-1-b5353e391d19 | none | 0 | 0 | 6513 | changed / changed | 0.06186 | nomic-embed-text-v1.5-q8 |
| embed-embedding-models-1-f9f1015098ca | none | 0 | 0 | 10144 | refused / refused | 0.06175 | nomic-embed-text-v1.5-q8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-nomic-embed-text-v1.5-original | raider-windows | windows-11-native | ollama | nomic-embed-text-v1.5 | succeeded |
| ollama-nomic-embed-text-v1.5-scifact | raider-windows | windows-11-native | ollama | nomic-embed-text-v1.5 | succeeded |
| ollama-nomic-embed-text-v1.5-legal | raider-windows | windows-11-native | ollama | nomic-embed-text-v1.5 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | nomic-embed-text-v1.5 | hard-negative | 12 | 0 | 12/12 | unavailable | 0.009289 | unavailable | `18e2d3bd4530` |
| ollama | nomic-embed-text-v1.5 | legal-summarization-test | 852 | 0 | 417/852 | unavailable | 0.0255 | unavailable | `b5353e391d19` |
| ollama | nomic-embed-text-v1.5 | lexical | 12 | 0 | 12/12 | unavailable | 0.01532 | unavailable | `18e2d3bd4530` |
| ollama | nomic-embed-text-v1.5 | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.0175 | unavailable | `18e2d3bd4530` |
| ollama | nomic-embed-text-v1.5 | negation | 12 | 0 | 9/12 | unavailable | 0.0284 | unavailable | `18e2d3bd4530` |
| ollama | nomic-embed-text-v1.5 | numeric-detail | 12 | 0 | 6/12 | unavailable | 0.01059 | unavailable | `18e2d3bd4530` |
| ollama | nomic-embed-text-v1.5 | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01011 | unavailable | `18e2d3bd4530` |
| ollama | nomic-embed-text-v1.5 | scifact-test | 900 | 0 | 522/900 | unavailable | 0.02871 | unavailable | `f9f1015098ca` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
