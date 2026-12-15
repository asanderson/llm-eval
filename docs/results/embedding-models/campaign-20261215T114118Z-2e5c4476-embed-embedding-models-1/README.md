# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-step6-llama.cpp-llama-nemotron-embed-1b-v2`. Experiment run: `embed-embedding-models-1`. Measured code: `3f3ef78401bf4b27fdaa3181b815bf7a68455026`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-5959b1497e9b | all categories | 284 / 284 | 0.7106 | 0.5251 / 0.7698 / 0.833 | 0.6935 | 9.45 / 24.2 | 111 | 1.264e+04 |
| embed-embedding-models-1-5959b1497e9b | legal-summarization-test | 284 / 284 | 0.7106 | 0.5251 / 0.7698 / 0.833 | 0.6935 | 9.45 / 24.2 |  |  |
| embed-embedding-models-1-6e8c3a2726bd | all categories | 24 / 24 | 0.9794 | 0.8611 / 1 / 1 | 0.9792 | 12.1 / 21.5 | 135.2 | 5298 |
| embed-embedding-models-1-6e8c3a2726bd | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 9.6 / 17 |  |  |
| embed-embedding-models-1-6e8c3a2726bd | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 15.1 / 21.5 |  |  |
| embed-embedding-models-1-6e8c3a2726bd | multi-relevant | 4 / 4 | 0.9687 | 0.4167 / 1 / 1 | 1 | 12.6 / 20.8 |  |  |
| embed-embedding-models-1-6e8c3a2726bd | negation | 4 / 4 | 0.9077 | 0.75 / 1 / 1 | 0.875 | 12 / 24 |  |  |
| embed-embedding-models-1-6e8c3a2726bd | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 6.99 / 15.3 |  |  |
| embed-embedding-models-1-6e8c3a2726bd | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 12.3 / 23 |  |  |
| embed-embedding-models-1-7d9b26f6bd28 | all categories | 300 / 300 | 0.7763 | 0.6222 / 0.8379 / 0.9087 | 0.7392 | 69.1 / 80.9 | 70.29 | 2.274e+04 |
| embed-embedding-models-1-7d9b26f6bd28 | scifact-test | 300 / 300 | 0.7763 | 0.6222 / 0.8379 / 0.9087 | 0.7392 | 69.1 / 80.9 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-5959b1497e9b | none | 0 | 0 | 6505 | changed / changed | 0.2259 | llama-nemotron-embed-1b-v2-q8 |
| embed-embedding-models-1-6e8c3a2726bd | none | 0 | 0 | 203 | changed / changed | 0.07868 | llama-nemotron-embed-1b-v2-q8 |
| embed-embedding-models-1-7d9b26f6bd28 | none | 0 | 0 | 10136 | changed / changed | 0.05828 | llama-nemotron-embed-1b-v2-q8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-llama-nemotron-embed-1b-v2-original | raider-windows | windows-11-native | llama.cpp | llama-nemotron-embed-1b-v2 | succeeded |
| llama.cpp-llama-nemotron-embed-1b-v2-scifact | raider-windows | windows-11-native | llama.cpp | llama-nemotron-embed-1b-v2 | succeeded |
| llama.cpp-llama-nemotron-embed-1b-v2-legal | raider-windows | windows-11-native | llama.cpp | llama-nemotron-embed-1b-v2 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | llama-nemotron-embed-1b-v2 | hard-negative | 12 | 0 | 12/12 | unavailable | 0.009598 | unavailable | `6e8c3a2726bd` |
| llama.cpp | llama-nemotron-embed-1b-v2 | legal-summarization-test | 852 | 0 | 501/852 | unavailable | 0.009449 | unavailable | `5959b1497e9b` |
| llama.cpp | llama-nemotron-embed-1b-v2 | lexical | 12 | 0 | 12/12 | unavailable | 0.01508 | unavailable | `6e8c3a2726bd` |
| llama.cpp | llama-nemotron-embed-1b-v2 | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.01257 | unavailable | `6e8c3a2726bd` |
| llama.cpp | llama-nemotron-embed-1b-v2 | negation | 12 | 0 | 9/12 | unavailable | 0.01201 | unavailable | `6e8c3a2726bd` |
| llama.cpp | llama-nemotron-embed-1b-v2 | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.006994 | unavailable | `6e8c3a2726bd` |
| llama.cpp | llama-nemotron-embed-1b-v2 | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01229 | unavailable | `6e8c3a2726bd` |
| llama.cpp | llama-nemotron-embed-1b-v2 | scifact-test | 900 | 0 | 588/900 | unavailable | 0.06907 | unavailable | `7d9b26f6bd28` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261215T114118Z-2e5c4476-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
