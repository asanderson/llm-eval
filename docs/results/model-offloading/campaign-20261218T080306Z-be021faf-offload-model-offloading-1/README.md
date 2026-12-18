# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-kimi-dev-72b`. Experiment run: `offload-model-offloading-1`. Measured code: `d1fb06ce39eb9cd82b22f2b906df0bd0b0680c30`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| kimi-dev-72b-ik_llama.cpp | raider-windows | windows-11-native | ik_llama.cpp | kimi-dev-72b | succeeded |
| kimi-dev-72b-koboldcpp | raider-windows | windows-11-native | koboldcpp | kimi-dev-72b | succeeded |
| kimi-dev-72b-llama.cpp | raider-windows | windows-11-native | llama.cpp | kimi-dev-72b | succeeded |
| kimi-dev-72b-lmstudio | raider-windows | windows-11-native | lmstudio | kimi-dev-72b | succeeded |
| kimi-dev-72b-ollama | raider-windows | windows-11-native | ollama | kimi-dev-72b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | kimi-dev-72b | coding | 9 | 0 | 0/9 | unavailable | 156.1 | 1.958 | `449a6bcc4fc9` |
| ik_llama.cpp | kimi-dev-72b | math | 9 | 0 | 0/9 | unavailable | 109.4 | 2.01 | `449a6bcc4fc9` |
| ik_llama.cpp | kimi-dev-72b | reasoning | 9 | 0 | 0/9 | unavailable | 102 | 2.009 | `449a6bcc4fc9` |
| koboldcpp | kimi-dev-72b | coding | 9 | 0 | 0/9 | unavailable | 153.3 | 2.238 | `7274223fc38b` |
| koboldcpp | kimi-dev-72b | math | 9 | 0 | 0/9 | unavailable | 112.3 | 2.251 | `7274223fc38b` |
| koboldcpp | kimi-dev-72b | reasoning | 9 | 0 | 0/9 | unavailable | 110.6 | 2.26 | `7274223fc38b` |
| llama.cpp | kimi-dev-72b | coding | 9 | 0 | 0/9 | unavailable | 186.2 | 2.244 | `92319c3ff39f` |
| llama.cpp | kimi-dev-72b | math | 9 | 0 | 0/9 | unavailable | 111.4 | 2.275 | `92319c3ff39f` |
| llama.cpp | kimi-dev-72b | reasoning | 9 | 0 | 0/9 | unavailable | 90.55 | 2.275 | `92319c3ff39f` |
| lmstudio | kimi-dev-72b | coding | 9 | 0 | 0/9 | unavailable | 264.5 | 1.867 | `d23d1c519653` |
| lmstudio | kimi-dev-72b | math | 9 | 0 | 0/9 | unavailable | 117.2 | 1.876 | `d23d1c519653` |
| lmstudio | kimi-dev-72b | reasoning | 9 | 0 | 0/9 | unavailable | 101.1 | 1.879 | `d23d1c519653` |
| ollama | kimi-dev-72b | coding | 9 | 0 | 0/9 | unavailable | 140 | 2.257 | `d5ee683b6c7c` |
| ollama | kimi-dev-72b | math | 9 | 0 | 0/9 | unavailable | 108.2 | 2.263 | `d5ee683b6c7c` |
| ollama | kimi-dev-72b | reasoning | 9 | 0 | 0/9 | unavailable | 80.74 | 2.353 | `d5ee683b6c7c` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261218T080306Z-be021faf-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
