# decision-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `decision-models-raider-windows-dec1205`. Experiment run: `routing-decision-models-1`. Measured code: `b05e2132cbc26914539c838d249f9e28118856b7`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](decision-models-summary.json)

## Pooled decision scores

Scores use the first measured request per unique task. Timing includes all measured repetitions. [Confusion, per-class recall, calibration and coverage](decision-models-summary.json)

| Case | Unique tasks | Measured requests | Accuracy | Macro-F1 | Mean Brier | Probability-bearing tasks |
|---|---:|---:|---:|---:|---:|---:|
| ollama-nimble-v3 | 2 | 6 | 1 | 1 | 9.357e-09 | 2 |
| ollama-laya | 2 | 6 | 1 | 1 | 0.08406 | 2 |
| ollama-tev1 | 2 | 6 | 1 | 1 | 0.0009268 | 2 |
| ollama-nimble | 2 | 6 | 1 | 1 | 5.29e-05 | 2 |
| ollama-clef-flash | 2 | 6 | 1 | 1 | 0.0004058 | 2 |
| ollama-d1 | 2 | 6 | 1 | 1 | 0.002933 | 2 |
| ollama-kev-4b-q8-0 | 2 | 6 | 1 | 1 | 0.06984 | 2 |
| ollama-kev-9b-q8-0 | 2 | 6 | 1 | 1 | 0.01813 | 2 |
| ollama-pplx-decider | 2 | 6 | 1 | 1 | 9.009e-06 | 2 |
| ollama-d1-omni | 2 | 6 | 1 | 1 | 0.09293 | 2 |
| ollama-clef | 2 | 6 | 1 | 1 | 9.63e-05 | 2 |
| ollama-d3-9b-q8-0 | 2 | 6 | 1 | 1 | 7.294e-06 | 2 |
| ollama-d3-4b-q8-0 | 2 | 6 | 1 | 1 | 6.656e-07 | 2 |
| ollama-tev1-0.8b | 2 | 6 | 1 | 1 | 0.0179 | 2 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-clef-flash | raider-windows | windows-11-native | ollama | llm-eval-clef-flash:locked | succeeded |
| ollama-clef | raider-windows | windows-11-native | ollama | llm-eval-clef:locked | succeeded |
| ollama-d1-omni | raider-windows | windows-11-native | ollama | llm-eval-d1-omni:locked | succeeded |
| ollama-d1 | raider-windows | windows-11-native | ollama | llm-eval-d1:locked | succeeded |
| ollama-d3-4b-q8-0 | raider-windows | windows-11-native | ollama | llm-eval-d3-4b-q8-0:locked | succeeded |
| ollama-d3-9b-q8-0 | raider-windows | windows-11-native | ollama | llm-eval-d3-9b-q8-0:locked | succeeded |
| ollama-kev-4b-q8-0 | raider-windows | windows-11-native | ollama | llm-eval-kev-4b-q8-0:locked | succeeded |
| ollama-kev-9b-q8-0 | raider-windows | windows-11-native | ollama | llm-eval-kev-9b-q8-0:locked | succeeded |
| ollama-laya | raider-windows | windows-11-native | ollama | llm-eval-laya:locked | succeeded |
| ollama-nimble-v3 | raider-windows | windows-11-native | ollama | llm-eval-nimble-v3:locked | succeeded |
| ollama-nimble | raider-windows | windows-11-native | ollama | llm-eval-nimble:locked | succeeded |
| ollama-pplx-decider | raider-windows | windows-11-native | ollama | llm-eval-pplx-decider:locked | succeeded |
| ollama-tev1-0.8b | raider-windows | windows-11-native | ollama | llm-eval-tev1-0.8b:locked | succeeded |
| ollama-tev1 | raider-windows | windows-11-native | ollama | llm-eval-tev1:locked | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | llm-eval-clef-flash:locked | coding | 3 | 0 | unavailable | 1 | 0.1659 | unavailable | `53692552efaa` |
| ollama | llm-eval-clef-flash:locked | math | 3 | 0 | unavailable | 1 | 0.1771 | unavailable | `53692552efaa` |
| ollama | llm-eval-clef:locked | coding | 3 | 0 | unavailable | 1 | 0.477 | unavailable | `a1e2ba931f57` |
| ollama | llm-eval-clef:locked | math | 3 | 0 | unavailable | 1 | 0.4707 | unavailable | `a1e2ba931f57` |
| ollama | llm-eval-d1-omni:locked | coding | 3 | 0 | unavailable | 1 | 0.01547 | unavailable | `90cc75dfb194` |
| ollama | llm-eval-d1-omni:locked | math | 3 | 0 | unavailable | 1 | 0.01457 | unavailable | `90cc75dfb194` |
| ollama | llm-eval-d1:locked | coding | 3 | 0 | unavailable | 1 | 0.01556 | unavailable | `5ade21e0220c` |
| ollama | llm-eval-d1:locked | math | 3 | 0 | unavailable | 1 | 0.01963 | unavailable | `5ade21e0220c` |
| ollama | llm-eval-d3-4b-q8-0:locked | coding | 3 | 0 | unavailable | 1 | 0.03563 | unavailable | `b292eafaafa5` |
| ollama | llm-eval-d3-4b-q8-0:locked | math | 3 | 0 | unavailable | 1 | 0.03312 | unavailable | `b292eafaafa5` |
| ollama | llm-eval-d3-9b-q8-0:locked | coding | 3 | 0 | unavailable | 1 | 0.06016 | unavailable | `abe4b38f4468` |
| ollama | llm-eval-d3-9b-q8-0:locked | math | 3 | 0 | unavailable | 1 | 0.06123 | unavailable | `abe4b38f4468` |
| ollama | llm-eval-kev-4b-q8-0:locked | coding | 3 | 0 | unavailable | 1 | 0.0263 | unavailable | `5ef4489def37` |
| ollama | llm-eval-kev-4b-q8-0:locked | math | 3 | 0 | unavailable | 1 | 0.02711 | unavailable | `5ef4489def37` |
| ollama | llm-eval-kev-9b-q8-0:locked | coding | 3 | 0 | unavailable | 1 | 0.04527 | unavailable | `74eb85d60232` |
| ollama | llm-eval-kev-9b-q8-0:locked | math | 3 | 0 | unavailable | 1 | 0.02862 | unavailable | `74eb85d60232` |
| ollama | llm-eval-laya:locked | coding | 3 | 0 | unavailable | 1 | 0.01734 | unavailable | `092a8887aaae` |
| ollama | llm-eval-laya:locked | math | 3 | 0 | unavailable | 1 | 0.0146 | unavailable | `092a8887aaae` |
| ollama | llm-eval-nimble-v3:locked | coding | 3 | 0 | unavailable | 1 | 0.06418 | unavailable | `03dec26b1639` |
| ollama | llm-eval-nimble-v3:locked | math | 3 | 0 | unavailable | 1 | 0.0513 | unavailable | `03dec26b1639` |
| ollama | llm-eval-nimble:locked | coding | 3 | 0 | unavailable | 1 | 0.05293 | unavailable | `389a241fd7b8` |
| ollama | llm-eval-nimble:locked | math | 3 | 0 | unavailable | 1 | 0.05086 | unavailable | `389a241fd7b8` |
| ollama | llm-eval-pplx-decider:locked | coding | 3 | 0 | unavailable | 1 | 0.1105 | unavailable | `7e8302fbb63e` |
| ollama | llm-eval-pplx-decider:locked | math | 3 | 0 | unavailable | 1 | 0.1335 | unavailable | `7e8302fbb63e` |
| ollama | llm-eval-tev1-0.8b:locked | coding | 3 | 0 | unavailable | 1 | 0.02702 | unavailable | `e1434f47a6fe` |
| ollama | llm-eval-tev1-0.8b:locked | math | 3 | 0 | unavailable | 1 | 0.01543 | unavailable | `e1434f47a6fe` |
| ollama | llm-eval-tev1:locked | coding | 3 | 0 | unavailable | 1 | 0.04654 | unavailable | `25eff864a7d1` |
| ollama | llm-eval-tev1:locked | math | 3 | 0 | unavailable | 1 | 0.04335 | unavailable | `25eff864a7d1` |

![Request latency](../../../../diagrams/results/decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
