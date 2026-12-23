# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-llama.cpp-medgemma2-26b-20261223t134159z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `5c8c68d22e132bf2867f1eca803b9f1db6061709`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| llama.cpp-medgemma2-26b-json | false | 5 | 10 | 1 | 1 | 1 |
| llama.cpp-medgemma2-26b | false | 5 | 10 | 0.4 | 0.2857 | 0.4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-medgemma2-26b | raider-windows | windows-11-native | llama.cpp | medgemma2-26b | succeeded |
| llama.cpp-medgemma2-26b-json | raider-windows | windows-11-native | llama.cpp | medgemma2-26b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | medgemma2-26b | chart | 2 | 0 | 0/2 | unavailable | 0.343 | 119.5 | `b53a9362a79f` |
| llama.cpp | medgemma2-26b | counting | 2 | 0 | 2/2 | unavailable | 0.1689 | 100.6 | `b53a9362a79f` |
| llama.cpp | medgemma2-26b | ocr | 2 | 0 | 2/2 | unavailable | 0.1829 | 92.95 | `b53a9362a79f` |
| llama.cpp | medgemma2-26b | sequence | 2 | 0 | 0/2 | unavailable | 0.4322 | 113.4 | `b53a9362a79f` |
| llama.cpp | medgemma2-26b | spatial | 2 | 0 | 0/2 | unavailable | 0.2891 | 114.2 | `b53a9362a79f` |
| llama.cpp | medgemma2-26b-json | chart | 2 | 0 | 2/2 | unavailable | 0.3459 | 118.5 | `2b0fb4db55c7` |
| llama.cpp | medgemma2-26b-json | counting | 2 | 0 | 2/2 | unavailable | 0.2347 | 93.8 | `2b0fb4db55c7` |
| llama.cpp | medgemma2-26b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.223 | 98.66 | `2b0fb4db55c7` |
| llama.cpp | medgemma2-26b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.4303 | 113.9 | `2b0fb4db55c7` |
| llama.cpp | medgemma2-26b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.2861 | 115.4 | `2b0fb4db55c7` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261223T134218Z-9f7d5f9f-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
