# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-inkling2-mini-26b`. Experiment run: `offload-model-offloading-1`. Measured code: `d1fb06ce39eb9cd82b22f2b906df0bd0b0680c30`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| inkling2-mini-26b-ik_llama.cpp | raider-windows | windows-11-native | ik_llama.cpp | inkling2-mini-26b | succeeded |
| inkling2-mini-26b-koboldcpp | raider-windows | windows-11-native | koboldcpp | inkling2-mini-26b | succeeded |
| inkling2-mini-26b-llama.cpp | raider-windows | windows-11-native | llama.cpp | inkling2-mini-26b | succeeded |
| inkling2-mini-26b-lmstudio | raider-windows | windows-11-native | lmstudio | inkling2-mini-26b | succeeded |
| inkling2-mini-26b-ollama | raider-windows | windows-11-native | ollama | inkling2-mini-26b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | inkling2-mini-26b | coding | 9 | 0 | 9/9 | unavailable | 3.033 | 29.35 | `88d9fa6a9dde` |
| ik_llama.cpp | inkling2-mini-26b | math | 9 | 0 | 9/9 | unavailable | 2.266 | 28.59 | `88d9fa6a9dde` |
| ik_llama.cpp | inkling2-mini-26b | reasoning | 9 | 0 | 9/9 | unavailable | 4.323 | 31.46 | `88d9fa6a9dde` |
| koboldcpp | inkling2-mini-26b | coding | 9 | 0 | 9/9 | unavailable | 11.44 | 7.519 | `8ae344a3999b` |
| koboldcpp | inkling2-mini-26b | math | 9 | 0 | 9/9 | unavailable | 8.856 | 6.836 | `8ae344a3999b` |
| koboldcpp | inkling2-mini-26b | reasoning | 9 | 0 | 9/9 | unavailable | 17.41 | 7.209 | `8ae344a3999b` |
| llama.cpp | inkling2-mini-26b | coding | 9 | 0 | 9/9 | unavailable | 10.92 | 8.062 | `44dca7f51f77` |
| llama.cpp | inkling2-mini-26b | math | 9 | 0 | 9/9 | unavailable | 8.462 | 8.01 | `44dca7f51f77` |
| llama.cpp | inkling2-mini-26b | reasoning | 9 | 0 | 9/9 | unavailable | 18 | 8.17 | `44dca7f51f77` |
| lmstudio | inkling2-mini-26b | coding | 9 | 0 | 9/9 | unavailable | 11.15 | 7.845 | `43d615bb4763` |
| lmstudio | inkling2-mini-26b | math | 9 | 0 | 9/9 | unavailable | 8.51 | 7.887 | `43d615bb4763` |
| lmstudio | inkling2-mini-26b | reasoning | 9 | 0 | 9/9 | unavailable | 19.36 | 7.937 | `43d615bb4763` |
| ollama | inkling2-mini-26b | coding | 9 | 0 | 9/9 | unavailable | 10.7 | 8.321 | `0846483be630` |
| ollama | inkling2-mini-26b | math | 9 | 0 | 9/9 | unavailable | 7.226 | 8.33 | `0846483be630` |
| ollama | inkling2-mini-26b | reasoning | 9 | 0 | 9/9 | unavailable | 18.49 | 8.349 | `0846483be630` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261218T070702Z-bcd806b0-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
