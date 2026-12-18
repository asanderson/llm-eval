# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `matched-offload-windows`. Experiment run: `offload-model-offloading-1`. Measured code: `d1fb06ce39eb9cd82b22f2b906df0bd0b0680c30`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](model-offloading-summary.json)

## Matched offloading performance

Medians exclude warmups and errors. Long-input and sustained-output rows use only samples meeting the token target. A dash indicates an unavailable observation.

| Job | Workload | In group / planned | Prompt tokens | Output tokens | First visible s | Client wall s | Prefill tok/s | Decode tok/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| offload-model-offloading-1-3f9bbd0237b9 | short-input | 3/3 | 59 | 3 | 2.56 | 3.32 | 23.3 | 3.95 |
| offload-model-offloading-1-3f9bbd0237b9 | long-input-4k | 3/3 | 4.37e+03 | 13 | 28.1 | 33.8 | 156 | 2.3 |
| offload-model-offloading-1-3f9bbd0237b9 | long-input-8k | 3/3 | 8.69e+03 | 13 | 54.8 | 61.7 | 159 | 1.89 |
| offload-model-offloading-1-3f9bbd0237b9 | sustained-output | 3/3 | 97 | 758 | 2.7 | 304 | 36 | 2.52 |
| offload-model-offloading-1-3544c0ce4c82 | short-input | 3/3 | 59 | 3 | 2.1 | 2.74 | 28.4 | 4.66 |
| offload-model-offloading-1-3544c0ce4c82 | long-input-4k | 3/3 | 4.37e+03 | 13 | 23.6 | 28.2 | 185 | 2.8 |
| offload-model-offloading-1-3544c0ce4c82 | long-input-8k | 3/3 | 8.69e+03 | 13 | 46.1 | 51.6 | 188 | 2.37 |
| offload-model-offloading-1-3544c0ce4c82 | sustained-output | 3/3 | 97 | 749 | 2.2 | 254 | 45.2 | 2.98 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama33-70b-q4km | raider-windows-20-layers | windows-11-native | llama.cpp | llama33-70b | succeeded |
| llama33-70b-q4km | raider-windows-32-layers | windows-11-native | llama.cpp | llama33-70b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | llama33-70b | long-input-4k | 3 | 0 | unavailable | unavailable | 28.23 | 0.4605 | `3544c0ce4c82` |
| llama.cpp | llama33-70b | long-input-4k | 3 | 0 | unavailable | unavailable | 33.77 | 0.385 | `3f9bbd0237b9` |
| llama.cpp | llama33-70b | long-input-8k | 3 | 0 | unavailable | unavailable | 51.58 | 0.252 | `3544c0ce4c82` |
| llama.cpp | llama33-70b | long-input-8k | 3 | 0 | unavailable | unavailable | 61.69 | 0.2107 | `3f9bbd0237b9` |
| llama.cpp | llama33-70b | short-input | 3 | 0 | unavailable | unavailable | 2.736 | 1.097 | `3544c0ce4c82` |
| llama.cpp | llama33-70b | short-input | 3 | 0 | unavailable | unavailable | 3.319 | 0.904 | `3f9bbd0237b9` |
| llama.cpp | llama33-70b | sustained-output | 3 | 0 | unavailable | unavailable | 253.6 | 2.954 | `3544c0ce4c82` |
| llama.cpp | llama33-70b | sustained-output | 3 | 0 | unavailable | unavailable | 303.9 | 2.494 | `3f9bbd0237b9` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261217T133209Z-7f6c597a-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
