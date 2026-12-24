# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-ik_llama.cpp-gemma3-27b-20261223t120729z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `5c8c68d22e132bf2867f1eca803b9f1db6061709`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| ik_llama.cpp-gemma3-27b-json | false | 5 | 10 | 1 | 1 | 1 |
| ik_llama.cpp-gemma3-27b | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-gemma3-27b | raider-windows | windows-11-native | ik_llama.cpp | gemma3-27b | succeeded |
| ik_llama.cpp-gemma3-27b-json | raider-windows | windows-11-native | ik_llama.cpp | gemma3-27b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | gemma3-27b | chart | 2 | 0 | 2/2 | unavailable | 0.7691 | 32.5 | `d2f99c9c5a13` |
| ik_llama.cpp | gemma3-27b | counting | 2 | 0 | 2/2 | unavailable | 0.5266 | 32.29 | `d2f99c9c5a13` |
| ik_llama.cpp | gemma3-27b | ocr | 2 | 0 | 2/2 | unavailable | 0.5261 | 32.31 | `d2f99c9c5a13` |
| ik_llama.cpp | gemma3-27b | sequence | 2 | 0 | 2/2 | unavailable | 1.089 | 31.24 | `d2f99c9c5a13` |
| ik_llama.cpp | gemma3-27b | spatial | 2 | 0 | 2/2 | unavailable | 0.6491 | 32.36 | `d2f99c9c5a13` |
| ik_llama.cpp | gemma3-27b-json | chart | 2 | 0 | 2/2 | unavailable | 0.7947 | 31.46 | `775b42df101f` |
| ik_llama.cpp | gemma3-27b-json | counting | 2 | 0 | 2/2 | unavailable | 0.5549 | 30.64 | `775b42df101f` |
| ik_llama.cpp | gemma3-27b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.5536 | 30.71 | `775b42df101f` |
| ik_llama.cpp | gemma3-27b-json | sequence | 2 | 0 | 2/2 | unavailable | 1.12 | 30.37 | `775b42df101f` |
| ik_llama.cpp | gemma3-27b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.6657 | 31.54 | `775b42df101f` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261223T120746Z-01cbfe6e-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
