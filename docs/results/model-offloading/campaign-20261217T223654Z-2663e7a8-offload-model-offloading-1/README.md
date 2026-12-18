# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-gpt-oss-120b`. Experiment run: `offload-model-offloading-1`. Measured code: `d1fb06ce39eb9cd82b22f2b906df0bd0b0680c30`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| gpt-oss-120b-ik_llama.cpp | raider-windows | windows-11-native | ik_llama.cpp | gpt-oss-120b | succeeded |
| gpt-oss-120b-koboldcpp | raider-windows | windows-11-native | koboldcpp | gpt-oss-120b | succeeded |
| gpt-oss-120b-llama.cpp | raider-windows | windows-11-native | llama.cpp | gpt-oss-120b | succeeded |
| gpt-oss-120b-lmstudio | raider-windows | windows-11-native | lmstudio | gpt-oss-120b | succeeded |
| gpt-oss-120b-ollama | raider-windows | windows-11-native | ollama | gpt-oss-120b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | gpt-oss-120b | coding | 9 | 0 | 9/9 | unavailable | 4.643 | 21.75 | `b8f51984d0de` |
| ik_llama.cpp | gpt-oss-120b | math | 9 | 0 | 9/9 | unavailable | 2.647 | 21.84 | `b8f51984d0de` |
| ik_llama.cpp | gpt-oss-120b | reasoning | 9 | 0 | 3/9 | unavailable | 4.163 | 22 | `b8f51984d0de` |
| koboldcpp | gpt-oss-120b | coding | 9 | 0 | 6/9 | unavailable | 0.5874 | 3.411 | `6cf98a937665` |
| koboldcpp | gpt-oss-120b | math | 9 | 0 | 6/9 | unavailable | 0.591 | 3.384 | `6cf98a937665` |
| koboldcpp | gpt-oss-120b | reasoning | 9 | 0 | 3/9 | unavailable | 0.607 | 5.091 | `6cf98a937665` |
| llama.cpp | gpt-oss-120b | coding | 9 | 0 | 9/9 | unavailable | 4.049 | 26.89 | `e00339b2b46c` |
| llama.cpp | gpt-oss-120b | math | 9 | 0 | 9/9 | unavailable | 2.069 | 27.07 | `e00339b2b46c` |
| llama.cpp | gpt-oss-120b | reasoning | 9 | 0 | 3/9 | unavailable | 4.009 | 26.48 | `e00339b2b46c` |
| lmstudio | gpt-oss-120b | coding | 9 | 0 | 9/9 | unavailable | 4.531 | 22.05 | `28d96b9a8665` |
| lmstudio | gpt-oss-120b | math | 9 | 0 | 9/9 | unavailable | 2.397 | 21.64 | `28d96b9a8665` |
| lmstudio | gpt-oss-120b | reasoning | 9 | 0 | 3/9 | unavailable | 4.088 | 22.03 | `28d96b9a8665` |
| ollama | gpt-oss-120b | coding | 9 | 0 | 6/9 | unavailable | 3.616 | 27.56 | `24cd3302ecb9` |
| ollama | gpt-oss-120b | math | 9 | 0 | 9/9 | unavailable | 1.928 | 26.98 | `24cd3302ecb9` |
| ollama | gpt-oss-120b | reasoning | 9 | 0 | 3/9 | unavailable | 3.263 | 27.59 | `24cd3302ecb9` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261217T223654Z-2663e7a8-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
