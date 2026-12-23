# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-llama.cpp-muse-glimmer-1.5-30b-effort-low-20261223t211907z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| llama.cpp-muse-glimmer-1.5-30b-effort-low | false | 5 | 10 | 1 | 1 | 1 |
| llama.cpp-muse-glimmer-1.5-30b-effort-low-json | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-muse-glimmer-1.5-30b-effort-low | raider-windows | windows-11-native | llama.cpp | muse-glimmer-1.5-30b-effort-low | succeeded |
| llama.cpp-muse-glimmer-1.5-30b-effort-low-json | raider-windows | windows-11-native | llama.cpp | muse-glimmer-1.5-30b-effort-low-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | muse-glimmer-1.5-30b-effort-low | chart | 2 | 0 | 2/2 | unavailable | 2.704 | 37.72 | `52549a0b2e13` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low | counting | 2 | 0 | 2/2 | unavailable | 2.611 | 37.92 | `52549a0b2e13` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low | ocr | 2 | 0 | 2/2 | unavailable | 1.963 | 36.67 | `52549a0b2e13` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low | sequence | 2 | 0 | 2/2 | unavailable | 3.693 | 35.2 | `52549a0b2e13` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low | spatial | 2 | 0 | 2/2 | unavailable | 2.695 | 37.47 | `52549a0b2e13` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low-json | chart | 2 | 0 | 2/2 | unavailable | 2.711 | 37.63 | `f4d2f6cb0cf4` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low-json | counting | 2 | 0 | 2/2 | unavailable | 2.612 | 37.9 | `f4d2f6cb0cf4` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low-json | ocr | 2 | 0 | 2/2 | unavailable | 1.958 | 36.78 | `f4d2f6cb0cf4` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low-json | sequence | 2 | 0 | 2/2 | unavailable | 3.701 | 35.13 | `f4d2f6cb0cf4` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low-json | spatial | 2 | 0 | 2/2 | unavailable | 2.692 | 37.51 | `f4d2f6cb0cf4` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261223T211935Z-9d9fa780-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
