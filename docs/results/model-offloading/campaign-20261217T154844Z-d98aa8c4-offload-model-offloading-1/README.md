# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-qwen35-35b-moe`. Experiment run: `offload-model-offloading-1`. Measured code: `d1fb06ce39eb9cd82b22f2b906df0bd0b0680c30`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| qwen35-35b-moe-ik_llama.cpp | raider-windows | windows-11-native | ik_llama.cpp | qwen35-35b-moe | succeeded |
| qwen35-35b-moe-koboldcpp | raider-windows | windows-11-native | koboldcpp | qwen35-35b-moe | succeeded |
| qwen35-35b-moe-llama.cpp | raider-windows | windows-11-native | llama.cpp | qwen35-35b-moe | succeeded |
| qwen35-35b-moe-lmstudio | raider-windows | windows-11-native | lmstudio | qwen35-35b-moe | succeeded |
| qwen35-35b-moe-ollama | raider-windows | windows-11-native | ollama | qwen35-35b-moe | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | qwen35-35b-moe | coding | 9 | 0 | 6/9 | unavailable | 16.07 | 28.49 | `cb8ad6211a56` |
| ik_llama.cpp | qwen35-35b-moe | math | 9 | 0 | 9/9 | unavailable | 11.01 | 28.24 | `cb8ad6211a56` |
| ik_llama.cpp | qwen35-35b-moe | reasoning | 9 | 0 | 9/9 | unavailable | 12.3 | 28.37 | `cb8ad6211a56` |
| koboldcpp | qwen35-35b-moe | coding | 9 | 0 | 9/9 | unavailable | 0.6043 | 11.88 | `3440c611be06` |
| koboldcpp | qwen35-35b-moe | math | 9 | 0 | 9/9 | unavailable | 0.6716 | 9.602 | `3440c611be06` |
| koboldcpp | qwen35-35b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 0.6946 | 9.516 | `3440c611be06` |
| llama.cpp | qwen35-35b-moe | coding | 9 | 0 | 6/9 | unavailable | 13.35 | 31.08 | `0dcc3af0a103` |
| llama.cpp | qwen35-35b-moe | math | 9 | 0 | 9/9 | unavailable | 10.03 | 31.01 | `0dcc3af0a103` |
| llama.cpp | qwen35-35b-moe | reasoning | 9 | 0 | 9/9 | unavailable | 11.2 | 31.15 | `0dcc3af0a103` |
| lmstudio | qwen35-35b-moe | coding | 9 | 0 | 6/9 | unavailable | 8.187 | 49.44 | `dccf5345b081` |
| lmstudio | qwen35-35b-moe | math | 9 | 0 | 9/9 | unavailable | 6.164 | 50.46 | `dccf5345b081` |
| lmstudio | qwen35-35b-moe | reasoning | 9 | 0 | 6/9 | unavailable | 6.11 | 50.14 | `dccf5345b081` |
| ollama | qwen35-35b-moe | coding | 9 | 0 | 9/9 | unavailable | 13.67 | 31.95 | `11dcd9c81ae3` |
| ollama | qwen35-35b-moe | math | 9 | 0 | 9/9 | unavailable | 9.744 | 31.87 | `11dcd9c81ae3` |
| ollama | qwen35-35b-moe | reasoning | 9 | 0 | 6/9 | unavailable | 9.344 | 28.68 | `11dcd9c81ae3` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261217T154844Z-d98aa8c4-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
