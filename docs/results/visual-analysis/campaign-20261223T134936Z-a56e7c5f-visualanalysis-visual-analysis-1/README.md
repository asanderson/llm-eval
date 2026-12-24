# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-wsl-llama.cpp-medgemma2-26b-20261223t134850z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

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
| llama.cpp-medgemma2-26b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | medgemma2-26b | succeeded |
| llama.cpp-medgemma2-26b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | medgemma2-26b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | medgemma2-26b | chart | 2 | 0 | 0/2 | unavailable | 0.34 | 120.6 | `74aceeca1d7b` |
| llama.cpp | medgemma2-26b | counting | 2 | 0 | 2/2 | unavailable | 0.1755 | 96.95 | `74aceeca1d7b` |
| llama.cpp | medgemma2-26b | ocr | 2 | 0 | 2/2 | unavailable | 0.1706 | 99.89 | `74aceeca1d7b` |
| llama.cpp | medgemma2-26b | sequence | 2 | 0 | 0/2 | unavailable | 0.4426 | 110.7 | `74aceeca1d7b` |
| llama.cpp | medgemma2-26b | spatial | 2 | 0 | 0/2 | unavailable | 0.286 | 115.4 | `74aceeca1d7b` |
| llama.cpp | medgemma2-26b-json | chart | 2 | 0 | 2/2 | unavailable | 0.3327 | 123.2 | `63964871c1e3` |
| llama.cpp | medgemma2-26b-json | counting | 2 | 0 | 2/2 | unavailable | 0.2097 | 104.9 | `63964871c1e3` |
| llama.cpp | medgemma2-26b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.2053 | 107.2 | `63964871c1e3` |
| llama.cpp | medgemma2-26b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.4317 | 113.5 | `63964871c1e3` |
| llama.cpp | medgemma2-26b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.2817 | 117.1 | `63964871c1e3` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261223T134936Z-a56e7c5f-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
