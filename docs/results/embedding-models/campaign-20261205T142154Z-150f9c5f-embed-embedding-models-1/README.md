# embedding-models results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `embedding-models-ollama-models`. Experiment run: `embed-embedding-models-1`. Measured code: `4b66d4a90cf6b6b16a2d64dc416c2bd57eeaa80b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](embedding-models-summary.json)

## Embedding retrieval measurements

Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is the reciprocal rank of the first relevant passage, zero beyond rank 10.

Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client wall time and exclude ranking and scoring. Warmups stay in the raw records only. Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.

| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| embed-embedding-models-1-04b69b7dcd42 | all categories | 284 / 284 | 0.6517 | 0.4679 / 0.6955 / 0.7993 | 0.6283 | 28.8 / 40 | 146.9 | 1.523e+04 |
| embed-embedding-models-1-04b69b7dcd42 | legal-summarization-test | 284 / 284 | 0.6517 | 0.4679 / 0.6955 / 0.7993 | 0.6283 | 28.8 / 40 |  |  |
| embed-embedding-models-1-08c0ab7d883c | all categories | 284 / 284 | 0.6118 | 0.4401 / 0.6489 / 0.7536 | 0.5963 | 32.1 / 44.2 | 119.4 | 1.113e+04 |
| embed-embedding-models-1-08c0ab7d883c | legal-summarization-test | 284 / 284 | 0.6118 | 0.4401 / 0.6489 / 0.7536 | 0.5963 | 32.1 / 44.2 |  |  |
| embed-embedding-models-1-0c9069efb513 | all categories | 24 / 24 | 0.9776 | 0.8611 / 1 / 1 | 0.9722 | 25.6 / 36.4 | 85.44 | 3722 |
| embed-embedding-models-1-0c9069efb513 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 27.8 / 31.4 |  |  |
| embed-embedding-models-1-0c9069efb513 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 26.9 / 34.6 |  |  |
| embed-embedding-models-1-0c9069efb513 | multi-relevant | 4 / 4 | 0.9908 | 0.4167 / 1 / 1 | 1 | 27.3 / 33.8 |  |  |
| embed-embedding-models-1-0c9069efb513 | negation | 4 / 4 | 0.875 | 0.75 / 1 / 1 | 0.8333 | 17 / 38.4 |  |  |
| embed-embedding-models-1-0c9069efb513 | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 22.6 / 31.8 |  |  |
| embed-embedding-models-1-0c9069efb513 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 17.5 / 36.5 |  |  |
| embed-embedding-models-1-184915f38855 | all categories | 300 / 300 | 0.7855 | 0.6238 / 0.8516 / 0.9206 | 0.7466 | 41.3 / 50.7 | 12.3 | 4052 |
| embed-embedding-models-1-184915f38855 | scifact-test | 300 / 300 | 0.7855 | 0.6238 / 0.8516 / 0.9206 | 0.7466 | 41.3 / 50.7 |  |  |
| embed-embedding-models-1-190db6647eaf | all categories | 300 / 300 | 0.7763 | 0.6222 / 0.8379 / 0.9087 | 0.7392 | 75.8 / 88.6 | 64.11 | 2.074e+04 |
| embed-embedding-models-1-190db6647eaf | scifact-test | 300 / 300 | 0.7763 | 0.6222 / 0.8379 / 0.9087 | 0.7392 | 75.8 / 88.6 |  |  |
| embed-embedding-models-1-1aa7b3661eb8 | all categories | 24 / 24 | 0.9378 | 0.7778 / 1 / 1 | 0.9201 | 12.9 / 32.5 | 128.8 | 4711 |
| embed-embedding-models-1-1aa7b3661eb8 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 18.4 / 31.6 |  |  |
| embed-embedding-models-1-1aa7b3661eb8 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 13.6 / 33.8 |  |  |
| embed-embedding-models-1-1aa7b3661eb8 | multi-relevant | 4 / 4 | 0.9867 | 0.4167 / 1 / 1 | 1 | 11.5 / 33.1 |  |  |
| embed-embedding-models-1-1aa7b3661eb8 | negation | 4 / 4 | 0.7654 | 0.5 / 1 / 1 | 0.6875 | 19.9 / 34.1 |  |  |
| embed-embedding-models-1-1aa7b3661eb8 | numeric-detail | 4 / 4 | 0.875 | 0.75 / 1 / 1 | 0.8333 | 11.3 / 31.6 |  |  |
| embed-embedding-models-1-1aa7b3661eb8 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 12.3 / 32.2 |  |  |
| embed-embedding-models-1-202c4f3470b4 | all categories | 300 / 300 | 0.7848 | 0.6141 / 0.8755 / 0.925 | 0.7433 | 32.8 / 43.7 | 20.8 | 6850 |
| embed-embedding-models-1-202c4f3470b4 | scifact-test | 300 / 300 | 0.7848 | 0.6141 / 0.8755 / 0.925 | 0.7433 | 32.8 / 43.7 |  |  |
| embed-embedding-models-1-2adffa1143b1 | all categories | 300 / 300 | 0.6735 | 0.5242 / 0.7302 / 0.8022 | 0.6376 | 34.7 / 49.3 | 142.8 | 2.663e+04 |
| embed-embedding-models-1-2adffa1143b1 | scifact-test | 300 / 300 | 0.6735 | 0.5242 / 0.7302 / 0.8022 | 0.6376 | 34.7 / 49.3 |  |  |
| embed-embedding-models-1-307e5002bd0c | all categories | 284 / 284 | 0.6622 | 0.4898 / 0.7179 / 0.7857 | 0.6416 | 32.4 / 44.7 | 39.31 | 4376 |
| embed-embedding-models-1-307e5002bd0c | legal-summarization-test | 284 / 284 | 0.6622 | 0.4898 / 0.7179 / 0.7857 | 0.6416 | 32.4 / 44.7 |  |  |
| embed-embedding-models-1-3b2d22102f80 | all categories | 300 / 300 | 0.7015 | 0.5515 / 0.7683 / 0.8362 | 0.6659 | 37.4 / 49.9 | 110.5 | 2.511e+04 |
| embed-embedding-models-1-3b2d22102f80 | scifact-test | 300 / 300 | 0.7015 | 0.5515 / 0.7683 / 0.8362 | 0.6659 | 37.4 / 49.9 |  |  |
| embed-embedding-models-1-45e880e2adfa | all categories | 24 / 24 | 0.972 | 0.8611 / 1 / 1 | 0.9688 | 16.1 / 37.5 | 101.2 | 4407 |
| embed-embedding-models-1-45e880e2adfa | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 22 / 41.6 |  |  |
| embed-embedding-models-1-45e880e2adfa | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.8 / 38.1 |  |  |
| embed-embedding-models-1-45e880e2adfa | multi-relevant | 4 / 4 | 0.9746 | 0.4167 / 1 / 1 | 1 | 21.8 / 32.6 |  |  |
| embed-embedding-models-1-45e880e2adfa | negation | 4 / 4 | 0.8577 | 0.75 / 1 / 1 | 0.8125 | 15.4 / 33.9 |  |  |
| embed-embedding-models-1-45e880e2adfa | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 16.1 / 28.2 |  |  |
| embed-embedding-models-1-45e880e2adfa | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 16 / 32.8 |  |  |
| embed-embedding-models-1-47ab5043d97a | all categories | 284 / 284 | 0.6853 | 0.4975 / 0.735 / 0.8153 | 0.669 | 34.5 / 45 | 86.98 | 1.02e+04 |
| embed-embedding-models-1-47ab5043d97a | legal-summarization-test | 284 / 284 | 0.6853 | 0.4975 / 0.735 / 0.8153 | 0.669 | 34.5 / 45 |  |  |
| embed-embedding-models-1-49f71a9745da | all categories | 24 / 24 | 0.9704 | 0.8611 / 0.9861 / 1 | 0.9688 | 24.5 / 36.8 | 94.03 | 3820 |
| embed-embedding-models-1-49f71a9745da | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 23.9 / 34.2 |  |  |
| embed-embedding-models-1-49f71a9745da | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 15.3 / 37.8 |  |  |
| embed-embedding-models-1-49f71a9745da | multi-relevant | 4 / 4 | 0.9647 | 0.4167 / 0.9167 / 1 | 1 | 27.3 / 34.9 |  |  |
| embed-embedding-models-1-49f71a9745da | negation | 4 / 4 | 0.8577 | 0.75 / 1 / 1 | 0.8125 | 20.6 / 31 |  |  |
| embed-embedding-models-1-49f71a9745da | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 24.8 / 36.7 |  |  |
| embed-embedding-models-1-49f71a9745da | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 28.3 / 36 |  |  |
| embed-embedding-models-1-4add20d6028c | all categories | 300 / 300 | 0.7091 | 0.5593 / 0.7808 / 0.8351 | 0.6765 | 52.3 / 66.6 | 67.86 | 2.546e+04 |
| embed-embedding-models-1-4add20d6028c | scifact-test | 300 / 300 | 0.7091 | 0.5593 / 0.7808 / 0.8351 | 0.6765 | 52.3 / 66.6 |  |  |
| embed-embedding-models-1-52d24a6df985 | all categories | 300 / 300 | 0.7865 | 0.6276 / 0.8574 / 0.9162 | 0.7504 | 31 / 44.1 | 71.27 | 2.252e+04 |
| embed-embedding-models-1-52d24a6df985 | scifact-test | 300 / 300 | 0.7865 | 0.6276 / 0.8574 / 0.9162 | 0.7504 | 31 / 44.1 |  |  |
| embed-embedding-models-1-5db683d638e1 | all categories | 24 / 24 | 0.9717 | 0.8611 / 1 / 1 | 0.9667 | 13.1 / 31.1 | 136.3 | 5783 |
| embed-embedding-models-1-5db683d638e1 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 13.8 / 32.9 |  |  |
| embed-embedding-models-1-5db683d638e1 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 26.4 / 29.4 |  |  |
| embed-embedding-models-1-5db683d638e1 | multi-relevant | 4 / 4 | 0.9838 | 0.4167 / 1 / 1 | 1 | 18.5 / 30.6 |  |  |
| embed-embedding-models-1-5db683d638e1 | negation | 4 / 4 | 0.8467 | 0.75 / 1 / 1 | 0.8 | 13 / 28.7 |  |  |
| embed-embedding-models-1-5db683d638e1 | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 13 / 29.6 |  |  |
| embed-embedding-models-1-5db683d638e1 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 10.8 / 30.8 |  |  |
| embed-embedding-models-1-60a7590d08be | all categories | 284 / 284 | 0.6313 | 0.4453 / 0.6815 / 0.7678 | 0.6152 | 32.1 / 38.8 | 58.43 | 7292 |
| embed-embedding-models-1-60a7590d08be | legal-summarization-test | 284 / 284 | 0.6313 | 0.4453 / 0.6815 / 0.7678 | 0.6152 | 32.1 / 38.8 |  |  |
| embed-embedding-models-1-60eec540309f | all categories | 284 / 284 | 0.7212 | 0.5457 / 0.7557 / 0.8498 | 0.7046 | 30.7 / 41.9 | 118.6 | 1.378e+04 |
| embed-embedding-models-1-60eec540309f | legal-summarization-test | 284 / 284 | 0.7212 | 0.5457 / 0.7557 / 0.8498 | 0.7046 | 30.7 / 41.9 |  |  |
| embed-embedding-models-1-6e07a81f5d74 | all categories | 300 / 300 | 0.6435 | 0.4818 / 0.7232 / 0.7834 | 0.6082 | 52.7 / 68.5 | 68.04 | 2.553e+04 |
| embed-embedding-models-1-6e07a81f5d74 | scifact-test | 300 / 300 | 0.6435 | 0.4818 / 0.7232 / 0.7834 | 0.6082 | 52.7 / 68.5 |  |  |
| embed-embedding-models-1-906d42008477 | all categories | 300 / 300 | 0.7497 | 0.6172 / 0.7941 / 0.8659 | 0.719 | 33.6 / 44.6 | 98.77 | 3.301e+04 |
| embed-embedding-models-1-906d42008477 | scifact-test | 300 / 300 | 0.7497 | 0.6172 / 0.7941 / 0.8659 | 0.719 | 33.6 / 44.6 |  |  |
| embed-embedding-models-1-940b5782c370 | all categories | 24 / 24 | 0.9768 | 0.8611 / 1 / 1 | 0.9792 | 29 / 36 | 160.8 | 7174 |
| embed-embedding-models-1-940b5782c370 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 29.7 / 37.2 |  |  |
| embed-embedding-models-1-940b5782c370 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 29.6 / 36.4 |  |  |
| embed-embedding-models-1-940b5782c370 | multi-relevant | 4 / 4 | 0.953 | 0.4167 / 1 / 1 | 1 | 29.3 / 34.1 |  |  |
| embed-embedding-models-1-940b5782c370 | negation | 4 / 4 | 0.9077 | 0.75 / 1 / 1 | 0.875 | 29.2 / 34.8 |  |  |
| embed-embedding-models-1-940b5782c370 | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 19.7 / 34.6 |  |  |
| embed-embedding-models-1-940b5782c370 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 27.8 / 32.8 |  |  |
| embed-embedding-models-1-966ee337afb6 | all categories | 284 / 284 | 0.6214 | 0.4635 / 0.6564 / 0.7371 | 0.6091 | 35.9 / 51.7 | 75.8 | 8888 |
| embed-embedding-models-1-966ee337afb6 | legal-summarization-test | 284 / 284 | 0.6214 | 0.4635 / 0.6564 / 0.7371 | 0.6091 | 35.9 / 51.7 |  |  |
| embed-embedding-models-1-a92e620e7775 | all categories | 24 / 24 | 0.9794 | 0.8611 / 1 / 1 | 0.9792 | 25.4 / 30.6 | 116.4 | 4560 |
| embed-embedding-models-1-a92e620e7775 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 19.4 / 29.2 |  |  |
| embed-embedding-models-1-a92e620e7775 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 13.8 / 32.2 |  |  |
| embed-embedding-models-1-a92e620e7775 | multi-relevant | 4 / 4 | 0.9687 | 0.4167 / 1 / 1 | 1 | 28.3 / 29.2 |  |  |
| embed-embedding-models-1-a92e620e7775 | negation | 4 / 4 | 0.9077 | 0.75 / 1 / 1 | 0.875 | 27.1 / 32.3 |  |  |
| embed-embedding-models-1-a92e620e7775 | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 26.5 / 29.9 |  |  |
| embed-embedding-models-1-a92e620e7775 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 13.8 / 28.4 |  |  |
| embed-embedding-models-1-addb7bd92165 | all categories | 24 / 24 | 0.9598 | 0.8194 / 1 / 1 | 0.9514 | 39.3 / 55.8 | 38.06 | 1428 |
| embed-embedding-models-1-addb7bd92165 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 32 / 56.4 |  |  |
| embed-embedding-models-1-addb7bd92165 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 32.2 / 55.4 |  |  |
| embed-embedding-models-1-addb7bd92165 | multi-relevant | 4 / 4 | 0.9763 | 0.4167 / 1 / 1 | 1 | 43.4 / 54.7 |  |  |
| embed-embedding-models-1-addb7bd92165 | negation | 4 / 4 | 0.7827 | 0.5 / 1 / 1 | 0.7083 | 39.1 / 55.6 |  |  |
| embed-embedding-models-1-addb7bd92165 | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 34.5 / 54.3 |  |  |
| embed-embedding-models-1-addb7bd92165 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 36.3 / 53.1 |  |  |
| embed-embedding-models-1-af1d46262aaf | all categories | 300 / 300 | 0.6974 | 0.5276 / 0.7788 / 0.8343 | 0.6581 | 49.8 / 63.2 | 64.74 | 2.132e+04 |
| embed-embedding-models-1-af1d46262aaf | scifact-test | 300 / 300 | 0.6974 | 0.5276 / 0.7788 / 0.8343 | 0.6581 | 49.8 / 63.2 |  |  |
| embed-embedding-models-1-bb961a212401 | all categories | 24 / 24 | 0.9798 | 0.8611 / 1 / 1 | 0.9792 | 21.2 / 36 | 94.1 | 3823 |
| embed-embedding-models-1-bb961a212401 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 25.6 / 34.5 |  |  |
| embed-embedding-models-1-bb961a212401 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 13.8 / 32.2 |  |  |
| embed-embedding-models-1-bb961a212401 | multi-relevant | 4 / 4 | 0.9712 | 0.4167 / 1 / 1 | 1 | 27.1 / 35.4 |  |  |
| embed-embedding-models-1-bb961a212401 | negation | 4 / 4 | 0.9077 | 0.75 / 1 / 1 | 0.875 | 13.9 / 32.5 |  |  |
| embed-embedding-models-1-bb961a212401 | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 26 / 35.1 |  |  |
| embed-embedding-models-1-bb961a212401 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 12.3 / 37.8 |  |  |
| embed-embedding-models-1-bcd2a5716851 | all categories | 24 / 24 | 0.9553 | 0.8194 / 1 / 1 | 0.9458 | 16.3 / 37.8 | 92.9 | 3486 |
| embed-embedding-models-1-bcd2a5716851 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 16.7 / 29.4 |  |  |
| embed-embedding-models-1-bcd2a5716851 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 17.3 / 41.7 |  |  |
| embed-embedding-models-1-bcd2a5716851 | multi-relevant | 4 / 4 | 0.9775 | 0.4167 / 1 / 1 | 1 | 29.6 / 35.2 |  |  |
| embed-embedding-models-1-bcd2a5716851 | negation | 4 / 4 | 0.8467 | 0.75 / 1 / 1 | 0.8 | 21 / 37.1 |  |  |
| embed-embedding-models-1-bcd2a5716851 | numeric-detail | 4 / 4 | 0.9077 | 0.75 / 1 / 1 | 0.875 | 14.5 / 30.2 |  |  |
| embed-embedding-models-1-bcd2a5716851 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 14.6 / 31.8 |  |  |
| embed-embedding-models-1-c143880b6771 | all categories | 284 / 284 | 0.7106 | 0.5251 / 0.7698 / 0.833 | 0.6935 | 23.1 / 36.7 | 95.18 | 1.083e+04 |
| embed-embedding-models-1-c143880b6771 | legal-summarization-test | 284 / 284 | 0.7106 | 0.5251 / 0.7698 / 0.833 | 0.6935 | 23.1 / 36.7 |  |  |
| embed-embedding-models-1-c53bc9bc73f6 | all categories | 300 / 300 | 0.7092 | 0.5643 / 0.7759 / 0.8436 | 0.6745 | 28.7 / 41.4 | 94.6 | 2.925e+04 |
| embed-embedding-models-1-c53bc9bc73f6 | scifact-test | 300 / 300 | 0.7092 | 0.5643 / 0.7759 / 0.8436 | 0.6745 | 28.7 / 41.4 |  |  |
| embed-embedding-models-1-cc20a782e40f | all categories | 284 / 284 | 0.6244 | 0.4492 / 0.6667 / 0.7706 | 0.6043 | 34.8 / 42.1 | 115.9 | 1.307e+04 |
| embed-embedding-models-1-cc20a782e40f | legal-summarization-test | 284 / 284 | 0.6244 | 0.4492 / 0.6667 / 0.7706 | 0.6043 | 34.8 / 42.1 |  |  |
| embed-embedding-models-1-d0d2a690f996 | all categories | 24 / 24 | 0.9616 | 0.8194 / 1 / 1 | 0.9514 | 24.1 / 46.3 | 57.93 | 2173 |
| embed-embedding-models-1-d0d2a690f996 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 32.4 / 46.6 |  |  |
| embed-embedding-models-1-d0d2a690f996 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 22.5 / 45.5 |  |  |
| embed-embedding-models-1-d0d2a690f996 | multi-relevant | 4 / 4 | 0.9867 | 0.4167 / 1 / 1 | 1 | 23.6 / 46.9 |  |  |
| embed-embedding-models-1-d0d2a690f996 | negation | 4 / 4 | 0.7827 | 0.5 / 1 / 1 | 0.7083 | 21.9 / 38.9 |  |  |
| embed-embedding-models-1-d0d2a690f996 | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 39.8 / 47 |  |  |
| embed-embedding-models-1-d0d2a690f996 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 33.1 / 43.9 |  |  |
| embed-embedding-models-1-db7cf8f51412 | all categories | 284 / 284 | 0.6614 | 0.4844 / 0.6929 / 0.8024 | 0.6433 | 32.7 / 38.8 | 86.88 | 1.084e+04 |
| embed-embedding-models-1-db7cf8f51412 | legal-summarization-test | 284 / 284 | 0.6614 | 0.4844 / 0.6929 / 0.8024 | 0.6433 | 32.7 / 38.8 |  |  |
| embed-embedding-models-1-dbbbf9f972df | all categories | 24 / 24 | 0.9539 | 0.8194 / 1 / 1 | 0.9458 | 13.5 / 34.3 | 142.8 | 5599 |
| embed-embedding-models-1-dbbbf9f972df | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 21.4 / 35.2 |  |  |
| embed-embedding-models-1-dbbbf9f972df | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 11.3 / 23.7 |  |  |
| embed-embedding-models-1-dbbbf9f972df | multi-relevant | 4 / 4 | 0.9687 | 0.4167 / 1 / 1 | 1 | 20.7 / 32.3 |  |  |
| embed-embedding-models-1-dbbbf9f972df | negation | 4 / 4 | 0.7544 | 0.5 / 1 / 1 | 0.675 | 26.2 / 31.9 |  |  |
| embed-embedding-models-1-dbbbf9f972df | numeric-detail | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 25.2 / 32 |  |  |
| embed-embedding-models-1-dbbbf9f972df | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 13.1 / 35.1 |  |  |
| embed-embedding-models-1-e19ed37fb7f6 | all categories | 300 / 300 | 0.7592 | 0.5993 / 0.8391 / 0.8917 | 0.7219 | 30.1 / 42.7 | 98.38 | 3.011e+04 |
| embed-embedding-models-1-e19ed37fb7f6 | scifact-test | 300 / 300 | 0.7592 | 0.5993 / 0.8391 / 0.8917 | 0.7219 | 30.1 / 42.7 |  |  |
| embed-embedding-models-1-e3a38bc91915 | all categories | 284 / 284 | 0.7052 | 0.5136 / 0.7575 / 0.8322 | 0.6854 | 40.2 / 51.3 | 25.07 | 2790 |
| embed-embedding-models-1-e3a38bc91915 | legal-summarization-test | 284 / 284 | 0.7052 | 0.5136 / 0.7575 / 0.8322 | 0.6854 | 40.2 / 51.3 |  |  |
| embed-embedding-models-1-e44f8a0eb004 | all categories | 300 / 300 | 0.866 | 0.7466 / 0.9011 / 0.9509 | 0.8434 | 34.1 / 48 | 65.63 | 2.074e+04 |
| embed-embedding-models-1-e44f8a0eb004 | scifact-test | 300 / 300 | 0.866 | 0.7466 / 0.9011 / 0.9509 | 0.8434 | 34.1 / 48 |  |  |
| embed-embedding-models-1-e5a08a64da97 | all categories | 24 / 24 | 0.9232 | 0.7778 / 0.9167 / 1 | 0.9087 | 27 / 33.9 | 142.3 | 5316 |
| embed-embedding-models-1-e5a08a64da97 | hard-negative | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 25.3 / 32.3 |  |  |
| embed-embedding-models-1-e5a08a64da97 | lexical | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 25.6 / 32.4 |  |  |
| embed-embedding-models-1-e5a08a64da97 | multi-relevant | 4 / 4 | 0.9593 | 0.4167 / 1 / 1 | 1 | 21.1 / 32.3 |  |  |
| embed-embedding-models-1-e5a08a64da97 | negation | 4 / 4 | 0.7468 | 0.5 / 0.75 / 1 | 0.6667 | 29 / 33.4 |  |  |
| embed-embedding-models-1-e5a08a64da97 | numeric-detail | 4 / 4 | 0.8333 | 0.75 / 0.75 / 1 | 0.7857 | 21.4 / 32.9 |  |  |
| embed-embedding-models-1-e5a08a64da97 | paraphrase | 4 / 4 | 1 | 1 / 1 / 1 | 1 | 21.6 / 36.1 |  |  |
| embed-embedding-models-1-eca1f028cc14 | all categories | 284 / 284 | 0.6183 | 0.4369 / 0.6607 / 0.7654 | 0.5962 | 32.9 / 41.2 | 115.2 | 1.27e+04 |
| embed-embedding-models-1-eca1f028cc14 | legal-summarization-test | 284 / 284 | 0.6183 | 0.4369 / 0.6607 / 0.7654 | 0.5962 | 32.9 / 41.2 |  |  |
| embed-embedding-models-1-f355f24c6cca | all categories | 284 / 284 | 0.6205 | 0.4511 / 0.6487 / 0.7525 | 0.6066 | 32.8 / 39.7 | 83.48 | 9291 |
| embed-embedding-models-1-f355f24c6cca | legal-summarization-test | 284 / 284 | 0.6205 | 0.4511 / 0.6487 / 0.7525 | 0.6066 | 32.8 / 39.7 |  |  |

Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe adds text after and before the longest input: `changed` means the server read it, `refused` means it rejects longer input with an error. A server that returns the same vector fails the job before any measurement.

| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |
|---|---:|---:|---:|---:|---|---:|---|
| embed-embedding-models-1-04b69b7dcd42 | 1536 | 34 | 0 | 1553 | changed / changed | 0.05448 | nomic-embed-text-v2-moe-q8 |
| embed-embedding-models-1-08c0ab7d883c | 1536 | 34 | 0 | 1546 | changed / changed | 0.04467 | lfm2.5-embedding-350m-q8 |
| embed-embedding-models-1-0c9069efb513 | none | 0 | 0 | 214 | changed / changed | 2.251 | embeddinggemma-2-q8 |
| embed-embedding-models-1-184915f38855 | none | 0 | 0 | 10127 | changed / changed | 0.3539 | qwen3-embedding-8b-q8 |
| embed-embedding-models-1-190db6647eaf | none | 0 | 0 | 10136 | changed / changed | 0.07035 | llama-nemotron-embed-1b-v2-q8 |
| embed-embedding-models-1-1aa7b3661eb8 | none | 0 | 0 | 194 | changed / changed | 3.027 | granite-embedding-311m-multilingual-r2-q8 |
| embed-embedding-models-1-202c4f3470b4 | none | 0 | 0 | 10127 | changed / changed | 0.2451 | qwen3-embedding-4b-q8 |
| embed-embedding-models-1-2adffa1143b1 | 732 | 4959 | 0 | 749 | changed / changed | 0.0227 | nomic-embed-text-v2-moe-q8 |
| embed-embedding-models-1-307e5002bd0c | none | 0 | 0 | 6496 | changed / changed | 0.3071 | qwen3-embedding-4b-q8 |
| embed-embedding-models-1-3b2d22102f80 | 1118 | 3910 | 0 | 1128 | changed / changed | 0.02895 | lfm2.5-embedding-350m-q8 |
| embed-embedding-models-1-45e880e2adfa | none | 0 | 0 | 214 | changed / changed | 2.976 | embeddinggemma:300m-qat-q8_0 |
| embed-embedding-models-1-47ab5043d97a | none | 0 | 0 | 6516 | changed / changed | 0.07747 | embeddinggemma:300m-qat-q8_0 |
| embed-embedding-models-1-49f71a9745da | none | 0 | 0 | 194 | changed / changed | 3.241 | snowflake-arctic-embed2:latest |
| embed-embedding-models-1-4add20d6028c | none | 0 | 0 | 10127 | changed / changed | 4.597 | snowflake-arctic-embed2:latest |
| embed-embedding-models-1-52d24a6df985 | none | 0 | 0 | 10147 | refused / refused | 0.1141 | embeddinggemma:300m-qat-q8_0 |
| embed-embedding-models-1-5db683d638e1 | none | 0 | 0 | 232 | changed / changed | 2.934 | voyage-4-nano-q8 |
| embed-embedding-models-1-60a7590d08be | none | 0 | 0 | 6496 | changed / changed | 3.296 | bge-m3:latest |
| embed-embedding-models-1-60eec540309f | none | 0 | 0 | 6534 | changed / changed | 0.09459 | voyage-4-nano-q8 |
| embed-embedding-models-1-6e07a81f5d74 | none | 0 | 0 | 10127 | changed / changed | 0.08424 | bge-m3:latest |
| embed-embedding-models-1-906d42008477 | none | 0 | 0 | 10165 | changed / changed | 0.05164 | voyage-4-nano-q8 |
| embed-embedding-models-1-940b5782c370 | none | 0 | 0 | 211 | changed / changed | 3.207 | nomic-embed-text-v2-moe-q8 |
| embed-embedding-models-1-966ee337afb6 | none | 0 | 0 | 6516 | changed / changed | 0.1288 | embeddinggemma-2-q8 |
| embed-embedding-models-1-a92e620e7775 | none | 0 | 0 | 203 | changed / changed | 3.211 | llama-nemotron-embed-1b-v2-q8 |
| embed-embedding-models-1-addb7bd92165 | none | 0 | 0 | 194 | changed / changed | 4.534 | qwen3-embedding-8b-q8 |
| embed-embedding-models-1-af1d46262aaf | none | 0 | 0 | 10127 | changed / changed | 0.06274 | qwen3-embedding-0.6b-q8 |
| embed-embedding-models-1-bb961a212401 | none | 0 | 0 | 194 | changed / changed | 3.224 | bge-m3:latest |
| embed-embedding-models-1-bcd2a5716851 | none | 0 | 0 | 194 | changed / changed | 2.984 | qwen3-embedding-0.6b-q8 |
| embed-embedding-models-1-c143880b6771 | none | 0 | 0 | 6505 | changed / changed | 0.2374 | llama-nemotron-embed-1b-v2-q8 |
| embed-embedding-models-1-c53bc9bc73f6 | none | 0 | 0 | 10127 | changed / changed | 0.07809 | granite-embedding-311m-multilingual-r2-q8 |
| embed-embedding-models-1-cc20a782e40f | none | 0 | 0 | 6496 | changed / changed | 0.07059 | granite-embedding-english-r2-q8 |
| embed-embedding-models-1-d0d2a690f996 | none | 0 | 0 | 194 | changed / changed | 3.749 | qwen3-embedding-4b-q8 |
| embed-embedding-models-1-db7cf8f51412 | none | 0 | 0 | 6496 | changed / changed | 0.1812 | snowflake-arctic-embed2:latest |
| embed-embedding-models-1-dbbbf9f972df | none | 0 | 0 | 204 | changed / changed | 2.709 | lfm2.5-embedding-350m-q8 |
| embed-embedding-models-1-e19ed37fb7f6 | none | 0 | 0 | 10127 | changed / changed | 0.07051 | granite-embedding-english-r2-q8 |
| embed-embedding-models-1-e3a38bc91915 | none | 0 | 0 | 6496 | changed / changed | 0.3856 | qwen3-embedding-8b-q8 |
| embed-embedding-models-1-e44f8a0eb004 | none | 0 | 0 | 10147 | changed / changed | 0.0727 | embeddinggemma-2-q8 |
| embed-embedding-models-1-e5a08a64da97 | none | 0 | 0 | 194 | changed / changed | 2.722 | granite-embedding-english-r2-q8 |
| embed-embedding-models-1-eca1f028cc14 | none | 0 | 0 | 6496 | changed / changed | 0.06168 | granite-embedding-311m-multilingual-r2-q8 |
| embed-embedding-models-1-f355f24c6cca | none | 0 | 0 | 6496 | changed / changed | 0.1561 | qwen3-embedding-0.6b-q8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-bge-m3-original | raider-windows | windows-11-native | ollama | bge-m3 | succeeded |
| ollama-bge-m3-scifact | raider-windows | windows-11-native | ollama | bge-m3 | succeeded |
| ollama-bge-m3-legal | raider-windows | windows-11-native | ollama | bge-m3 | failed |
| ollama-embeddinggemma-2-original | raider-windows | windows-11-native | ollama | embeddinggemma-2 | succeeded |
| ollama-embeddinggemma-2-scifact | raider-windows | windows-11-native | ollama | embeddinggemma-2 | succeeded |
| ollama-embeddinggemma-2-legal | raider-windows | windows-11-native | ollama | embeddinggemma-2 | succeeded |
| ollama-embeddinggemma-300m-original | raider-windows | windows-11-native | ollama | embeddinggemma-300m | succeeded |
| ollama-embeddinggemma-300m-scifact | raider-windows | windows-11-native | ollama | embeddinggemma-300m | succeeded |
| ollama-embeddinggemma-300m-legal | raider-windows | windows-11-native | ollama | embeddinggemma-300m | succeeded |
| ollama-granite-embedding-311m-multilingual-r2-original | raider-windows | windows-11-native | ollama | granite-embedding-311m-multilingual-r2 | succeeded |
| ollama-granite-embedding-311m-multilingual-r2-scifact | raider-windows | windows-11-native | ollama | granite-embedding-311m-multilingual-r2 | succeeded |
| ollama-granite-embedding-311m-multilingual-r2-legal | raider-windows | windows-11-native | ollama | granite-embedding-311m-multilingual-r2 | succeeded |
| ollama-granite-embedding-english-r2-original | raider-windows | windows-11-native | ollama | granite-embedding-english-r2 | succeeded |
| ollama-granite-embedding-english-r2-scifact | raider-windows | windows-11-native | ollama | granite-embedding-english-r2 | succeeded |
| ollama-granite-embedding-english-r2-legal | raider-windows | windows-11-native | ollama | granite-embedding-english-r2 | succeeded |
| ollama-lfm2.5-embedding-350m-original | raider-windows | windows-11-native | ollama | lfm2.5-embedding-350m | succeeded |
| ollama-lfm2.5-embedding-350m-scifact | raider-windows | windows-11-native | ollama | lfm2.5-embedding-350m | succeeded |
| ollama-lfm2.5-embedding-350m-legal | raider-windows | windows-11-native | ollama | lfm2.5-embedding-350m | succeeded |
| ollama-llama-nemotron-embed-1b-v2-original | raider-windows | windows-11-native | ollama | llama-nemotron-embed-1b-v2 | succeeded |
| ollama-llama-nemotron-embed-1b-v2-scifact | raider-windows | windows-11-native | ollama | llama-nemotron-embed-1b-v2 | succeeded |
| ollama-llama-nemotron-embed-1b-v2-legal | raider-windows | windows-11-native | ollama | llama-nemotron-embed-1b-v2 | succeeded |
| ollama-nomic-embed-text-v2-moe-original | raider-windows | windows-11-native | ollama | nomic-embed-text-v2-moe | succeeded |
| ollama-nomic-embed-text-v2-moe-scifact | raider-windows | windows-11-native | ollama | nomic-embed-text-v2-moe | succeeded |
| ollama-nomic-embed-text-v2-moe-legal | raider-windows | windows-11-native | ollama | nomic-embed-text-v2-moe | succeeded |
| ollama-qwen3-embedding-0.6b-original | raider-windows | windows-11-native | ollama | qwen3-embedding-0.6b | succeeded |
| ollama-qwen3-embedding-0.6b-scifact | raider-windows | windows-11-native | ollama | qwen3-embedding-0.6b | succeeded |
| ollama-qwen3-embedding-0.6b-legal | raider-windows | windows-11-native | ollama | qwen3-embedding-0.6b | succeeded |
| ollama-qwen3-embedding-4b-original | raider-windows | windows-11-native | ollama | qwen3-embedding-4b | succeeded |
| ollama-qwen3-embedding-4b-scifact | raider-windows | windows-11-native | ollama | qwen3-embedding-4b | succeeded |
| ollama-qwen3-embedding-4b-legal | raider-windows | windows-11-native | ollama | qwen3-embedding-4b | succeeded |
| ollama-qwen3-embedding-8b-original | raider-windows | windows-11-native | ollama | qwen3-embedding-8b | succeeded |
| ollama-qwen3-embedding-8b-scifact | raider-windows | windows-11-native | ollama | qwen3-embedding-8b | succeeded |
| ollama-qwen3-embedding-8b-legal | raider-windows | windows-11-native | ollama | qwen3-embedding-8b | succeeded |
| ollama-snowflake-arctic-embed2-original | raider-windows | windows-11-native | ollama | snowflake-arctic-embed2 | succeeded |
| ollama-snowflake-arctic-embed2-scifact | raider-windows | windows-11-native | ollama | snowflake-arctic-embed2 | succeeded |
| ollama-snowflake-arctic-embed2-legal | raider-windows | windows-11-native | ollama | snowflake-arctic-embed2 | succeeded |
| ollama-voyage-4-nano-original | raider-windows | windows-11-native | ollama | voyage-4-nano | succeeded |
| ollama-voyage-4-nano-scifact | raider-windows | windows-11-native | ollama | voyage-4-nano | succeeded |
| ollama-voyage-4-nano-legal | raider-windows | windows-11-native | ollama | voyage-4-nano | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | bge-m3 | hard-negative | 12 | 0 | 12/12 | unavailable | 0.02556 | unavailable | `bb961a212401` |
| ollama | bge-m3 | legal-summarization-test | 852 | 0 | 432/852 | unavailable | 0.03214 | unavailable | `60a7590d08be` |
| ollama | bge-m3 | lexical | 12 | 0 | 12/12 | unavailable | 0.0138 | unavailable | `bb961a212401` |
| ollama | bge-m3 | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.0271 | unavailable | `bb961a212401` |
| ollama | bge-m3 | negation | 12 | 0 | 9/12 | unavailable | 0.01387 | unavailable | `bb961a212401` |
| ollama | bge-m3 | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.02602 | unavailable | `bb961a212401` |
| ollama | bge-m3 | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01229 | unavailable | `bb961a212401` |
| ollama | bge-m3 | scifact-test | 900 | 0 | 459/900 | unavailable | 0.05273 | unavailable | `6e07a81f5d74` |
| ollama | embeddinggemma-2 | hard-negative | 12 | 0 | 12/12 | unavailable | 0.02777 | unavailable | `0c9069efb513` |
| ollama | embeddinggemma-2 | legal-summarization-test | 852 | 0 | 444/852 | unavailable | 0.03588 | unavailable | `966ee337afb6` |
| ollama | embeddinggemma-2 | lexical | 12 | 0 | 12/12 | unavailable | 0.02686 | unavailable | `0c9069efb513` |
| ollama | embeddinggemma-2 | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.02729 | unavailable | `0c9069efb513` |
| ollama | embeddinggemma-2 | negation | 12 | 0 | 9/12 | unavailable | 0.01696 | unavailable | `0c9069efb513` |
| ollama | embeddinggemma-2 | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.02264 | unavailable | `0c9069efb513` |
| ollama | embeddinggemma-2 | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01751 | unavailable | `0c9069efb513` |
| ollama | embeddinggemma-2 | scifact-test | 900 | 0 | 708/900 | unavailable | 0.03414 | unavailable | `e44f8a0eb004` |
| ollama | embeddinggemma-300m | hard-negative | 12 | 0 | 12/12 | unavailable | 0.02198 | unavailable | `45e880e2adfa` |
| ollama | embeddinggemma-300m | legal-summarization-test | 852 | 0 | 480/852 | unavailable | 0.03447 | unavailable | `47ab5043d97a` |
| ollama | embeddinggemma-300m | lexical | 12 | 0 | 12/12 | unavailable | 0.01483 | unavailable | `45e880e2adfa` |
| ollama | embeddinggemma-300m | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.02178 | unavailable | `45e880e2adfa` |
| ollama | embeddinggemma-300m | negation | 12 | 0 | 9/12 | unavailable | 0.01542 | unavailable | `45e880e2adfa` |
| ollama | embeddinggemma-300m | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.01614 | unavailable | `45e880e2adfa` |
| ollama | embeddinggemma-300m | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01605 | unavailable | `45e880e2adfa` |
| ollama | embeddinggemma-300m | scifact-test | 900 | 0 | 597/900 | unavailable | 0.03098 | unavailable | `52d24a6df985` |
| ollama | granite-embedding-311m-multilingual-r2 | hard-negative | 12 | 0 | 12/12 | unavailable | 0.01837 | unavailable | `1aa7b3661eb8` |
| ollama | granite-embedding-311m-multilingual-r2 | legal-summarization-test | 852 | 0 | 414/852 | unavailable | 0.03289 | unavailable | `eca1f028cc14` |
| ollama | granite-embedding-311m-multilingual-r2 | lexical | 12 | 0 | 12/12 | unavailable | 0.01363 | unavailable | `1aa7b3661eb8` |
| ollama | granite-embedding-311m-multilingual-r2 | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.01146 | unavailable | `1aa7b3661eb8` |
| ollama | granite-embedding-311m-multilingual-r2 | negation | 12 | 0 | 6/12 | unavailable | 0.01994 | unavailable | `1aa7b3661eb8` |
| ollama | granite-embedding-311m-multilingual-r2 | numeric-detail | 12 | 0 | 9/12 | unavailable | 0.01129 | unavailable | `1aa7b3661eb8` |
| ollama | granite-embedding-311m-multilingual-r2 | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01234 | unavailable | `1aa7b3661eb8` |
| ollama | granite-embedding-311m-multilingual-r2 | scifact-test | 900 | 0 | 537/900 | unavailable | 0.02873 | unavailable | `c53bc9bc73f6` |
| ollama | granite-embedding-english-r2 | hard-negative | 12 | 0 | 12/12 | unavailable | 0.02528 | unavailable | `e5a08a64da97` |
| ollama | granite-embedding-english-r2 | legal-summarization-test | 852 | 0 | 426/852 | unavailable | 0.03482 | unavailable | `cc20a782e40f` |
| ollama | granite-embedding-english-r2 | lexical | 12 | 0 | 12/12 | unavailable | 0.0256 | unavailable | `e5a08a64da97` |
| ollama | granite-embedding-english-r2 | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.02107 | unavailable | `e5a08a64da97` |
| ollama | granite-embedding-english-r2 | negation | 12 | 0 | 6/12 | unavailable | 0.02901 | unavailable | `e5a08a64da97` |
| ollama | granite-embedding-english-r2 | numeric-detail | 12 | 0 | 9/12 | unavailable | 0.02135 | unavailable | `e5a08a64da97` |
| ollama | granite-embedding-english-r2 | paraphrase | 12 | 0 | 12/12 | unavailable | 0.02164 | unavailable | `e5a08a64da97` |
| ollama | granite-embedding-english-r2 | scifact-test | 900 | 0 | 567/900 | unavailable | 0.03011 | unavailable | `e19ed37fb7f6` |
| ollama | lfm2.5-embedding-350m | hard-negative | 12 | 0 | 12/12 | unavailable | 0.0214 | unavailable | `dbbbf9f972df` |
| ollama | lfm2.5-embedding-350m | legal-summarization-test | 852 | 0 | 426/852 | unavailable | 0.03205 | unavailable | `08c0ab7d883c` |
| ollama | lfm2.5-embedding-350m | lexical | 12 | 0 | 12/12 | unavailable | 0.01126 | unavailable | `dbbbf9f972df` |
| ollama | lfm2.5-embedding-350m | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.02068 | unavailable | `dbbbf9f972df` |
| ollama | lfm2.5-embedding-350m | negation | 12 | 0 | 6/12 | unavailable | 0.02622 | unavailable | `dbbbf9f972df` |
| ollama | lfm2.5-embedding-350m | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.02524 | unavailable | `dbbbf9f972df` |
| ollama | lfm2.5-embedding-350m | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01308 | unavailable | `dbbbf9f972df` |
| ollama | lfm2.5-embedding-350m | scifact-test | 900 | 0 | 522/900 | unavailable | 0.03738 | unavailable | `3b2d22102f80` |
| ollama | llama-nemotron-embed-1b-v2 | hard-negative | 12 | 0 | 12/12 | unavailable | 0.01939 | unavailable | `a92e620e7775` |
| ollama | llama-nemotron-embed-1b-v2 | legal-summarization-test | 852 | 0 | 501/852 | unavailable | 0.02309 | unavailable | `c143880b6771` |
| ollama | llama-nemotron-embed-1b-v2 | lexical | 12 | 0 | 12/12 | unavailable | 0.01379 | unavailable | `a92e620e7775` |
| ollama | llama-nemotron-embed-1b-v2 | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.0283 | unavailable | `a92e620e7775` |
| ollama | llama-nemotron-embed-1b-v2 | negation | 12 | 0 | 9/12 | unavailable | 0.02714 | unavailable | `a92e620e7775` |
| ollama | llama-nemotron-embed-1b-v2 | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.02652 | unavailable | `a92e620e7775` |
| ollama | llama-nemotron-embed-1b-v2 | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01381 | unavailable | `a92e620e7775` |
| ollama | llama-nemotron-embed-1b-v2 | scifact-test | 900 | 0 | 588/900 | unavailable | 0.07583 | unavailable | `190db6647eaf` |
| ollama | nomic-embed-text-v2-moe | hard-negative | 12 | 0 | 12/12 | unavailable | 0.02967 | unavailable | `940b5782c370` |
| ollama | nomic-embed-text-v2-moe | legal-summarization-test | 852 | 0 | 444/852 | unavailable | 0.02876 | unavailable | `04b69b7dcd42` |
| ollama | nomic-embed-text-v2-moe | lexical | 12 | 0 | 12/12 | unavailable | 0.02962 | unavailable | `940b5782c370` |
| ollama | nomic-embed-text-v2-moe | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.02928 | unavailable | `940b5782c370` |
| ollama | nomic-embed-text-v2-moe | negation | 12 | 0 | 9/12 | unavailable | 0.02924 | unavailable | `940b5782c370` |
| ollama | nomic-embed-text-v2-moe | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.0197 | unavailable | `940b5782c370` |
| ollama | nomic-embed-text-v2-moe | paraphrase | 12 | 0 | 12/12 | unavailable | 0.02783 | unavailable | `940b5782c370` |
| ollama | nomic-embed-text-v2-moe | scifact-test | 900 | 0 | 492/900 | unavailable | 0.03473 | unavailable | `2adffa1143b1` |
| ollama | qwen3-embedding-0.6b | hard-negative | 12 | 0 | 12/12 | unavailable | 0.01672 | unavailable | `bcd2a5716851` |
| ollama | qwen3-embedding-0.6b | legal-summarization-test | 852 | 0 | 438/852 | unavailable | 0.03282 | unavailable | `f355f24c6cca` |
| ollama | qwen3-embedding-0.6b | lexical | 12 | 0 | 12/12 | unavailable | 0.01727 | unavailable | `bcd2a5716851` |
| ollama | qwen3-embedding-0.6b | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.02958 | unavailable | `bcd2a5716851` |
| ollama | qwen3-embedding-0.6b | negation | 12 | 0 | 9/12 | unavailable | 0.02098 | unavailable | `bcd2a5716851` |
| ollama | qwen3-embedding-0.6b | numeric-detail | 12 | 0 | 9/12 | unavailable | 0.01447 | unavailable | `bcd2a5716851` |
| ollama | qwen3-embedding-0.6b | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01464 | unavailable | `bcd2a5716851` |
| ollama | qwen3-embedding-0.6b | scifact-test | 900 | 0 | 501/900 | unavailable | 0.04977 | unavailable | `af1d46262aaf` |
| ollama | qwen3-embedding-4b | hard-negative | 12 | 0 | 12/12 | unavailable | 0.03244 | unavailable | `d0d2a690f996` |
| ollama | qwen3-embedding-4b | legal-summarization-test | 852 | 0 | 462/852 | unavailable | 0.03244 | unavailable | `307e5002bd0c` |
| ollama | qwen3-embedding-4b | lexical | 12 | 0 | 12/12 | unavailable | 0.02252 | unavailable | `d0d2a690f996` |
| ollama | qwen3-embedding-4b | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.02359 | unavailable | `d0d2a690f996` |
| ollama | qwen3-embedding-4b | negation | 12 | 0 | 6/12 | unavailable | 0.0219 | unavailable | `d0d2a690f996` |
| ollama | qwen3-embedding-4b | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.03976 | unavailable | `d0d2a690f996` |
| ollama | qwen3-embedding-4b | paraphrase | 12 | 0 | 12/12 | unavailable | 0.03312 | unavailable | `d0d2a690f996` |
| ollama | qwen3-embedding-4b | scifact-test | 900 | 0 | 579/900 | unavailable | 0.03284 | unavailable | `202c4f3470b4` |
| ollama | qwen3-embedding-8b | hard-negative | 12 | 0 | 12/12 | unavailable | 0.03203 | unavailable | `addb7bd92165` |
| ollama | qwen3-embedding-8b | legal-summarization-test | 852 | 0 | 492/852 | unavailable | 0.0402 | unavailable | `e3a38bc91915` |
| ollama | qwen3-embedding-8b | lexical | 12 | 0 | 12/12 | unavailable | 0.03218 | unavailable | `addb7bd92165` |
| ollama | qwen3-embedding-8b | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.04344 | unavailable | `addb7bd92165` |
| ollama | qwen3-embedding-8b | negation | 12 | 0 | 6/12 | unavailable | 0.03905 | unavailable | `addb7bd92165` |
| ollama | qwen3-embedding-8b | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.03448 | unavailable | `addb7bd92165` |
| ollama | qwen3-embedding-8b | paraphrase | 12 | 0 | 12/12 | unavailable | 0.03634 | unavailable | `addb7bd92165` |
| ollama | qwen3-embedding-8b | scifact-test | 900 | 0 | 588/900 | unavailable | 0.04133 | unavailable | `184915f38855` |
| ollama | snowflake-arctic-embed2 | hard-negative | 12 | 0 | 12/12 | unavailable | 0.02389 | unavailable | `49f71a9745da` |
| ollama | snowflake-arctic-embed2 | legal-summarization-test | 852 | 0 | 465/852 | unavailable | 0.03272 | unavailable | `db7cf8f51412` |
| ollama | snowflake-arctic-embed2 | lexical | 12 | 0 | 12/12 | unavailable | 0.01533 | unavailable | `49f71a9745da` |
| ollama | snowflake-arctic-embed2 | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.02728 | unavailable | `49f71a9745da` |
| ollama | snowflake-arctic-embed2 | negation | 12 | 0 | 9/12 | unavailable | 0.02056 | unavailable | `49f71a9745da` |
| ollama | snowflake-arctic-embed2 | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.0248 | unavailable | `49f71a9745da` |
| ollama | snowflake-arctic-embed2 | paraphrase | 12 | 0 | 12/12 | unavailable | 0.02832 | unavailable | `49f71a9745da` |
| ollama | snowflake-arctic-embed2 | scifact-test | 900 | 0 | 531/900 | unavailable | 0.05227 | unavailable | `4add20d6028c` |
| ollama | voyage-4-nano | hard-negative | 12 | 0 | 12/12 | unavailable | 0.01378 | unavailable | `5db683d638e1` |
| ollama | voyage-4-nano | legal-summarization-test | 852 | 0 | 525/852 | unavailable | 0.03074 | unavailable | `60eec540309f` |
| ollama | voyage-4-nano | lexical | 12 | 0 | 12/12 | unavailable | 0.02643 | unavailable | `5db683d638e1` |
| ollama | voyage-4-nano | multi-relevant | 12 | 0 | 12/12 | unavailable | 0.01846 | unavailable | `5db683d638e1` |
| ollama | voyage-4-nano | negation | 12 | 0 | 9/12 | unavailable | 0.01301 | unavailable | `5db683d638e1` |
| ollama | voyage-4-nano | numeric-detail | 12 | 0 | 12/12 | unavailable | 0.01301 | unavailable | `5db683d638e1` |
| ollama | voyage-4-nano | paraphrase | 12 | 0 | 12/12 | unavailable | 0.01078 | unavailable | `5db683d638e1` |
| ollama | voyage-4-nano | scifact-test | 900 | 0 | 582/900 | unavailable | 0.03359 | unavailable | `906d42008477` |

![Request latency](../../../../diagrams/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
