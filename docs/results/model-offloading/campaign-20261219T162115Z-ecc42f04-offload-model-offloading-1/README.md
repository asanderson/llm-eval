# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-wsl-qwen35-122b-moe`. Experiment run: `offload-model-offloading-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| qwen35-122b-moe-ik_llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | qwen35-122b-moe | succeeded |
| qwen35-122b-moe-koboldcpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | qwen35-122b-moe | succeeded |
| qwen35-122b-moe-llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | qwen35-122b-moe | succeeded |
| qwen35-122b-moe-lmstudio | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | qwen35-122b-moe | succeeded |
| qwen35-122b-moe-ollama | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | qwen35-122b-moe | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | qwen35-122b-moe | coding | 9 | 0 | 6/9 | unavailable | 31.26 | 12.9 | `e54e8a0ec32e` |
| ik_llama.cpp | qwen35-122b-moe | math | 9 | 0 | 6/9 | unavailable | 25.6 | 12.79 | `e54e8a0ec32e` |
| ik_llama.cpp | qwen35-122b-moe | reasoning | 9 | 0 | 6/9 | unavailable | 30.88 | 12.77 | `e54e8a0ec32e` |
| koboldcpp | qwen35-122b-moe | coding | 9 | 0 | 9/9 | unavailable | 33.32 | 11.86 | `8be41c600c2d` |
| koboldcpp | qwen35-122b-moe | math | 9 | 0 | 9/9 | unavailable | 1.299 | 5.114 | `8be41c600c2d` |
| koboldcpp | qwen35-122b-moe | reasoning | 9 | 0 | 6/9 | unavailable | 1.134 | 5.701 | `8be41c600c2d` |
| llama.cpp | qwen35-122b-moe | coding | 9 | 0 | 9/9 | unavailable | 30.76 | 12.9 | `2f6f08217ac6` |
| llama.cpp | qwen35-122b-moe | math | 9 | 0 | 9/9 | unavailable | 24.52 | 12.92 | `2f6f08217ac6` |
| llama.cpp | qwen35-122b-moe | reasoning | 9 | 0 | 9/9 | unavailable | 29.1 | 12.91 | `2f6f08217ac6` |
| lmstudio | qwen35-122b-moe | coding | 9 | 0 | 6/9 | unavailable | 32.05 | 12.37 | `35b35c73d628` |
| lmstudio | qwen35-122b-moe | math | 9 | 0 | 6/9 | unavailable | 26.77 | 12.29 | `35b35c73d628` |
| lmstudio | qwen35-122b-moe | reasoning | 9 | 0 | 9/9 | unavailable | 31.97 | 12.33 | `35b35c73d628` |
| ollama | qwen35-122b-moe | coding | 9 | 0 | 6/9 | unavailable | 34.65 | 12.76 | `7134f91a0be9` |
| ollama | qwen35-122b-moe | math | 9 | 0 | 9/9 | unavailable | 24.7 | 12.73 | `7134f91a0be9` |
| ollama | qwen35-122b-moe | reasoning | 9 | 0 | 9/9 | unavailable | 29.11 | 12.76 | `7134f91a0be9` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
