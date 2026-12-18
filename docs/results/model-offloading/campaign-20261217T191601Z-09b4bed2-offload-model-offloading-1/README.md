# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-laguna-xs21`. Experiment run: `offload-model-offloading-1`. Measured code: `d1fb06ce39eb9cd82b22f2b906df0bd0b0680c30`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| laguna-xs21-ik_llama.cpp | raider-windows | windows-11-native | ik_llama.cpp | laguna-xs21 | succeeded |
| laguna-xs21-koboldcpp | raider-windows | windows-11-native | koboldcpp | laguna-xs21 | succeeded |
| laguna-xs21-llama.cpp | raider-windows | windows-11-native | llama.cpp | laguna-xs21 | succeeded |
| laguna-xs21-lmstudio | raider-windows | windows-11-native | lmstudio | laguna-xs21 | succeeded |
| laguna-xs21-ollama | raider-windows | windows-11-native | ollama | laguna-xs21 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | laguna-xs21 | coding | 9 | 0 | 9/9 | unavailable | 9.171 | 33.19 | `fd03f495f4bf` |
| ik_llama.cpp | laguna-xs21 | math | 9 | 0 | 6/9 | unavailable | 24.34 | 32.75 | `fd03f495f4bf` |
| ik_llama.cpp | laguna-xs21 | reasoning | 9 | 0 | 3/9 | unavailable | 11.59 | 33.22 | `fd03f495f4bf` |
| koboldcpp | laguna-xs21 | coding | 9 | 0 | 3/9 | unavailable | 0.6051 | 10.17 | `935056637371` |
| koboldcpp | laguna-xs21 | math | 9 | 0 | 0/9 | unavailable | 4.884 | 27.84 | `935056637371` |
| koboldcpp | laguna-xs21 | reasoning | 9 | 0 | 0/9 | unavailable | 1.38 | 23.91 | `935056637371` |
| llama.cpp | laguna-xs21 | coding | 9 | 0 | 9/9 | unavailable | 12.3 | 31.17 | `0befb2baf9e7` |
| llama.cpp | laguna-xs21 | math | 9 | 0 | 6/9 | unavailable | 28.42 | 30.05 | `0befb2baf9e7` |
| llama.cpp | laguna-xs21 | reasoning | 9 | 0 | 3/9 | unavailable | 12.44 | 31.34 | `0befb2baf9e7` |
| lmstudio | laguna-xs21 | coding | 9 | 0 | 9/9 | unavailable | 11.97 | 27.98 | `de7260ca9c77` |
| lmstudio | laguna-xs21 | math | 9 | 0 | 6/9 | unavailable | 29.84 | 27.11 | `de7260ca9c77` |
| lmstudio | laguna-xs21 | reasoning | 9 | 0 | 3/9 | unavailable | 13.45 | 27.95 | `de7260ca9c77` |
| ollama | laguna-xs21 | coding | 9 | 0 | 9/9 | unavailable | 11.79 | 31.65 | `2506bfe7a950` |
| ollama | laguna-xs21 | math | 9 | 0 | 9/9 | unavailable | 15.49 | 30.8 | `2506bfe7a950` |
| ollama | laguna-xs21 | reasoning | 9 | 0 | 3/9 | unavailable | 17.17 | 30.7 | `2506bfe7a950` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261217T191601Z-09b4bed2-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
