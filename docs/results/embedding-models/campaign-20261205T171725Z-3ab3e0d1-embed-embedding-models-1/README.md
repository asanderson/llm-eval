# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-models-koboldcpp-granite-embedding-311m-multilingual-r2`. Experiment run: `embed-embedding-models-1`. Measured code: `4b66d4a90cf6b6b16a2d64dc416c2bd57eeaa80b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-5ee4701fb930 | all categories | 24 / 24 | 0.9378 | 0.7778 / 1 / 1 | 0.9201 | 63 / 65 | 98.11 | 3589 |
| embed-embedding-models-1-5ee4701fb930 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 63.1 / 64.4 |  |  |
| embed-embedding-models-1-5ee4701fb930 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 63.4 / 64.1 |  |  |
| embed-embedding-models-1-5ee4701fb930 | multi-relevant | 4 / 4 | 0.9867 | 0.4167 / 1 / 1 | 1 | 63 / 65 |  |  |
| embed-embedding-models-1-5ee4701fb930 | negation | 4 / 4 | 0.7654 | 0.5 / 1 / 1 | 0.6875 | 62.8 / 65.6 |  |  |
| embed-embedding-models-1-5ee4701fb930 | numeric-detail | 4 / 4 | 0.875 | 0.75 / 1 / 1 | 0.8333 | 63 / 64.2 |  |  |
| embed-embedding-models-1-5ee4701fb930 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 62.8 / 64.5 |  |  |
| embed-embedding-models-1-6d7cbb2bcbb5 | all categories | 300 / 300 | 0.7092 | 0.5643 / 0.7759 / 0.8436 | 0.6745 | 24 / 35.8 | 81.99 | 2.535e+04 |
| embed-embedding-models-1-6d7cbb2bcbb5 | scifact-test | 300 / 300 | 0.7092 | 0.5643 / 0.7759 / 0.8436 | 0.6745 | 24 / 35.8 |  |  |
| embed-embedding-models-1-871168ea6822 | all categories | 284 / 284 | 0.6183 | 0.4369 / 0.6607 / 0.7654 | 0.5962 | 56.5 / 71.8 | 97.76 | 1.078e+04 |
| embed-embedding-models-1-871168ea6822 | legal-summarization-test | 284 / 284 | 0.6183 | 0.4369 / 0.6607 / 0.7654 | 0.5962 | 56.5 / 71.8 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-5ee4701fb930 | none | 0 | 0 | 194 | changed / changed | 0.08828 | granite-embedding-311M-multilingual-r2-Q8_0 |
| embed-embedding-models-1-6d7cbb2bcbb5 | none | 0 | 0 | 10127 | changed / changed | 0.5226 | granite-embedding-311M-multilingual-r2-Q8_0 |
| embed-embedding-models-1-871168ea6822 | none | 0 | 0 | 6496 | changed / changed | 0.04791 | granite-embedding-311M-multilingual-r2-Q8_0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| koboldcpp-granite-embedding-311m-multilingual-r2-original | raider-windows | windows-11-native | koboldcpp | granite-embedding-311m-multilingual-r2 | succeeded |
| koboldcpp-granite-embedding-311m-multilingual-r2-scifact | raider-windows | windows-11-native | koboldcpp | granite-embedding-311m-multilingual-r2 | succeeded |
| koboldcpp-granite-embedding-311m-multilingual-r2-legal | raider-windows | windows-11-native | koboldcpp | granite-embedding-311m-multilingual-r2 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | granite-embedding-311m-multilingual-r2 | hard-negative | 12 | 0 | 12/12 | unavailable | 0.06307 | unavailable | `5ee4701fb930` |
| koboldcpp | granite-embedding-311m-multilingual-r2 | legal-summarization-test | 852 | 0 | 414/852 | unavailable | 0.05648 | unavailable | `871168ea6822` |
| koboldcpp | granite-embedding-311m-multilingual-r2 | lexical | 12 | 0 | 12/12 | unavailable | 0.06344 | unavailable | `5ee4701fb930` |
| koboldcpp | granite-embedding-311m-multilingual-r2 | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.06296 | unavailable | `5ee4701fb930` |
| koboldcpp | granite-embedding-311m-multilingual-r2 | negation | 12 | 0 | 6/12 | unavailable | 0.06281 | unavailable | `5ee4701fb930` |
| koboldcpp | granite-embedding-311m-multilingual-r2 | numeric-detail | 12 | 0 | 9/12 | unavailable | 0.06304 | unavailable | `5ee4701fb930` |
| koboldcpp | granite-embedding-311m-multilingual-r2 | paraphrase | 12 | 0 | 12/12 | unavailable | 0.06279 | unavailable | `5ee4701fb930` |
| koboldcpp | granite-embedding-311m-multilingual-r2 | scifact-test | 900 | 0 | 537/900 | unavailable | 0.02396 | unavailable | `6d7cbb2bcbb5` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
