# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-gemma4-31b`. Experiment run: `offload-model-offloading-1`. Measured code: `d1fb06ce39eb9cd82b22f2b906df0bd0b0680c30`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| gemma4-31b-ik_llama.cpp | raider-windows | windows-11-native | ik_llama.cpp | gemma4-31b | succeeded |
| gemma4-31b-koboldcpp | raider-windows | windows-11-native | koboldcpp | gemma4-31b | succeeded |
| gemma4-31b-llama.cpp | raider-windows | windows-11-native | llama.cpp | gemma4-31b | succeeded |
| gemma4-31b-lmstudio | raider-windows | windows-11-native | lmstudio | gemma4-31b | succeeded |
| gemma4-31b-ollama | raider-windows | windows-11-native | ollama | gemma4-31b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | gemma4-31b | coding | 9 | 0 | 9/9 | unavailable | 56.72 | 3.138 | `216ee1dce571` |
| ik_llama.cpp | gemma4-31b | math | 9 | 0 | 9/9 | unavailable | 46.79 | 3.154 | `216ee1dce571` |
| ik_llama.cpp | gemma4-31b | reasoning | 9 | 0 | 6/9 | unavailable | 50.54 | 3.143 | `216ee1dce571` |
| koboldcpp | gemma4-31b | coding | 9 | 0 | 9/9 | unavailable | 1.099 | 2.73 | `44feab011446` |
| koboldcpp | gemma4-31b | math | 9 | 0 | 9/9 | unavailable | 0.8255 | 2.489 | `44feab011446` |
| koboldcpp | gemma4-31b | reasoning | 9 | 0 | 3/9 | unavailable | 0.8136 | 2.502 | `44feab011446` |
| llama.cpp | gemma4-31b | coding | 9 | 0 | 9/9 | unavailable | 52.33 | 3.398 | `208a4b850310` |
| llama.cpp | gemma4-31b | math | 9 | 0 | 9/9 | unavailable | 42.95 | 3.422 | `208a4b850310` |
| llama.cpp | gemma4-31b | reasoning | 9 | 0 | 6/9 | unavailable | 46.52 | 3.399 | `208a4b850310` |
| lmstudio | gemma4-31b | coding | 9 | 0 | 9/9 | unavailable | 69.88 | 2.553 | `814628ba9504` |
| lmstudio | gemma4-31b | math | 9 | 0 | 9/9 | unavailable | 57.69 | 2.549 | `814628ba9504` |
| lmstudio | gemma4-31b | reasoning | 9 | 0 | 6/9 | unavailable | 62.45 | 2.541 | `814628ba9504` |
| ollama | gemma4-31b | coding | 9 | 0 | 9/9 | unavailable | 52.83 | 3.369 | `19937807a7ec` |
| ollama | gemma4-31b | math | 9 | 0 | 9/9 | unavailable | 43.37 | 3.366 | `19937807a7ec` |
| ollama | gemma4-31b | reasoning | 9 | 0 | 6/9 | unavailable | 46.8 | 3.398 | `19937807a7ec` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261217T164007Z-7df2948e-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
