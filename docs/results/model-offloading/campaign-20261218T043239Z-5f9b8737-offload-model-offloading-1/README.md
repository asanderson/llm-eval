# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-glm45-air`. Experiment run: `offload-model-offloading-1`. Measured code: `d1fb06ce39eb9cd82b22f2b906df0bd0b0680c30`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| glm45-air-ik_llama.cpp | raider-windows | windows-11-native | ik_llama.cpp | glm45-air | succeeded |
| glm45-air-koboldcpp | raider-windows | windows-11-native | koboldcpp | glm45-air | succeeded |
| glm45-air-llama.cpp | raider-windows | windows-11-native | llama.cpp | glm45-air | succeeded |
| glm45-air-lmstudio | raider-windows | windows-11-native | lmstudio | glm45-air | succeeded |
| glm45-air-ollama | raider-windows | windows-11-native | ollama | glm45-air | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | glm45-air | coding | 9 | 0 | 3/9 | unavailable | 16.38 | 12.6 | `c21d08217834` |
| ik_llama.cpp | glm45-air | math | 9 | 0 | 3/9 | unavailable | 51.86 | 12.44 | `c21d08217834` |
| ik_llama.cpp | glm45-air | reasoning | 9 | 0 | 3/9 | unavailable | 42.83 | 12.53 | `c21d08217834` |
| koboldcpp | glm45-air | coding | 9 | 0 | 3/9 | unavailable | 10.81 | 13.54 | `dce5411f982c` |
| koboldcpp | glm45-air | math | 9 | 0 | 3/9 | unavailable | 38.32 | 13.13 | `dce5411f982c` |
| koboldcpp | glm45-air | reasoning | 9 | 0 | 3/9 | unavailable | 36.9 | 13.31 | `dce5411f982c` |
| llama.cpp | glm45-air | coding | 9 | 0 | 3/9 | unavailable | 26.62 | 13.75 | `25ccaa04274f` |
| llama.cpp | glm45-air | math | 9 | 0 | 0/9 | unavailable | 54.35 | 13.23 | `25ccaa04274f` |
| llama.cpp | glm45-air | reasoning | 9 | 0 | 3/9 | unavailable | 37.62 | 13.56 | `25ccaa04274f` |
| lmstudio | glm45-air | coding | 9 | 0 | 3/9 | unavailable | 12.24 | 12.17 | `1bf6aee4763f` |
| lmstudio | glm45-air | math | 9 | 0 | 0/9 | unavailable | 50.63 | 11.76 | `1bf6aee4763f` |
| lmstudio | glm45-air | reasoning | 9 | 0 | 3/9 | unavailable | 64.89 | 11.63 | `1bf6aee4763f` |
| ollama | glm45-air | coding | 9 | 0 | 3/9 | unavailable | 10.37 | 14.37 | `c0b9eb6e4e0e` |
| ollama | glm45-air | math | 9 | 0 | 0/9 | unavailable | 44.43 | 13.48 | `c0b9eb6e4e0e` |
| ollama | glm45-air | reasoning | 9 | 0 | 3/9 | unavailable | 41.84 | 13.7 | `c0b9eb6e4e0e` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261218T043239Z-5f9b8737-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
