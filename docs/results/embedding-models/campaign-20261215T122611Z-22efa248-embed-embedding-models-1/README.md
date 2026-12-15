# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-step6-llama.cpp-bge-m3`. Experiment run: `embed-embedding-models-1`. Measured code: `3f3ef78401bf4b27fdaa3181b815bf7a68455026`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-153fa74ab78c | all categories | 24 / 24 | 0.9798 | 0.8611 / 1 / 1 | 0.9792 | 16.4 / 32.3 | 114.5 | 4652 |
| embed-embedding-models-1-153fa74ab78c | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 28.8 / 32.9 |  |  |
| embed-embedding-models-1-153fa74ab78c | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 15.8 / 31.5 |  |  |
| embed-embedding-models-1-153fa74ab78c | multi-relevant | 4 / 4 | 0.9712 | 0.4167 / 1 / 1 | 1 | 16.3 / 25.6 |  |  |
| embed-embedding-models-1-153fa74ab78c | negation | 4 / 4 | 0.9077 | 0.75 / 1 / 1 | 0.875 | 28.2 / 31.1 |  |  |
| embed-embedding-models-1-153fa74ab78c | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 15.5 / 31.8 |  |  |
| embed-embedding-models-1-153fa74ab78c | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 18.8 / 32.1 |  |  |
| embed-embedding-models-1-73219baa5abb | all categories | 300 / 300 | 0.6436 | 0.4818 / 0.7182 / 0.7834 | 0.6081 | 44.5 / 56.9 | 73.09 | 2.742e+04 |
| embed-embedding-models-1-73219baa5abb | scifact-test | 300 / 300 | 0.6436 | 0.4818 / 0.7182 / 0.7834 | 0.6081 | 44.5 / 56.9 |  |  |
| embed-embedding-models-1-d50089eb8d07 | all categories | 284 / 284 | 0.6325 | 0.4488 / 0.6815 / 0.7678 | 0.6169 | 20.1 / 23.8 | 99.72 | 1.244e+04 |
| embed-embedding-models-1-d50089eb8d07 | legal-summarization-test | 284 / 284 | 0.6325 | 0.4488 / 0.6815 / 0.7678 | 0.6169 | 20.1 / 23.8 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-153fa74ab78c | none | 0 | 0 | 194 | changed / changed | 0.116 | bge-m3-f16 |
| embed-embedding-models-1-73219baa5abb | none | 0 | 0 | 10127 | changed / changed | 0.06156 | bge-m3-f16 |
| embed-embedding-models-1-d50089eb8d07 | none | 0 | 0 | 6496 | changed / changed | 0.1683 | bge-m3-f16 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-bge-m3-original | raider-windows | windows-11-native | llama.cpp | bge-m3 | succeeded |
| llama.cpp-bge-m3-scifact | raider-windows | windows-11-native | llama.cpp | bge-m3 | succeeded |
| llama.cpp-bge-m3-legal | raider-windows | windows-11-native | llama.cpp | bge-m3 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | bge-m3 | hard-negative | 12 | 0 | 12/12 | unavailable | 0.02879 | unavailable | `153fa74ab78c` |
| llama.cpp | bge-m3 | legal-summarization-test | 852 | 0 | 435/852 | unavailable | 0.02014 | unavailable | `d50089eb8d07` |
| llama.cpp | bge-m3 | lexical | 12 | 0 | 12/12 | unavailable | 0.01583 | unavailable | `153fa74ab78c` |
| llama.cpp | bge-m3 | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.01625 | unavailable | `153fa74ab78c` |
| llama.cpp | bge-m3 | negation | 12 | 0 | 9/12 | unavailable | 0.02824 | unavailable | `153fa74ab78c` |
| llama.cpp | bge-m3 | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.01546 | unavailable | `153fa74ab78c` |
| llama.cpp | bge-m3 | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01881 | unavailable | `153fa74ab78c` |
| llama.cpp | bge-m3 | scifact-test | 900 | 0 | 459/900 | unavailable | 0.04451 | unavailable | `73219baa5abb` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261215T122611Z-22efa248-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
