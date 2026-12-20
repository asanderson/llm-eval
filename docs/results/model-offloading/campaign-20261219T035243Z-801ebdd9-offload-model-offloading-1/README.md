# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-wsl-qwen35-35b-moe`. Experiment run: `offload-model-offloading-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| qwen35-35b-moe-ik_llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | qwen35-35b-moe | succeeded |
| qwen35-35b-moe-koboldcpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | qwen35-35b-moe | succeeded |
| qwen35-35b-moe-llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | qwen35-35b-moe | succeeded |
| qwen35-35b-moe-lmstudio | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | qwen35-35b-moe | succeeded |
| qwen35-35b-moe-ollama | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | qwen35-35b-moe | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | qwen35-35b-moe | coding | 9 | 0 | 6/9 | unavailable | 14.92 | 27.22 | `496b1aedff7f` |
| ik_llama.cpp | qwen35-35b-moe | math | 9 | 0 | 9/9 | unavailable | 11.68 | 27.1 | `496b1aedff7f` |
| ik_llama.cpp | qwen35-35b-moe | reasoning | 9 | 0 | 6/9 | unavailable | 11.02 | 27.05 | `496b1aedff7f` |
| koboldcpp | qwen35-35b-moe | coding | 9 | 0 | 6/9 | unavailable | 0.5248 | 13.34 | `2c78be84112a` |
| koboldcpp | qwen35-35b-moe | math | 9 | 0 | 9/9 | unavailable | 0.6474 | 9.591 | `2c78be84112a` |
| koboldcpp | qwen35-35b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 0.6876 | 9.562 | `2c78be84112a` |
| llama.cpp | qwen35-35b-moe | coding | 9 | 0 | 6/9 | unavailable | 14.23 | 29.25 | `dcde86363a6d` |
| llama.cpp | qwen35-35b-moe | math | 9 | 0 | 9/9 | unavailable | 10.55 | 29.33 | `dcde86363a6d` |
| llama.cpp | qwen35-35b-moe | reasoning | 9 | 0 | 6/9 | unavailable | 10.15 | 29.4 | `dcde86363a6d` |
| lmstudio | qwen35-35b-moe | coding | 9 | 0 | 9/9 | unavailable | 13.29 | 27.81 | `2c1d7fe5267e` |
| lmstudio | qwen35-35b-moe | math | 9 | 0 | 9/9 | unavailable | 11.22 | 27.73 | `2c1d7fe5267e` |
| lmstudio | qwen35-35b-moe | reasoning | 9 | 0 | 6/9 | unavailable | 13.21 | 27.86 | `2c1d7fe5267e` |
| ollama | qwen35-35b-moe | coding | 9 | 0 | 6/9 | unavailable | 14.08 | 28.6 | `117277261757` |
| ollama | qwen35-35b-moe | math | 9 | 0 | 9/9 | unavailable | 10.92 | 28.49 | `117277261757` |
| ollama | qwen35-35b-moe | reasoning | 9 | 0 | 6/9 | unavailable | 10.53 | 28.52 | `117277261757` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
