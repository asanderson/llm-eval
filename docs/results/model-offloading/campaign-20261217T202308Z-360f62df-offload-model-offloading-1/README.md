# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-qwen4-35b-moe`. Experiment run: `offload-model-offloading-1`. Measured code: `d1fb06ce39eb9cd82b22f2b906df0bd0b0680c30`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| qwen4-35b-moe-ik_llama.cpp | raider-windows | windows-11-native | ik_llama.cpp | qwen4-35b-moe | succeeded |
| qwen4-35b-moe-koboldcpp | raider-windows | windows-11-native | koboldcpp | qwen4-35b-moe | succeeded |
| qwen4-35b-moe-llama.cpp | raider-windows | windows-11-native | llama.cpp | qwen4-35b-moe | succeeded |
| qwen4-35b-moe-lmstudio | raider-windows | windows-11-native | lmstudio | qwen4-35b-moe | succeeded |
| qwen4-35b-moe-ollama | raider-windows | windows-11-native | ollama | qwen4-35b-moe | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | qwen4-35b-moe | coding | 9 | 0 | 6/9 | unavailable | 2.283 | 21.02 | `dfdeaa3101d5` |
| ik_llama.cpp | qwen4-35b-moe | math | 9 | 0 | 9/9 | unavailable | 1.497 | 20.04 | `dfdeaa3101d5` |
| ik_llama.cpp | qwen4-35b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 5.953 | 23.25 | `dfdeaa3101d5` |
| koboldcpp | qwen4-35b-moe | coding | 9 | 0 | 6/9 | unavailable | 2.693 | 23.39 | `d9cdcd4bc318` |
| koboldcpp | qwen4-35b-moe | math | 9 | 0 | 9/9 | unavailable | 1.658 | 18.47 | `d9cdcd4bc318` |
| koboldcpp | qwen4-35b-moe | reasoning | 9 | 0 | 0/9 | unavailable | 4.155 | 23.35 | `d9cdcd4bc318` |
| llama.cpp | qwen4-35b-moe | coding | 9 | 0 | 6/9 | unavailable | 1.068 | 27.16 | `6a93b4c10d38` |
| llama.cpp | qwen4-35b-moe | math | 9 | 0 | 9/9 | unavailable | 1.12 | 26.83 | `6a93b4c10d38` |
| llama.cpp | qwen4-35b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 4.433 | 29.22 | `6a93b4c10d38` |
| lmstudio | qwen4-35b-moe | coding | 9 | 0 | 9/9 | unavailable | 1.126 | 25.76 | `13f18504a3fa` |
| lmstudio | qwen4-35b-moe | math | 9 | 0 | 9/9 | unavailable | 1.16 | 25.81 | `13f18504a3fa` |
| lmstudio | qwen4-35b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 4.906 | 27.03 | `13f18504a3fa` |
| ollama | qwen4-35b-moe | coding | 9 | 0 | 6/9 | unavailable | 1.669 | 30.41 | `f8423907224f` |
| ollama | qwen4-35b-moe | math | 9 | 0 | 9/9 | unavailable | 1.007 | 29.72 | `f8423907224f` |
| ollama | qwen4-35b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 4.111 | 30.44 | `f8423907224f` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261217T202308Z-360f62df-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
