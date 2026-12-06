# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-models-koboldcpp-granite-embedding-english-r2`. Experiment run: `embed-embedding-models-1`. Measured code: `4b66d4a90cf6b6b16a2d64dc416c2bd57eeaa80b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-5110c1b73a58 | all categories | 300 / 300 | 0.7592 | 0.5993 / 0.8391 / 0.8917 | 0.7219 | 24.2 / 37.5 | 84.61 | 2.589e+04 |
| embed-embedding-models-1-5110c1b73a58 | scifact-test | 300 / 300 | 0.7592 | 0.5993 / 0.8391 / 0.8917 | 0.7219 | 24.2 / 37.5 |  |  |
| embed-embedding-models-1-a3ae510f0e7d | all categories | 284 / 284 | 0.6244 | 0.4492 / 0.6667 / 0.7706 | 0.6043 | 56.2 / 71.6 | 98.42 | 1.11e+04 |
| embed-embedding-models-1-a3ae510f0e7d | legal-summarization-test | 284 / 284 | 0.6244 | 0.4492 / 0.6667 / 0.7706 | 0.6043 | 56.2 / 71.6 |  |  |
| embed-embedding-models-1-b832d7edd402 | all categories | 24 / 24 | 0.9232 | 0.7778 / 0.9167 / 1 | 0.9087 | 62.7 / 64.3 | 102.5 | 3829 |
| embed-embedding-models-1-b832d7edd402 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 62.8 / 63.8 |  |  |
| embed-embedding-models-1-b832d7edd402 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 62.6 / 64.5 |  |  |
| embed-embedding-models-1-b832d7edd402 | multi-relevant | 4 / 4 | 0.9593 | 0.4167 / 1 / 1 | 1 | 63 / 64.5 |  |  |
| embed-embedding-models-1-b832d7edd402 | negation | 4 / 4 | 0.7468 | 0.5 / 0.75 / 1 | 0.6667 | 62.4 / 63.9 |  |  |
| embed-embedding-models-1-b832d7edd402 | numeric-detail | 4 / 4 | 0.8333 | 0.75 / 0.75 / 1 | 0.7857 | 63 / 63.8 |  |  |
| embed-embedding-models-1-b832d7edd402 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 62.4 / 64.7 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-5110c1b73a58 | none | 0 | 0 | 10127 | changed / changed | 0.2102 | granite-embedding-english-r2.Q8_0 |
| embed-embedding-models-1-a3ae510f0e7d | none | 0 | 0 | 6496 | changed / changed | 0.05102 | granite-embedding-english-r2.Q8_0 |
| embed-embedding-models-1-b832d7edd402 | none | 0 | 0 | 194 | changed / changed | 0.07259 | granite-embedding-english-r2.Q8_0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| koboldcpp-granite-embedding-english-r2-original | raider-windows | windows-11-native | koboldcpp | granite-embedding-english-r2 | succeeded |
| koboldcpp-granite-embedding-english-r2-scifact | raider-windows | windows-11-native | koboldcpp | granite-embedding-english-r2 | succeeded |
| koboldcpp-granite-embedding-english-r2-legal | raider-windows | windows-11-native | koboldcpp | granite-embedding-english-r2 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | granite-embedding-english-r2 | hard-negative | 12 | 0 | 12/12 | unavailable | 0.06283 | unavailable | `b832d7edd402` |
| koboldcpp | granite-embedding-english-r2 | legal-summarization-test | 852 | 0 | 426/852 | unavailable | 0.05616 | unavailable | `a3ae510f0e7d` |
| koboldcpp | granite-embedding-english-r2 | lexical | 12 | 0 | 12/12 | unavailable | 0.06259 | unavailable | `b832d7edd402` |
| koboldcpp | granite-embedding-english-r2 | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.06296 | unavailable | `b832d7edd402` |
| koboldcpp | granite-embedding-english-r2 | negation | 12 | 0 | 6/12 | unavailable | 0.06238 | unavailable | `b832d7edd402` |
| koboldcpp | granite-embedding-english-r2 | numeric-detail | 12 | 0 | 9/12 | unavailable | 0.06295 | unavailable | `b832d7edd402` |
| koboldcpp | granite-embedding-english-r2 | paraphrase | 12 | 0 | 12/12 | unavailable | 0.06242 | unavailable | `b832d7edd402` |
| koboldcpp | granite-embedding-english-r2 | scifact-test | 900 | 0 | 567/900 | unavailable | 0.02418 | unavailable | `5110c1b73a58` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
