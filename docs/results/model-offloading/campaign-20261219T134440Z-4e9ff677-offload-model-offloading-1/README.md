# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-wsl-gpt-oss-120b`. Experiment run: `offload-model-offloading-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| gpt-oss-120b-ik_llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | gpt-oss-120b | succeeded |
| gpt-oss-120b-koboldcpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | gpt-oss-120b | succeeded |
| gpt-oss-120b-llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | gpt-oss-120b | succeeded |
| gpt-oss-120b-lmstudio | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | gpt-oss-120b | succeeded |
| gpt-oss-120b-ollama | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | gpt-oss-120b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | gpt-oss-120b | coding | 9 | 0 | 9/9 | unavailable | 4.672 | 20.43 | `44c14bd67f1c` |
| ik_llama.cpp | gpt-oss-120b | math | 9 | 0 | 9/9 | unavailable | 2.727 | 20.53 | `44c14bd67f1c` |
| ik_llama.cpp | gpt-oss-120b | reasoning | 9 | 0 | 3/9 | unavailable | 4.428 | 20.61 | `44c14bd67f1c` |
| koboldcpp | gpt-oss-120b | coding | 9 | 0 | 6/9 | unavailable | 0.5242 | 3.819 | `0fb1aaa7ef24` |
| koboldcpp | gpt-oss-120b | math | 9 | 0 | 6/9 | unavailable | 0.5245 | 3.813 | `0fb1aaa7ef24` |
| koboldcpp | gpt-oss-120b | reasoning | 9 | 0 | 3/9 | unavailable | 0.5253 | 5.734 | `0fb1aaa7ef24` |
| llama.cpp | gpt-oss-120b | coding | 9 | 0 | 9/9 | unavailable | 1.977 | 26.32 | `98bef62ef9f0` |
| llama.cpp | gpt-oss-120b | math | 9 | 0 | 9/9 | unavailable | 2.129 | 26.13 | `98bef62ef9f0` |
| llama.cpp | gpt-oss-120b | reasoning | 9 | 0 | 3/9 | unavailable | 3.247 | 26.79 | `98bef62ef9f0` |
| lmstudio | gpt-oss-120b | coding | 9 | 0 | 9/9 | unavailable | 4.278 | 21.51 | `e58f2d2d9ebc` |
| lmstudio | gpt-oss-120b | math | 9 | 0 | 9/9 | unavailable | 2.663 | 21.03 | `e58f2d2d9ebc` |
| lmstudio | gpt-oss-120b | reasoning | 9 | 0 | 3/9 | unavailable | 4.203 | 21.42 | `e58f2d2d9ebc` |
| ollama | gpt-oss-120b | coding | 9 | 0 | 9/9 | unavailable | 2.578 | 26.37 | `aefb4d0e0c7a` |
| ollama | gpt-oss-120b | math | 9 | 0 | 9/9 | unavailable | 2.14 | 25.87 | `aefb4d0e0c7a` |
| ollama | gpt-oss-120b | reasoning | 9 | 0 | 3/9 | unavailable | 3.39 | 26.63 | `aefb4d0e0c7a` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
