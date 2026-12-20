# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-wsl-qwen4-35b-moe`. Experiment run: `offload-model-offloading-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| qwen4-35b-moe-ik_llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | qwen4-35b-moe | succeeded |
| qwen4-35b-moe-koboldcpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | qwen4-35b-moe | succeeded |
| qwen4-35b-moe-llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | qwen4-35b-moe | succeeded |
| qwen4-35b-moe-lmstudio | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | qwen4-35b-moe | succeeded |
| qwen4-35b-moe-ollama | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | qwen4-35b-moe | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | qwen4-35b-moe | coding | 9 | 0 | 9/9 | unavailable | 1.576 | 18.4 | `cc0b541470a1` |
| ik_llama.cpp | qwen4-35b-moe | math | 9 | 0 | 9/9 | unavailable | 1.589 | 18.88 | `cc0b541470a1` |
| ik_llama.cpp | qwen4-35b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 5.959 | 21.15 | `cc0b541470a1` |
| koboldcpp | qwen4-35b-moe | coding | 9 | 0 | 6/9 | unavailable | 3.299 | 18.96 | `b59dd6c70956` |
| koboldcpp | qwen4-35b-moe | math | 9 | 0 | 9/9 | unavailable | 2.002 | 15.48 | `b59dd6c70956` |
| koboldcpp | qwen4-35b-moe | reasoning | 9 | 0 | 0/9 | unavailable | 6.351 | 19.84 | `b59dd6c70956` |
| llama.cpp | qwen4-35b-moe | coding | 9 | 0 | 6/9 | unavailable | 1.179 | 24.6 | `225405a743da` |
| llama.cpp | qwen4-35b-moe | math | 9 | 0 | 9/9 | unavailable | 1.189 | 24.3 | `225405a743da` |
| llama.cpp | qwen4-35b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 3.267 | 27.01 | `225405a743da` |
| lmstudio | qwen4-35b-moe | coding | 9 | 0 | 3/9 | unavailable | 1.81 | 25.84 | `082a94cb0408` |
| lmstudio | qwen4-35b-moe | math | 9 | 0 | 9/9 | unavailable | 1.178 | 25.26 | `082a94cb0408` |
| lmstudio | qwen4-35b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 4.011 | 26.53 | `082a94cb0408` |
| ollama | qwen4-35b-moe | coding | 9 | 0 | 6/9 | unavailable | 1.173 | 24.72 | `cdf31fb21bdd` |
| ollama | qwen4-35b-moe | math | 9 | 0 | 9/9 | unavailable | 1.208 | 24.45 | `cdf31fb21bdd` |
| ollama | qwen4-35b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 4.276 | 26.11 | `cdf31fb21bdd` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
