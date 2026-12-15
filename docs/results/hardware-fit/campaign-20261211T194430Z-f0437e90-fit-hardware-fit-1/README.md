# hardware-fit results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `fit8k-qwen38-27b-ud-q4kxl`. Experiment run: `fit-hardware-fit-1`. Measured code: `36661c964703c7703b4d245b1551bd9a35ce5797`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](hardware-fit-summary.json)

## Hardware fit evidence

| Job | Classification | Failure stage and reason | Configured window | Observed prompt tokens | Counted / measured | Peak headroom (MiB) | Rise basis (MiB) | Host model buffer (MiB, share of weights) |
|---|---|---|---:|---:|---:|---:|---|---:|
| fit-hardware-fit-1-77c7656be603 | backend confirmed | — | 8192 | 66–88 | 27 / 27 | 4435.0 | weights minus host buffer 16063.7 | 682.0 (4 %) |
| fit-hardware-fit-1-a3b585952397 | backend confirmed | — | 8192 | 23–45 | 27 / 27 | 3995.0 | weights minus host buffer 16063.7 | 682.0 (4 %) |
| fit-hardware-fit-1-74d6a5a35395 | backend confirmed | — | 8192 | 66–88 | 27 / 27 | 4435.0 | weights minus host buffer 16063.7 | 682.0 (4 %) |
| fit-hardware-fit-1-d723ddb0e9ec | backend confirmed | — | 8192 | 66–88 | 27 / 27 | 4071.0 | weights minus host buffer 16063.7 | 682.0 (4 %) |
| fit-hardware-fit-1-cb4ffca406cb | telemetry consistent | — | 8192 | 66–88 | 27 / 27 | 3869.0 | weights 16745.7 | — |

The rise check compares the rise of GPU memory with the weights, or with the weights minus the host model buffer when every layer was on the GPU and that buffer holds no more than the input tables of the artifact (the token and per-layer embeddings, which llama.cpp keeps in host memory). A rise basis of — means that the job drew no measured verdict (a projection, a fixture run, a refusal before the launch or a run whose requests did not all complete), or that its record predates the rule.

### Frozen VRAM predictions by runtime

| Runtime | Matched / attempts | False fits / assessed predicted fits | Headroom error pairs | Mean error (MiB) | Mean absolute error (MiB) |
|---|---:|---:|---:|---:|---:|
| ik_llama.cpp 40d4ad0bf0febae50bf9893b9ea82cbe8799402d | 1 / 1 | 0 / 1 | 1 | 1934.2 | 1934.2 |
| koboldcpp 1.126.1 | 1 / 1 | 0 / 1 | 1 | 1858.2 | 1858.2 |
| llama.cpp 1579b02545274244eb159d204218d8dfab37baf0 | 1 / 1 | 0 / 1 | 1 | 2298.2 | 2298.2 |
| lmstudio 0.4.30+2 | 1 / 1 | 0 / 0 | 0 | — | — |
| ollama 0.40.21 | 1 / 1 | 0 / 1 | 1 | 2298.2 | 2298.2 |

Headroom error equals observed minus predicted after-reserve headroom. False fits require a measured capacity or placement failure. Only backend-confirmed passes and attributable failures enter the assessed denominator. A run whose host model buffer holds 10 % or more of the weights is left out of the headroom pairs, because the projection counts every weight in VRAM.

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| qwen38-27b-ud-q4_k_xl-ik_llama.cpp | raider-windows | windows-11-native | ik_llama.cpp | qwen38-27b-ud-q4_k_xl | succeeded |
| qwen38-27b-ud-q4_k_xl-koboldcpp | raider-windows | windows-11-native | koboldcpp | qwen38-27b-ud-q4_k_xl | succeeded |
| qwen38-27b-ud-q4_k_xl-llama.cpp | raider-windows | windows-11-native | llama.cpp | qwen38-27b-ud-q4_k_xl | succeeded |
| qwen38-27b-ud-q4_k_xl-lmstudio | raider-windows | windows-11-native | lmstudio | qwen38-27b-ud-q4_k_xl | succeeded |
| qwen38-27b-ud-q4_k_xl-ollama | raider-windows | windows-11-native | ollama | qwen38-27b-ud-q4_k_xl | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | qwen38-27b-ud-q4_k_xl | coding | 9 | 0 | 9/9 | unavailable | 1.931 | 34.69 | `d723ddb0e9ec` |
| ik_llama.cpp | qwen38-27b-ud-q4_k_xl | math | 9 | 0 | 9/9 | unavailable | 1.923 | 34.44 | `d723ddb0e9ec` |
| ik_llama.cpp | qwen38-27b-ud-q4_k_xl | reasoning | 9 | 0 | 6/9 | unavailable | 1.373 | 34.24 | `d723ddb0e9ec` |
| koboldcpp | qwen38-27b-ud-q4_k_xl | coding | 9 | 0 | 9/9 | unavailable | 3.132 | 32.79 | `a3b585952397` |
| koboldcpp | qwen38-27b-ud-q4_k_xl | math | 9 | 0 | 9/9 | unavailable | 2.379 | 31.54 | `a3b585952397` |
| koboldcpp | qwen38-27b-ud-q4_k_xl | reasoning | 9 | 0 | 6/9 | unavailable | 2.566 | 32.35 | `a3b585952397` |
| llama.cpp | qwen38-27b-ud-q4_k_xl | coding | 9 | 0 | 9/9 | unavailable | 1.891 | 35.42 | `74d6a5a35395` |
| llama.cpp | qwen38-27b-ud-q4_k_xl | math | 9 | 0 | 9/9 | unavailable | 1.812 | 35.32 | `74d6a5a35395` |
| llama.cpp | qwen38-27b-ud-q4_k_xl | reasoning | 9 | 0 | 6/9 | unavailable | 1.355 | 34.84 | `74d6a5a35395` |
| lmstudio | qwen38-27b-ud-q4_k_xl | coding | 9 | 0 | 9/9 | unavailable | 0.8014 | 79.81 | `cb4ffca406cb` |
| lmstudio | qwen38-27b-ud-q4_k_xl | math | 9 | 0 | 9/9 | unavailable | 0.7963 | 80.95 | `cb4ffca406cb` |
| lmstudio | qwen38-27b-ud-q4_k_xl | reasoning | 9 | 0 | 6/9 | unavailable | 0.68 | 73.18 | `cb4ffca406cb` |
| ollama | qwen38-27b-ud-q4_k_xl | coding | 9 | 0 | 9/9 | unavailable | 1.909 | 35.1 | `77c7656be603` |
| ollama | qwen38-27b-ud-q4_k_xl | math | 9 | 0 | 9/9 | unavailable | 1.826 | 34.93 | `77c7656be603` |
| ollama | qwen38-27b-ud-q4_k_xl | reasoning | 9 | 0 | 6/9 | unavailable | 1.368 | 34.63 | `77c7656be603` |

![Request latency](../../../../diagrams/results/hardware-fit/campaign-20261211T194430Z-f0437e90-fit-hardware-fit-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
