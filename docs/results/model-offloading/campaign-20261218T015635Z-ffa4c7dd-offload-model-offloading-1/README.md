# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-qwen35-122b-moe`. Experiment run: `offload-model-offloading-1`. Measured code: `d1fb06ce39eb9cd82b22f2b906df0bd0b0680c30`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| qwen35-122b-moe-ik_llama.cpp | raider-windows | windows-11-native | ik_llama.cpp | qwen35-122b-moe | succeeded |
| qwen35-122b-moe-koboldcpp | raider-windows | windows-11-native | koboldcpp | qwen35-122b-moe | succeeded |
| qwen35-122b-moe-llama.cpp | raider-windows | windows-11-native | llama.cpp | qwen35-122b-moe | succeeded |
| qwen35-122b-moe-lmstudio | raider-windows | windows-11-native | lmstudio | qwen35-122b-moe | succeeded |
| qwen35-122b-moe-ollama | raider-windows | windows-11-native | ollama | qwen35-122b-moe | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | qwen35-122b-moe | coding | 9 | 0 | 6/9 | unavailable | 30.99 | 12.98 | `46e05e746a90` |
| ik_llama.cpp | qwen35-122b-moe | math | 9 | 0 | 6/9 | unavailable | 25.52 | 12.97 | `46e05e746a90` |
| ik_llama.cpp | qwen35-122b-moe | reasoning | 9 | 0 | 6/9 | unavailable | 30.5 | 13.14 | `46e05e746a90` |
| koboldcpp | qwen35-122b-moe | coding | 9 | 0 | 9/9 | unavailable | 29.09 | 13.19 | `2ca5ded77df1` |
| koboldcpp | qwen35-122b-moe | math | 9 | 0 | 9/9 | unavailable | 1.238 | 5.738 | `2ca5ded77df1` |
| koboldcpp | qwen35-122b-moe | reasoning | 9 | 0 | 6/9 | unavailable | 1.103 | 5.747 | `2ca5ded77df1` |
| llama.cpp | qwen35-122b-moe | coding | 9 | 0 | 6/9 | unavailable | 27.81 | 14.35 | `2a0cdda73a96` |
| llama.cpp | qwen35-122b-moe | math | 9 | 0 | 9/9 | unavailable | 23.18 | 14.19 | `2a0cdda73a96` |
| llama.cpp | qwen35-122b-moe | reasoning | 9 | 0 | 9/9 | unavailable | 27.34 | 14.45 | `2a0cdda73a96` |
| lmstudio | qwen35-122b-moe | coding | 9 | 0 | 9/9 | unavailable | 30.39 | 13.12 | `02b8e8db0a72` |
| lmstudio | qwen35-122b-moe | math | 9 | 0 | 9/9 | unavailable | 25.04 | 13.21 | `02b8e8db0a72` |
| lmstudio | qwen35-122b-moe | reasoning | 9 | 0 | 6/9 | unavailable | 37.41 | 13.11 | `02b8e8db0a72` |
| ollama | qwen35-122b-moe | coding | 9 | 0 | 6/9 | unavailable | 28 | 14.19 | `d1e240148b2f` |
| ollama | qwen35-122b-moe | math | 9 | 0 | 6/9 | unavailable | 22.74 | 14.27 | `d1e240148b2f` |
| ollama | qwen35-122b-moe | reasoning | 9 | 0 | 6/9 | unavailable | 29.85 | 14.46 | `d1e240148b2f` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261218T015635Z-ffa4c7dd-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
