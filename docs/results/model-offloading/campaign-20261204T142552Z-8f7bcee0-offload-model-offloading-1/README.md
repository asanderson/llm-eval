# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `matrix-inkling2-mini-26b`. Experiment run: `offload-model-offloading-1`. Measured code: `67b4a1b981e645953478a21d94fc5eb5fd7b308b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| inkling2-mini-26b-koboldcpp | raider-windows | windows-11-native | koboldcpp | inkling2-mini-26b | succeeded |
| inkling2-mini-26b-lmstudio | raider-windows | windows-11-native | lmstudio | inkling2-mini-26b | succeeded |
| inkling2-mini-26b-ollama | raider-windows | windows-11-native | ollama | inkling2-mini-26b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | inkling2-mini-26b | coding | 9 | 0 | 0/9 | unavailable | 319.9 | 6.402 | `8ae344a3999b` |
| koboldcpp | inkling2-mini-26b | math | 9 | 0 | 9/9 | unavailable | 9.174 | 6.681 | `8ae344a3999b` |
| koboldcpp | inkling2-mini-26b | reasoning | 9 | 0 | 6/9 | unavailable | 27.01 | 6.724 | `8ae344a3999b` |
| lmstudio | inkling2-mini-26b | coding | 9 | 0 | 9/9 | unavailable | 12.33 | 7.678 | `43d615bb4763` |
| lmstudio | inkling2-mini-26b | math | 9 | 0 | 9/9 | unavailable | 10.34 | 7.541 | `43d615bb4763` |
| lmstudio | inkling2-mini-26b | reasoning | 9 | 0 | 9/9 | unavailable | 12.48 | 7.696 | `43d615bb4763` |
| ollama | inkling2-mini-26b | coding | 9 | 0 | 9/9 | unavailable | 10.87 | 8.19 | `0846483be630` |
| ollama | inkling2-mini-26b | math | 9 | 0 | 9/9 | unavailable | 7.057 | 8.36 | `0846483be630` |
| ollama | inkling2-mini-26b | reasoning | 9 | 0 | 9/9 | unavailable | 18.14 | 8.434 | `0846483be630` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
