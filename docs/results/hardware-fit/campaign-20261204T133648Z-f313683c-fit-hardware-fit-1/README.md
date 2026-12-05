# hardware-fit results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `fit-gpt-oss-20b`. Experiment run: `fit-hardware-fit-1`. Measured code: `67b4a1b981e645953478a21d94fc5eb5fd7b308b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](hardware-fit-summary.json)

## Hardware fit evidence

| Job | Classification | Failure stage and reason | Configured window | Observed prompt tokens | Counted / measured | Peak headroom (MiB) |
|---|---|---|---:|---:|---:|---:|
| fit-hardware-fit-1-6606b76c7d4d | backend confirmed | — | 4096 | 79–103 | 27 / 27 | 9639.0 |
| fit-hardware-fit-1-8587148155bf | backend confirmed | — | 4096 | 33–57 | 27 / 27 | 9059.0 |
| fit-hardware-fit-1-ac8e9fc2194f | telemetry consistent | — | 4096 | 79–103 | 27 / 27 | 9628.0 |

### Frozen VRAM predictions by runtime

| Runtime | Matched / attempts | False fits / assessed predicted fits | Headroom error pairs | Mean error (MiB) | Mean absolute error (MiB) |
|---|---:|---:|---:|---:|---:|
| koboldcpp 1.125.1 | 0 / 1 | 0 / 0 | 0 | — | — |
| lmstudio 0.4.29+2 | 0 / 1 | 0 / 0 | 0 | — | — |
| ollama 0.40.21 | 0 / 1 | 0 / 0 | 0 | — | — |

Headroom error equals observed minus predicted after-reserve headroom. False fits require a measured capacity or placement failure. Only backend-confirmed passes and attributable failures enter the assessed denominator.

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| gpt-oss-20b-mxfp4-koboldcpp | raider-windows | windows-11-native | koboldcpp | gpt-oss-20b-mxfp4 | succeeded |
| gpt-oss-20b-mxfp4-lmstudio | raider-windows | windows-11-native | lmstudio | gpt-oss-20b-mxfp4 | succeeded |
| gpt-oss-20b-mxfp4-ollama | raider-windows | windows-11-native | ollama | gpt-oss-20b-mxfp4 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | gpt-oss-20b-mxfp4 | coding | 9 | 0 | 6/9 | unavailable | 0.575 | 3.578 | `8587148155bf` |
| koboldcpp | gpt-oss-20b-mxfp4 | math | 9 | 0 | 6/9 | unavailable | 0.5752 | 3.484 | `8587148155bf` |
| koboldcpp | gpt-oss-20b-mxfp4 | reasoning | 9 | 0 | 3/9 | unavailable | 0.5733 | 5.253 | `8587148155bf` |
| lmstudio | gpt-oss-20b-mxfp4 | coding | 9 | 0 | 9/9 | unavailable | 0.4779 | 169.5 | `ac8e9fc2194f` |
| lmstudio | gpt-oss-20b-mxfp4 | math | 9 | 0 | 9/9 | unavailable | 0.436 | 168.6 | `ac8e9fc2194f` |
| lmstudio | gpt-oss-20b-mxfp4 | reasoning | 9 | 0 | 6/9 | unavailable | 1.09 | 175.5 | `ac8e9fc2194f` |
| ollama | gpt-oss-20b-mxfp4 | coding | 9 | 0 | 9/9 | unavailable | 0.4244 | 183.7 | `6606b76c7d4d` |
| ollama | gpt-oss-20b-mxfp4 | math | 9 | 0 | 9/9 | unavailable | 0.2729 | 171.7 | `6606b76c7d4d` |
| ollama | gpt-oss-20b-mxfp4 | reasoning | 9 | 0 | 6/9 | unavailable | 0.8309 | 186.4 | `6606b76c7d4d` |

![Request latency](../../../../diagrams/results/hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
