# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `matrix-medgemma2-26b-moe`. Experiment run: `offload-model-offloading-1`. Measured code: `67b4a1b981e645953478a21d94fc5eb5fd7b308b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| medgemma2-26b-moe-koboldcpp | raider-windows | windows-11-native | koboldcpp | medgemma2-26b-moe | succeeded |
| medgemma2-26b-moe-lmstudio | raider-windows | windows-11-native | lmstudio | medgemma2-26b-moe | succeeded |
| medgemma2-26b-moe-ollama | raider-windows | windows-11-native | ollama | medgemma2-26b-moe | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | medgemma2-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 0.5817 | 5.175 | `c552cf9ecb5f` |
| koboldcpp | medgemma2-26b-moe | math | 9 | 0 | 9/9 | unavailable | 0.5784 | 3.467 | `c552cf9ecb5f` |
| koboldcpp | medgemma2-26b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 0.5791 | 3.549 | `c552cf9ecb5f` |
| lmstudio | medgemma2-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 6.7 | 32.82 | `678e365a89fa` |
| lmstudio | medgemma2-26b-moe | math | 9 | 0 | 9/9 | unavailable | 5.5 | 32.91 | `678e365a89fa` |
| lmstudio | medgemma2-26b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 5.269 | 32.83 | `678e365a89fa` |
| ollama | medgemma2-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 4.716 | 39.42 | `84fd8f928b2a` |
| ollama | medgemma2-26b-moe | math | 9 | 0 | 9/9 | unavailable | 5.058 | 39.65 | `84fd8f928b2a` |
| ollama | medgemma2-26b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 4.526 | 39.84 | `84fd8f928b2a` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
