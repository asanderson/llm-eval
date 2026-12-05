# hardware-fit results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `fit-medgemma2-e4b`. Experiment run: `fit-hardware-fit-1`. Measured code: `67b4a1b981e645953478a21d94fc5eb5fd7b308b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](hardware-fit-summary.json)

## Hardware fit evidence

| Job | Classification | Failure stage and reason | Configured window | Observed prompt tokens | Counted / measured | Peak headroom (MiB) |
|---|---|---|---:|---:|---:|---:|
| fit-hardware-fit-1-aa2ebcbf6f59 | inconclusive | fit_check / gpu_use_below_weights | 4096 | 30–53 | 27 / 27 | 15802.0 |
| fit-hardware-fit-1-c80026de3b59 | inconclusive | fit_check / gpu_use_below_weights | 4096 | 23–46 | 27 / 27 | 15096.0 |
| fit-hardware-fit-1-02af95d1512b | inconclusive | fit_check / gpu_use_below_weights | 4096 | 30–53 | 27 / 27 | 15804.0 |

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
| medgemma2-e4b-q8_0-koboldcpp | raider-windows | windows-11-native | koboldcpp | medgemma2-e4b-q8_0 | failed |
| medgemma2-e4b-q8_0-lmstudio | raider-windows | windows-11-native | lmstudio | medgemma2-e4b-q8_0 | failed |
| medgemma2-e4b-q8_0-ollama | raider-windows | windows-11-native | ollama | medgemma2-e4b-q8_0 | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | medgemma2-e4b-q8_0 | coding | 9 | 0 | 3/9 | unavailable | 0.5841 | 18.83 | `c80026de3b59` |
| koboldcpp | medgemma2-e4b-q8_0 | math | 9 | 0 | 0/9 | unavailable | 1.564 | 80.57 | `c80026de3b59` |
| koboldcpp | medgemma2-e4b-q8_0 | reasoning | 9 | 0 | 3/9 | unavailable | 1.206 | 77.13 | `c80026de3b59` |
| lmstudio | medgemma2-e4b-q8_0 | coding | 9 | 0 | 6/9 | unavailable | 1.83 | 107.1 | `02af95d1512b` |
| lmstudio | medgemma2-e4b-q8_0 | math | 9 | 0 | 9/9 | unavailable | 2.126 | 106.8 | `02af95d1512b` |
| lmstudio | medgemma2-e4b-q8_0 | reasoning | 9 | 0 | 3/9 | unavailable | 1.962 | 107 | `02af95d1512b` |
| ollama | medgemma2-e4b-q8_0 | coding | 9 | 0 | 6/9 | unavailable | 1.881 | 111.4 | `aa2ebcbf6f59` |
| ollama | medgemma2-e4b-q8_0 | math | 9 | 0 | 9/9 | unavailable | 2.019 | 111.1 | `aa2ebcbf6f59` |
| ollama | medgemma2-e4b-q8_0 | reasoning | 9 | 0 | 3/9 | unavailable | 1.65 | 110.5 | `aa2ebcbf6f59` |

![Request latency](../../../../diagrams/results/hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
