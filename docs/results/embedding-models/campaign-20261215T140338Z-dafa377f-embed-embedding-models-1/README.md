# embedding-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `embedding-step6-ik_llama.cpp-nomic-embed-text-v1.5`. Experiment run: `embed-embedding-models-1`. Measured code: `3f3ef78401bf4b27fdaa3181b815bf7a68455026`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-35dec8df8a85 | all categories | 284 / 284 | 0.6153 | 0.4365 / 0.661 / 0.763 | 0.5943 | 7.64 / 22.2 | 191.9 | 2.288e+04 |
| embed-embedding-models-1-35dec8df8a85 | legal-summarization-test | 284 / 284 | 0.6153 | 0.4365 / 0.661 / 0.763 | 0.5943 | 7.64 / 22.2 |  |  |
| embed-embedding-models-1-58e5f8aadcb9 | all categories | 300 / 300 | 0.7023 | 0.5453 / 0.7698 / 0.8436 | 0.6658 | 23.9 / 28.6 | 150.9 | 5.149e+04 |
| embed-embedding-models-1-58e5f8aadcb9 | scifact-test | 300 / 300 | 0.7023 | 0.5453 / 0.7698 / 0.8436 | 0.6658 | 23.9 / 28.6 |  |  |
| embed-embedding-models-1-f3e240db0437 | all categories | 24 / 24 | 0.9132 | 0.7361 / 1 / 1 | 0.8972 | 15 / 18.9 | 191.3 | 7750 |
| embed-embedding-models-1-f3e240db0437 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.4 / 25.2 |  |  |
| embed-embedding-models-1-f3e240db0437 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 15 / 19.1 |  |  |
| embed-embedding-models-1-f3e240db0437 | multi-relevant | 4 / 4 | 0.9421 | 0.4167 / 1 / 1 | 1 | 14.9 / 22.8 |  |  |
| embed-embedding-models-1-f3e240db0437 | negation | 4 / 4 | 0.8467 | 0.75 / 1 / 1 | 0.8 | 14.9 / 16 |  |  |
| embed-embedding-models-1-f3e240db0437 | numeric-detail | 4 / 4 | 0.7827 | 0.5 / 1 / 1 | 0.7083 | 15.1 / 16 |  |  |
| embed-embedding-models-1-f3e240db0437 | paraphrase | 4 / 4 | 0.9077 | 0.75 / 1 / 1 | 0.875 | 15.1 / 15.7 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-35dec8df8a85 | none | 0 | 0 | 6513 | changed / changed | 0.2385 | nomic-embed-text-v1.5-q8 |
| embed-embedding-models-1-58e5f8aadcb9 | none | 0 | 0 | 10144 | refused / refused | 0.05038 | nomic-embed-text-v1.5-q8 |
| embed-embedding-models-1-f3e240db0437 | none | 0 | 0 | 211 | changed / changed | 0.01851 | nomic-embed-text-v1.5-q8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-nomic-embed-text-v1.5-original | raider-windows | windows-11-native | ik_llama.cpp | nomic-embed-text-v1.5 | succeeded |
| ik_llama.cpp-nomic-embed-text-v1.5-scifact | raider-windows | windows-11-native | ik_llama.cpp | nomic-embed-text-v1.5 | succeeded |
| ik_llama.cpp-nomic-embed-text-v1.5-legal | raider-windows | windows-11-native | ik_llama.cpp | nomic-embed-text-v1.5 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | nomic-embed-text-v1.5 | hard-negative | 12 | 0 | 12/12 | unavailable | 0.01435 | unavailable | `f3e240db0437` |
| ik_llama.cpp | nomic-embed-text-v1.5 | legal-summarization-test | 852 | 0 | 420/852 | unavailable | 0.007635 | unavailable | `35dec8df8a85` |
| ik_llama.cpp | nomic-embed-text-v1.5 | lexical | 12 | 0 | 12/12 | unavailable | 0.01503 | unavailable | `f3e240db0437` |
| ik_llama.cpp | nomic-embed-text-v1.5 | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.01491 | unavailable | `f3e240db0437` |
| ik_llama.cpp | nomic-embed-text-v1.5 | negation | 12 | 0 | 9/12 | unavailable | 0.01487 | unavailable | `f3e240db0437` |
| ik_llama.cpp | nomic-embed-text-v1.5 | numeric-detail | 12 | 0 | 6/12 | unavailable | 0.01509 | unavailable | `f3e240db0437` |
| ik_llama.cpp | nomic-embed-text-v1.5 | paraphrase | 12 | 0 | 9/12 | unavailable | 0.01511 | unavailable | `f3e240db0437` |
| ik_llama.cpp | nomic-embed-text-v1.5 | scifact-test | 900 | 0 | 516/900 | unavailable | 0.0239 | unavailable | `58e5f8aadcb9` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261215T140338Z-dafa377f-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
