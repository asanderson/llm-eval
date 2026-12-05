# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `matrix-muse-glimmer-30b`. Experiment run: `offload-model-offloading-1`. Measured code: `67b4a1b981e645953478a21d94fc5eb5fd7b308b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| muse-glimmer-30b-koboldcpp | raider-windows | windows-11-native | koboldcpp | muse-glimmer-30b | succeeded |
| muse-glimmer-30b-lmstudio | raider-windows | windows-11-native | lmstudio | muse-glimmer-30b | succeeded |
| muse-glimmer-30b-ollama | raider-windows | windows-11-native | ollama | muse-glimmer-30b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | muse-glimmer-30b | coding | 9 | 0 | 9/9 | unavailable | 0.7301 | 3.008 | `1cdda96dd020` |
| koboldcpp | muse-glimmer-30b | math | 9 | 0 | 6/9 | unavailable | 0.7423 | 2.94 | `1cdda96dd020` |
| koboldcpp | muse-glimmer-30b | reasoning | 9 | 0 | 3/9 | unavailable | 0.7398 | 3 | `1cdda96dd020` |
| lmstudio | muse-glimmer-30b | coding | 9 | 0 | 9/9 | unavailable | 45.67 | 2.934 | `8b6c78ec4977` |
| lmstudio | muse-glimmer-30b | math | 9 | 0 | 9/9 | unavailable | 37.52 | 2.932 | `8b6c78ec4977` |
| lmstudio | muse-glimmer-30b | reasoning | 9 | 0 | 6/9 | unavailable | 68.27 | 2.94 | `8b6c78ec4977` |
| ollama | muse-glimmer-30b | coding | 9 | 0 | 9/9 | unavailable | 31.54 | 4.063 | `644ff6254d23` |
| ollama | muse-glimmer-30b | math | 9 | 0 | 9/9 | unavailable | 23.09 | 4.028 | `644ff6254d23` |
| ollama | muse-glimmer-30b | reasoning | 9 | 0 | 6/9 | unavailable | 47.87 | 4.11 | `644ff6254d23` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
