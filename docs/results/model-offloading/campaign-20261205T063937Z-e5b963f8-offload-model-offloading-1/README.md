# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `matrix-qwen35-122b-moe`. Experiment run: `offload-model-offloading-1`. Measured code: `67b4a1b981e645953478a21d94fc5eb5fd7b308b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| qwen35-122b-moe-koboldcpp | raider-windows | windows-11-native | koboldcpp | qwen35-122b-moe | succeeded |
| qwen35-122b-moe-lmstudio | raider-windows | windows-11-native | lmstudio | qwen35-122b-moe | succeeded |
| qwen35-122b-moe-ollama | raider-windows | windows-11-native | ollama | qwen35-122b-moe | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | qwen35-122b-moe | coding | 9 | 0 | 6/9 | unavailable | 34.35 | 11.53 | `2ca5ded77df1` |
| koboldcpp | qwen35-122b-moe | math | 9 | 0 | 9/9 | unavailable | 1.308 | 5.348 | `2ca5ded77df1` |
| koboldcpp | qwen35-122b-moe | reasoning | 9 | 0 | 6/9 | unavailable | 1.231 | 5.514 | `2ca5ded77df1` |
| lmstudio | qwen35-122b-moe | coding | 9 | 0 | 9/9 | unavailable | 26.9 | 15.91 | `02b8e8db0a72` |
| lmstudio | qwen35-122b-moe | math | 9 | 0 | 9/9 | unavailable | 23.08 | 16.64 | `02b8e8db0a72` |
| lmstudio | qwen35-122b-moe | reasoning | 9 | 0 | 9/9 | unavailable | 23.71 | 16.67 | `02b8e8db0a72` |
| ollama | qwen35-122b-moe | coding | 9 | 0 | 6/9 | unavailable | 27.34 | 14.52 | `d1e240148b2f` |
| ollama | qwen35-122b-moe | math | 9 | 0 | 6/9 | unavailable | 23.23 | 14.31 | `d1e240148b2f` |
| ollama | qwen35-122b-moe | reasoning | 9 | 0 | 6/9 | unavailable | 29.31 | 14.68 | `d1e240148b2f` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
