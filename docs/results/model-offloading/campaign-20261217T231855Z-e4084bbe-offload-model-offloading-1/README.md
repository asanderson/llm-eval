# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-muse-glimmer-30b`. Experiment run: `offload-model-offloading-1`. Measured code: `d1fb06ce39eb9cd82b22f2b906df0bd0b0680c30`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| muse-glimmer-30b-ik_llama.cpp | raider-windows | windows-11-native | ik_llama.cpp | muse-glimmer-30b | succeeded |
| muse-glimmer-30b-koboldcpp | raider-windows | windows-11-native | koboldcpp | muse-glimmer-30b | succeeded |
| muse-glimmer-30b-llama.cpp | raider-windows | windows-11-native | llama.cpp | muse-glimmer-30b | succeeded |
| muse-glimmer-30b-lmstudio | raider-windows | windows-11-native | lmstudio | muse-glimmer-30b | succeeded |
| muse-glimmer-30b-ollama | raider-windows | windows-11-native | ollama | muse-glimmer-30b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | muse-glimmer-30b | coding | 9 | 0 | 0/9 | unavailable | 32.32 | 3.868 | `7f0b8df23ca0` |
| ik_llama.cpp | muse-glimmer-30b | math | 9 | 0 | 0/9 | unavailable | 26.64 | 3.861 | `7f0b8df23ca0` |
| ik_llama.cpp | muse-glimmer-30b | reasoning | 9 | 0 | 0/9 | unavailable | 44.66 | 3.921 | `7f0b8df23ca0` |
| koboldcpp | muse-glimmer-30b | coding | 9 | 0 | 9/9 | unavailable | 0.7153 | 2.923 | `1cdda96dd020` |
| koboldcpp | muse-glimmer-30b | math | 9 | 0 | 6/9 | unavailable | 0.7222 | 2.821 | `1cdda96dd020` |
| koboldcpp | muse-glimmer-30b | reasoning | 9 | 0 | 3/9 | unavailable | 0.7183 | 2.932 | `1cdda96dd020` |
| llama.cpp | muse-glimmer-30b | coding | 9 | 0 | 9/9 | unavailable | 29.56 | 4.228 | `1c5cf8aca76f` |
| llama.cpp | muse-glimmer-30b | math | 9 | 0 | 9/9 | unavailable | 21.99 | 4.23 | `1c5cf8aca76f` |
| llama.cpp | muse-glimmer-30b | reasoning | 9 | 0 | 6/9 | unavailable | 43.6 | 4.248 | `1c5cf8aca76f` |
| lmstudio | muse-glimmer-30b | coding | 9 | 0 | 9/9 | unavailable | 39.85 | 3.202 | `8b6c78ec4977` |
| lmstudio | muse-glimmer-30b | math | 9 | 0 | 9/9 | unavailable | 29.34 | 3.165 | `8b6c78ec4977` |
| lmstudio | muse-glimmer-30b | reasoning | 9 | 0 | 6/9 | unavailable | 61.95 | 3.18 | `8b6c78ec4977` |
| ollama | muse-glimmer-30b | coding | 9 | 0 | 9/9 | unavailable | 30.86 | 4.147 | `644ff6254d23` |
| ollama | muse-glimmer-30b | math | 9 | 0 | 9/9 | unavailable | 22.48 | 4.137 | `644ff6254d23` |
| ollama | muse-glimmer-30b | reasoning | 9 | 0 | 6/9 | unavailable | 47.44 | 4.151 | `644ff6254d23` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261217T231855Z-e4084bbe-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
