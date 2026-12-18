# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-llama33-70b`. Experiment run: `offload-model-offloading-1`. Measured code: `d1fb06ce39eb9cd82b22f2b906df0bd0b0680c30`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama33-70b-ik_llama.cpp | raider-windows | windows-11-native | ik_llama.cpp | llama33-70b | succeeded |
| llama33-70b-koboldcpp | raider-windows | windows-11-native | koboldcpp | llama33-70b | succeeded |
| llama33-70b-llama.cpp | raider-windows | windows-11-native | llama.cpp | llama33-70b | succeeded |
| llama33-70b-lmstudio | raider-windows | windows-11-native | lmstudio | llama33-70b | succeeded |
| llama33-70b-ollama | raider-windows | windows-11-native | ollama | llama33-70b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | llama33-70b | coding | 9 | 0 | 6/9 | unavailable | 3.144 | 1.909 | `e831d096c161` |
| ik_llama.cpp | llama33-70b | math | 9 | 0 | 6/9 | unavailable | 1.067 | 1.92 | `e831d096c161` |
| ik_llama.cpp | llama33-70b | reasoning | 9 | 0 | 3/9 | unavailable | 1.57 | 1.911 | `e831d096c161` |
| koboldcpp | llama33-70b | coding | 9 | 0 | 6/9 | unavailable | 2.608 | 2.301 | `2974ef96487f` |
| koboldcpp | llama33-70b | math | 9 | 0 | 6/9 | unavailable | 1.005 | 2.019 | `2974ef96487f` |
| koboldcpp | llama33-70b | reasoning | 9 | 0 | 3/9 | unavailable | 1.401 | 2.141 | `2974ef96487f` |
| llama.cpp | llama33-70b | coding | 9 | 0 | 6/9 | unavailable | 2.287 | 2.623 | `9f5bb208ff1a` |
| llama.cpp | llama33-70b | math | 9 | 0 | 6/9 | unavailable | 0.7727 | 2.632 | `9f5bb208ff1a` |
| llama.cpp | llama33-70b | reasoning | 9 | 0 | 3/9 | unavailable | 1.147 | 2.62 | `9f5bb208ff1a` |
| lmstudio | llama33-70b | coding | 9 | 0 | 6/9 | unavailable | 2.638 | 2.265 | `0390c62a7124` |
| lmstudio | llama33-70b | math | 9 | 0 | 6/9 | unavailable | 0.9045 | 2.249 | `0390c62a7124` |
| lmstudio | llama33-70b | reasoning | 9 | 0 | 3/9 | unavailable | 1.342 | 2.246 | `0390c62a7124` |
| ollama | llama33-70b | coding | 9 | 0 | 6/9 | unavailable | 2.261 | 2.613 | `691c92382f24` |
| ollama | llama33-70b | math | 9 | 0 | 6/9 | unavailable | 0.7796 | 2.623 | `691c92382f24` |
| ollama | llama33-70b | reasoning | 9 | 0 | 3/9 | unavailable | 1.139 | 2.61 | `691c92382f24` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261217T125138Z-2e6f7b0c-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
