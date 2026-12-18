# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-gemma4-26b-moe`. Experiment run: `offload-model-offloading-1`. Measured code: `d1fb06ce39eb9cd82b22f2b906df0bd0b0680c30`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| gemma4-26b-moe-ik_llama.cpp | raider-windows | windows-11-native | ik_llama.cpp | gemma4-26b-moe | succeeded |
| gemma4-26b-moe-koboldcpp | raider-windows | windows-11-native | koboldcpp | gemma4-26b-moe | succeeded |
| gemma4-26b-moe-llama.cpp | raider-windows | windows-11-native | llama.cpp | gemma4-26b-moe | succeeded |
| gemma4-26b-moe-lmstudio | raider-windows | windows-11-native | lmstudio | gemma4-26b-moe | succeeded |
| gemma4-26b-moe-ollama | raider-windows | windows-11-native | ollama | gemma4-26b-moe | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | gemma4-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 18.73 | 12.52 | `dbd297eaec48` |
| ik_llama.cpp | gemma4-26b-moe | math | 9 | 0 | 9/9 | unavailable | 14.91 | 12.59 | `dbd297eaec48` |
| ik_llama.cpp | gemma4-26b-moe | reasoning | 9 | 0 | 6/9 | unavailable | 15.71 | 12.64 | `dbd297eaec48` |
| koboldcpp | gemma4-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 0.6049 | 4.964 | `38ffad82cecc` |
| koboldcpp | gemma4-26b-moe | math | 9 | 0 | 9/9 | unavailable | 0.6031 | 3.391 | `38ffad82cecc` |
| koboldcpp | gemma4-26b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 0.6064 | 3.398 | `38ffad82cecc` |
| llama.cpp | gemma4-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 14.37 | 16.22 | `bdbc78d215bd` |
| llama.cpp | gemma4-26b-moe | math | 9 | 0 | 9/9 | unavailable | 11.68 | 16.16 | `bdbc78d215bd` |
| llama.cpp | gemma4-26b-moe | reasoning | 9 | 0 | 6/9 | unavailable | 12.29 | 16.27 | `bdbc78d215bd` |
| lmstudio | gemma4-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 17.31 | 13.75 | `a02fb7d85449` |
| lmstudio | gemma4-26b-moe | math | 9 | 0 | 9/9 | unavailable | 13.57 | 13.84 | `a02fb7d85449` |
| lmstudio | gemma4-26b-moe | reasoning | 9 | 0 | 6/9 | unavailable | 14.49 | 13.8 | `a02fb7d85449` |
| ollama | gemma4-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 14.64 | 16.22 | `f39ebde89ef6` |
| ollama | gemma4-26b-moe | math | 9 | 0 | 9/9 | unavailable | 11.51 | 16.29 | `f39ebde89ef6` |
| ollama | gemma4-26b-moe | reasoning | 9 | 0 | 6/9 | unavailable | 12.41 | 16.11 | `f39ebde89ef6` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261217T212505Z-7644a2fb-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
