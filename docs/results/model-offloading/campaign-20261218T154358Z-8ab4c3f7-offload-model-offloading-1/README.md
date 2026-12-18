# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-qwen35-35b-moe-nospec`. Experiment run: `offload-model-offloading-1`. Measured code: `d1fb06ce39eb9cd82b22f2b906df0bd0b0680c30`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| qwen35-35b-moe-lmstudio | raider-windows | windows-11-native | lmstudio | qwen35-35b-moe | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | qwen35-35b-moe | coding | 9 | 0 | 6/9 | unavailable | 14.23 | 28.9 | `dccf5345b081` |
| lmstudio | qwen35-35b-moe | math | 9 | 0 | 9/9 | unavailable | 10.75 | 28.93 | `dccf5345b081` |
| lmstudio | qwen35-35b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 11.45 | 28.74 | `dccf5345b081` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261218T154358Z-8ab4c3f7-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
