# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-step6-llama.cpp-granite-embedding-311m-multilingual-r2`. Experiment run: `embed-embedding-models-1`. Measured code: `3f3ef78401bf4b27fdaa3181b815bf7a68455026`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-0563f330d318 | all categories | 284 / 284 | 0.6139 | 0.4263 / 0.6607 / 0.7654 | 0.5902 | 7.7 / 23.3 | 143.6 | 1.583e+04 |
| embed-embedding-models-1-0563f330d318 | legal-summarization-test | 284 / 284 | 0.6139 | 0.4263 / 0.6607 / 0.7654 | 0.5902 | 7.7 / 23.3 |  |  |
| embed-embedding-models-1-b844d31dcc97 | all categories | 24 / 24 | 0.9378 | 0.7778 / 1 / 1 | 0.9201 | 14.6 / 21.1 | 162.9 | 5958 |
| embed-embedding-models-1-b844d31dcc97 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.9 / 16.7 |  |  |
| embed-embedding-models-1-b844d31dcc97 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14 / 25.7 |  |  |
| embed-embedding-models-1-b844d31dcc97 | multi-relevant | 4 / 4 | 0.9867 | 0.4167 / 1 / 1 | 1 | 14.1 / 22.8 |  |  |
| embed-embedding-models-1-b844d31dcc97 | negation | 4 / 4 | 0.7654 | 0.5 / 1 / 1 | 0.6875 | 14.7 / 16.6 |  |  |
| embed-embedding-models-1-b844d31dcc97 | numeric-detail | 4 / 4 | 0.875 | 0.75 / 1 / 1 | 0.8333 | 14.9 / 23.1 |  |  |
| embed-embedding-models-1-b844d31dcc97 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.6 / 17.1 |  |  |
| embed-embedding-models-1-eb992ef4a97b | all categories | 300 / 300 | 0.709 | 0.5643 / 0.7759 / 0.8436 | 0.6743 | 24.8 / 29.2 | 102.1 | 3.157e+04 |
| embed-embedding-models-1-eb992ef4a97b | scifact-test | 300 / 300 | 0.709 | 0.5643 / 0.7759 / 0.8436 | 0.6743 | 24.8 / 29.2 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-0563f330d318 | none | 0 | 0 | 6496 | changed / changed | 0.04688 | granite-embedding-311m-multilingual-r2-q8 |
| embed-embedding-models-1-b844d31dcc97 | none | 0 | 0 | 194 | changed / changed | 0.0403 | granite-embedding-311m-multilingual-r2-q8 |
| embed-embedding-models-1-eb992ef4a97b | none | 0 | 0 | 10127 | changed / changed | 0.04922 | granite-embedding-311m-multilingual-r2-q8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-granite-embedding-311m-multilingual-r2-original | raider-windows | windows-11-native | llama.cpp | granite-embedding-311m-multilingual-r2 | succeeded |
| llama.cpp-granite-embedding-311m-multilingual-r2-scifact | raider-windows | windows-11-native | llama.cpp | granite-embedding-311m-multilingual-r2 | succeeded |
| llama.cpp-granite-embedding-311m-multilingual-r2-legal | raider-windows | windows-11-native | llama.cpp | granite-embedding-311m-multilingual-r2 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | granite-embedding-311m-multilingual-r2 | hard-negative | 12 | 0 | 12/12 | unavailable | 0.01493 | unavailable | `b844d31dcc97` |
| llama.cpp | granite-embedding-311m-multilingual-r2 | legal-summarization-test | 852 | 0 | 405/852 | unavailable | 0.007699 | unavailable | `0563f330d318` |
| llama.cpp | granite-embedding-311m-multilingual-r2 | lexical | 12 | 0 | 12/12 | unavailable | 0.01398 | unavailable | `b844d31dcc97` |
| llama.cpp | granite-embedding-311m-multilingual-r2 | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.01413 | unavailable | `b844d31dcc97` |
| llama.cpp | granite-embedding-311m-multilingual-r2 | negation | 12 | 0 | 6/12 | unavailable | 0.0147 | unavailable | `b844d31dcc97` |
| llama.cpp | granite-embedding-311m-multilingual-r2 | numeric-detail | 12 | 0 | 9/12 | unavailable | 0.01489 | unavailable | `b844d31dcc97` |
| llama.cpp | granite-embedding-311m-multilingual-r2 | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01462 | unavailable | `b844d31dcc97` |
| llama.cpp | granite-embedding-311m-multilingual-r2 | scifact-test | 900 | 0 | 537/900 | unavailable | 0.02481 | unavailable | `eb992ef4a97b` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261215T120110Z-a8139405-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
