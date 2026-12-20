# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-wsl-gemma4-26b-moe`. Experiment run: `offload-model-offloading-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| gemma4-26b-moe-ik_llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | gemma4-26b-moe | succeeded |
| gemma4-26b-moe-koboldcpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | gemma4-26b-moe | succeeded |
| gemma4-26b-moe-llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | gemma4-26b-moe | succeeded |
| gemma4-26b-moe-lmstudio | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | gemma4-26b-moe | succeeded |
| gemma4-26b-moe-ollama | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | gemma4-26b-moe | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | gemma4-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 18.24 | 12.8 | `3bc304bdca68` |
| ik_llama.cpp | gemma4-26b-moe | math | 9 | 0 | 9/9 | unavailable | 14.76 | 12.73 | `3bc304bdca68` |
| ik_llama.cpp | gemma4-26b-moe | reasoning | 9 | 0 | 6/9 | unavailable | 15.7 | 12.75 | `3bc304bdca68` |
| koboldcpp | gemma4-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 0.5254 | 5.72 | `44b1e0ca0edb` |
| koboldcpp | gemma4-26b-moe | math | 9 | 0 | 9/9 | unavailable | 0.5245 | 3.813 | `44b1e0ca0edb` |
| koboldcpp | gemma4-26b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 0.5251 | 3.815 | `44b1e0ca0edb` |
| llama.cpp | gemma4-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 14.69 | 15.95 | `232f2eb60e0c` |
| llama.cpp | gemma4-26b-moe | math | 9 | 0 | 9/9 | unavailable | 11.76 | 16 | `232f2eb60e0c` |
| llama.cpp | gemma4-26b-moe | reasoning | 9 | 0 | 6/9 | unavailable | 12.52 | 15.98 | `232f2eb60e0c` |
| lmstudio | gemma4-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 16.8 | 13.93 | `d6bed139f905` |
| lmstudio | gemma4-26b-moe | math | 9 | 0 | 9/9 | unavailable | 13.58 | 13.83 | `d6bed139f905` |
| lmstudio | gemma4-26b-moe | reasoning | 9 | 0 | 6/9 | unavailable | 14.39 | 13.9 | `d6bed139f905` |
| ollama | gemma4-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 14.82 | 15.85 | `a5de5a44d6b9` |
| ollama | gemma4-26b-moe | math | 9 | 0 | 9/9 | unavailable | 11.91 | 15.8 | `a5de5a44d6b9` |
| ollama | gemma4-26b-moe | reasoning | 9 | 0 | 6/9 | unavailable | 12.65 | 15.8 | `a5de5a44d6b9` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
