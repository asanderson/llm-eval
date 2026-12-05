# model-offloading results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `matrix-qwen4-35b-moe`. Experiment run: `offload-model-offloading-1`. Measured code: `67b4a1b981e645953478a21d94fc5eb5fd7b308b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| qwen4-35b-moe-koboldcpp | raider-windows | windows-11-native | koboldcpp | qwen4-35b-moe | failed |
| qwen4-35b-moe-lmstudio | raider-windows | windows-11-native | lmstudio | qwen4-35b-moe | succeeded |
| qwen4-35b-moe-ollama | raider-windows | windows-11-native | ollama | qwen4-35b-moe | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | qwen4-35b-moe | coding | 9 | 0 | 3/9 | unavailable | 2.218 | 26.6 | `13f18504a3fa` |
| lmstudio | qwen4-35b-moe | math | 9 | 0 | 9/9 | unavailable | 1.293 | 25.96 | `13f18504a3fa` |
| lmstudio | qwen4-35b-moe | reasoning | 9 | 0 | 0/9 | unavailable | 5.406 | 27 | `13f18504a3fa` |
| ollama | qwen4-35b-moe | coding | 9 | 0 | 6/9 | unavailable | 1.669 | 30.55 | `f8423907224f` |
| ollama | qwen4-35b-moe | math | 9 | 0 | 9/9 | unavailable | 0.9868 | 30.14 | `f8423907224f` |
| ollama | qwen4-35b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 3.969 | 31.6 | `f8423907224f` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
