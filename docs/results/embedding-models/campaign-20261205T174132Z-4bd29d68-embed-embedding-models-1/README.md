# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-models-koboldcpp-llama-nemotron-embed-1b-v2`. Experiment run: `embed-embedding-models-1`. Measured code: `4b66d4a90cf6b6b16a2d64dc416c2bd57eeaa80b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-6521f97011e8 | all categories | 300 / 300 | 0.7763 | 0.6222 / 0.8379 / 0.9087 | 0.7392 | 125 / 141 | 18.02 | 5831 |
| embed-embedding-models-1-6521f97011e8 | scifact-test | 300 / 300 | 0.7763 | 0.6222 / 0.8379 / 0.9087 | 0.7392 | 125 / 141 |  |  |
| embed-embedding-models-1-ac5aef26274c | all categories | 24 / 24 | 0.9794 | 0.8611 / 1 / 1 | 0.9792 | 99.1 / 109 | 20.06 | 786.1 |
| embed-embedding-models-1-ac5aef26274c | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 95 / 108 |  |  |
| embed-embedding-models-1-ac5aef26274c | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 101 / 108 |  |  |
| embed-embedding-models-1-ac5aef26274c | multi-relevant | 4 / 4 | 0.9687 | 0.4167 / 1 / 1 | 1 | 96.6 / 109 |  |  |
| embed-embedding-models-1-ac5aef26274c | negation | 4 / 4 | 0.9077 | 0.75 / 1 / 1 | 0.875 | 98.2 / 111 |  |  |
| embed-embedding-models-1-ac5aef26274c | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 105 / 109 |  |  |
| embed-embedding-models-1-ac5aef26274c | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 98 / 110 |  |  |
| embed-embedding-models-1-f7d6885dd908 | all categories | 284 / 284 | 0.7106 | 0.5251 / 0.7698 / 0.833 | 0.6935 | 86.2 / 119 | 19.82 | 2255 |
| embed-embedding-models-1-f7d6885dd908 | legal-summarization-test | 284 / 284 | 0.7106 | 0.5251 / 0.7698 / 0.833 | 0.6935 | 86.2 / 119 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-6521f97011e8 | none | 0 | 0 | 10136 | changed / changed | 0.2446 | llama-nemotron-embed-1B-v2-Q8_0 |
| embed-embedding-models-1-ac5aef26274c | none | 0 | 0 | 203 | changed / changed | 0.1763 | llama-nemotron-embed-1B-v2-Q8_0 |
| embed-embedding-models-1-f7d6885dd908 | none | 0 | 0 | 6505 | changed / changed | 0.2993 | llama-nemotron-embed-1B-v2-Q8_0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| koboldcpp-llama-nemotron-embed-1b-v2-original | raider-windows | windows-11-native | koboldcpp | llama-nemotron-embed-1b-v2 | succeeded |
| koboldcpp-llama-nemotron-embed-1b-v2-scifact | raider-windows | windows-11-native | koboldcpp | llama-nemotron-embed-1b-v2 | succeeded |
| koboldcpp-llama-nemotron-embed-1b-v2-legal | raider-windows | windows-11-native | koboldcpp | llama-nemotron-embed-1b-v2 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | llama-nemotron-embed-1b-v2 | hard-negative | 12 | 0 | 12/12 | unavailable | 0.09497 | unavailable | `ac5aef26274c` |
| koboldcpp | llama-nemotron-embed-1b-v2 | legal-summarization-test | 852 | 0 | 501/852 | unavailable | 0.08617 | unavailable | `f7d6885dd908` |
| koboldcpp | llama-nemotron-embed-1b-v2 | lexical | 12 | 0 | 12/12 | unavailable | 0.1011 | unavailable | `ac5aef26274c` |
| koboldcpp | llama-nemotron-embed-1b-v2 | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.09663 | unavailable | `ac5aef26274c` |
| koboldcpp | llama-nemotron-embed-1b-v2 | negation | 12 | 0 | 9/12 | unavailable | 0.09822 | unavailable | `ac5aef26274c` |
| koboldcpp | llama-nemotron-embed-1b-v2 | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.1046 | unavailable | `ac5aef26274c` |
| koboldcpp | llama-nemotron-embed-1b-v2 | paraphrase | 12 | 0 | 12/12 | unavailable | 0.09799 | unavailable | `ac5aef26274c` |
| koboldcpp | llama-nemotron-embed-1b-v2 | scifact-test | 900 | 0 | 588/900 | unavailable | 0.1254 | unavailable | `6521f97011e8` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
