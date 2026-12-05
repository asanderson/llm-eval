# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `matrix-glm45-air`. Experiment run: `offload-model-offloading-1`. Measured code: `67b4a1b981e645953478a21d94fc5eb5fd7b308b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| glm45-air-koboldcpp | raider-windows | windows-11-native | koboldcpp | glm45-air | succeeded |
| glm45-air-lmstudio | raider-windows | windows-11-native | lmstudio | glm45-air | succeeded |
| glm45-air-ollama | raider-windows | windows-11-native | ollama | glm45-air | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | glm45-air | coding | 9 | 0 | 3/9 | unavailable | 10.95 | 13.26 | `dce5411f982c` |
| koboldcpp | glm45-air | math | 9 | 0 | 3/9 | unavailable | 38.21 | 13.17 | `dce5411f982c` |
| koboldcpp | glm45-air | reasoning | 9 | 0 | 3/9 | unavailable | 37.04 | 13.25 | `dce5411f982c` |
| lmstudio | glm45-air | coding | 9 | 0 | 3/9 | unavailable | 35.22 | 11.81 | `1bf6aee4763f` |
| lmstudio | glm45-air | math | 9 | 0 | 3/9 | unavailable | 23.4 | 11.95 | `1bf6aee4763f` |
| lmstudio | glm45-air | reasoning | 9 | 0 | 3/9 | unavailable | 70.67 | 11.45 | `1bf6aee4763f` |
| ollama | glm45-air | coding | 9 | 0 | 3/9 | unavailable | 10.33 | 14.35 | `c0b9eb6e4e0e` |
| ollama | glm45-air | math | 9 | 0 | 0/9 | unavailable | 44.54 | 13.43 | `c0b9eb6e4e0e` |
| ollama | glm45-air | reasoning | 9 | 0 | 3/9 | unavailable | 42.12 | 13.6 | `c0b9eb6e4e0e` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
