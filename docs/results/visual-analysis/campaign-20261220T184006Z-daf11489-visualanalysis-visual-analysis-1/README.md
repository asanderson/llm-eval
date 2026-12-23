# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-llama.cpp-medgemma2-e4b-20261220t183953z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `cd968b198643351eeb631baa357853f978e3c315`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| llama.cpp-medgemma2-e4b-json | false | 5 | 10 | 1 | 1 | 1 |
| llama.cpp-medgemma2-e4b | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-medgemma2-e4b | raider-windows | windows-11-native | llama.cpp | medgemma2-e4b | succeeded |
| llama.cpp-medgemma2-e4b-json | raider-windows | windows-11-native | llama.cpp | medgemma2-e4b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | medgemma2-e4b | chart | 2 | 0 | 2/2 | unavailable | 0.371 | 72.87 | `e83a72b645ea` |
| llama.cpp | medgemma2-e4b | counting | 2 | 0 | 2/2 | unavailable | 0.3641 | 47.36 | `e83a72b645ea` |
| llama.cpp | medgemma2-e4b | ocr | 2 | 0 | 2/2 | unavailable | 0.3303 | 52.65 | `e83a72b645ea` |
| llama.cpp | medgemma2-e4b | sequence | 2 | 0 | 2/2 | unavailable | 0.4999 | 77.78 | `e83a72b645ea` |
| llama.cpp | medgemma2-e4b | spatial | 2 | 0 | 2/2 | unavailable | 0.3806 | 55.31 | `e83a72b645ea` |
| llama.cpp | medgemma2-e4b-json | chart | 2 | 0 | 2/2 | unavailable | 0.4789 | 89.49 | `9a5cd540d01d` |
| llama.cpp | medgemma2-e4b-json | counting | 2 | 0 | 2/2 | unavailable | 0.3572 | 81.42 | `9a5cd540d01d` |
| llama.cpp | medgemma2-e4b-json | ocr | 2 | 0 | 2/2 | unavailable | 1.668 | 119 | `9a5cd540d01d` |
| llama.cpp | medgemma2-e4b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.4241 | 115.6 | `9a5cd540d01d` |
| llama.cpp | medgemma2-e4b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.5523 | 63.81 | `9a5cd540d01d` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261220T184006Z-daf11489-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
