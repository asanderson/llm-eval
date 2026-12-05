# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `matrix-gpt-oss-120b`. Experiment run: `offload-model-offloading-1`. Measured code: `67b4a1b981e645953478a21d94fc5eb5fd7b308b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| gpt-oss-120b-koboldcpp | raider-windows | windows-11-native | koboldcpp | gpt-oss-120b | succeeded |
| gpt-oss-120b-lmstudio | raider-windows | windows-11-native | lmstudio | gpt-oss-120b | succeeded |
| gpt-oss-120b-ollama | raider-windows | windows-11-native | ollama | gpt-oss-120b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | gpt-oss-120b | coding | 9 | 0 | 6/9 | unavailable | 0.576 | 3.485 | `6cf98a937665` |
| koboldcpp | gpt-oss-120b | math | 9 | 0 | 6/9 | unavailable | 0.5875 | 3.481 | `6cf98a937665` |
| koboldcpp | gpt-oss-120b | reasoning | 9 | 0 | 3/9 | unavailable | 0.5823 | 5.327 | `6cf98a937665` |
| lmstudio | gpt-oss-120b | coding | 9 | 0 | 9/9 | unavailable | 5.631 | 21.67 | `28d96b9a8665` |
| lmstudio | gpt-oss-120b | math | 9 | 0 | 9/9 | unavailable | 2.146 | 20.85 | `28d96b9a8665` |
| lmstudio | gpt-oss-120b | reasoning | 9 | 0 | 3/9 | unavailable | 4.364 | 21.31 | `28d96b9a8665` |
| ollama | gpt-oss-120b | coding | 9 | 0 | 9/9 | unavailable | 3.652 | 26.99 | `24cd3302ecb9` |
| ollama | gpt-oss-120b | math | 9 | 0 | 9/9 | unavailable | 1.829 | 26.68 | `24cd3302ecb9` |
| ollama | gpt-oss-120b | reasoning | 9 | 0 | 3/9 | unavailable | 3.24 | 26.85 | `24cd3302ecb9` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
