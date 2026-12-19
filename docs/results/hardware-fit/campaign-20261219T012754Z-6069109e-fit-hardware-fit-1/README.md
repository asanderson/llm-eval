# hardware-fit results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `fit8k-wsl-qwen38-27b-ud-q4kxl`. Experiment run: `fit-hardware-fit-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](hardware-fit-summary.json)

## Hardware fit evidence

| Job | Classification | Failure stage and reason | Configured window | Observed prompt tokens | Counted / measured | Peak headroom (MiB) | Rise basis (MiB) | Host model buffer (MiB, share of weights) |
|---|---|---|---:|---:|---:|---:|---|---:|
| fit-hardware-fit-1-aca7cd52ca80 | backend confirmed | — | 8192 | 66–88 | 27 / 27 | 5387.0 | weights minus host buffer 16063.7 | 682.0 (4 %) |
| fit-hardware-fit-1-1479e5e031a5 | backend confirmed | — | 8192 | 23–45 | 27 / 27 | 5037.0 | weights minus host buffer 16063.7 | 682.0 (4 %) |
| fit-hardware-fit-1-5ea333ad532f | backend confirmed | — | 8192 | 66–88 | 27 / 27 | 5429.0 | weights minus host buffer 16063.7 | 682.0 (4 %) |
| fit-hardware-fit-1-79dc22135c9a | backend confirmed | — | 8192 | 66–88 | 27 / 27 | 5065.0 | weights minus host buffer 16063.7 | 682.0 (4 %) |
| fit-hardware-fit-1-4b1c74ff0cbf | telemetry consistent | — | 8192 | 66–88 | 27 / 27 | 5429.0 | weights 16745.7 | — |

The rise check compares the rise of GPU memory with the weights, or with the weights minus the host model buffer when every layer was on the GPU and that buffer holds no more than the input tables of the artifact (the token and per-layer embeddings, which llama.cpp keeps in host memory). A rise basis of — means that the job drew no measured verdict (a projection, a fixture run, a refusal before the launch or a run whose requests did not all complete), or that its record predates the rule.

### Frozen VRAM predictions by runtime

| Runtime | Matched / attempts | False fits / assessed predicted fits | Headroom error pairs | Mean error (MiB) | Mean absolute error (MiB) |
|---|---:|---:|---:|---:|---:|
| ik_llama.cpp 40d4ad0bf0febae50bf9893b9ea82cbe8799402d | 1 / 1 | 0 / 1 | 1 | 2928.2 | 2928.2 |
| koboldcpp 1.126.2 | 1 / 1 | 0 / 1 | 1 | 2900.2 | 2900.2 |
| llama.cpp 1579b02545274244eb159d204218d8dfab37baf0 | 1 / 1 | 0 / 1 | 1 | 3292.2 | 3292.2 |
| lmstudio 0.4.30+2 | 1 / 1 | 0 / 0 | 0 | — | — |
| ollama 0.40.21 | 1 / 1 | 0 / 1 | 1 | 3250.2 | 3250.2 |

Headroom error equals observed minus predicted after-reserve headroom. False fits require a measured capacity or placement failure. Only backend-confirmed passes and attributable failures enter the assessed denominator. A run whose host model buffer holds 10 % or more of the weights is left out of the headroom pairs, because the projection counts every weight in VRAM.

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| qwen38-27b-ud-q4_k_xl-ik_llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | qwen38-27b-ud-q4_k_xl | succeeded |
| qwen38-27b-ud-q4_k_xl-koboldcpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | qwen38-27b-ud-q4_k_xl | succeeded |
| qwen38-27b-ud-q4_k_xl-llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | qwen38-27b-ud-q4_k_xl | succeeded |
| qwen38-27b-ud-q4_k_xl-lmstudio | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | qwen38-27b-ud-q4_k_xl | succeeded |
| qwen38-27b-ud-q4_k_xl-ollama | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | qwen38-27b-ud-q4_k_xl | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | qwen38-27b-ud-q4_k_xl | coding | 9 | 0 | 9/9 | unavailable | 1.972 | 33.98 | `79dc22135c9a` |
| ik_llama.cpp | qwen38-27b-ud-q4_k_xl | math | 9 | 0 | 9/9 | unavailable | 2.02 | 32.77 | `79dc22135c9a` |
| ik_llama.cpp | qwen38-27b-ud-q4_k_xl | reasoning | 9 | 0 | 6/9 | unavailable | 1.446 | 32.51 | `79dc22135c9a` |
| koboldcpp | qwen38-27b-ud-q4_k_xl | coding | 9 | 0 | 9/9 | unavailable | 3.545 | 29.08 | `1479e5e031a5` |
| koboldcpp | qwen38-27b-ud-q4_k_xl | math | 9 | 0 | 9/9 | unavailable | 2.651 | 28.31 | `1479e5e031a5` |
| koboldcpp | qwen38-27b-ud-q4_k_xl | reasoning | 9 | 0 | 6/9 | unavailable | 2.892 | 28.7 | `1479e5e031a5` |
| llama.cpp | qwen38-27b-ud-q4_k_xl | coding | 9 | 0 | 9/9 | unavailable | 1.911 | 35.04 | `5ea333ad532f` |
| llama.cpp | qwen38-27b-ud-q4_k_xl | math | 9 | 0 | 9/9 | unavailable | 1.825 | 35 | `5ea333ad532f` |
| llama.cpp | qwen38-27b-ud-q4_k_xl | reasoning | 9 | 0 | 6/9 | unavailable | 1.358 | 34.54 | `5ea333ad532f` |
| lmstudio | qwen38-27b-ud-q4_k_xl | coding | 9 | 0 | 9/9 | unavailable | 1.95 | 34.31 | `4b1c74ff0cbf` |
| lmstudio | qwen38-27b-ud-q4_k_xl | math | 9 | 0 | 9/9 | unavailable | 1.867 | 34.26 | `4b1c74ff0cbf` |
| lmstudio | qwen38-27b-ud-q4_k_xl | reasoning | 9 | 0 | 6/9 | unavailable | 1.39 | 33.81 | `4b1c74ff0cbf` |
| ollama | qwen38-27b-ud-q4_k_xl | coding | 9 | 0 | 9/9 | unavailable | 1.909 | 35.07 | `aca7cd52ca80` |
| ollama | qwen38-27b-ud-q4_k_xl | math | 9 | 0 | 9/9 | unavailable | 1.828 | 34.97 | `aca7cd52ca80` |
| ollama | qwen38-27b-ud-q4_k_xl | reasoning | 9 | 0 | 6/9 | unavailable | 1.362 | 34.47 | `aca7cd52ca80` |

![Request latency](../../../../diagrams/results/hardware-fit/campaign-20261219T012754Z-6069109e-fit-hardware-fit-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
