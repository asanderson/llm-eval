# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-llama.cpp-kimi-vl-a3b-thinking-2506-20261220t180756z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `cd968b198643351eeb631baa357853f978e3c315`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| llama.cpp-kimi-vl-a3b-thinking-2506 | false | 5 | 10 | 0 | 0 | 0 |
| llama.cpp-kimi-vl-a3b-thinking-2506-json | false | 5 | 10 | 0.4 | 0.5714 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-kimi-vl-a3b-thinking-2506 | raider-windows | windows-11-native | llama.cpp | kimi-vl-a3b-thinking-2506 | succeeded |
| llama.cpp-kimi-vl-a3b-thinking-2506-json | raider-windows | windows-11-native | llama.cpp | kimi-vl-a3b-thinking-2506-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | kimi-vl-a3b-thinking-2506 | chart | 2 | 0 | 0/2 | unavailable | 0.7292 | 241.4 | `8a6adfbbe517` |
| llama.cpp | kimi-vl-a3b-thinking-2506 | counting | 2 | 0 | 0/2 | unavailable | 0.4036 | 223.1 | `8a6adfbbe517` |
| llama.cpp | kimi-vl-a3b-thinking-2506 | ocr | 2 | 0 | 0/2 | unavailable | 1.106 | 231.6 | `8a6adfbbe517` |
| llama.cpp | kimi-vl-a3b-thinking-2506 | sequence | 2 | 0 | 0/2 | unavailable | 1.088 | 235.2 | `8a6adfbbe517` |
| llama.cpp | kimi-vl-a3b-thinking-2506 | spatial | 2 | 0 | 0/2 | unavailable | 0.479 | 235.9 | `8a6adfbbe517` |
| llama.cpp | kimi-vl-a3b-thinking-2506-json | chart | 2 | 0 | 0/2 | unavailable | 0.221 | 167.4 | `ed790af4d451` |
| llama.cpp | kimi-vl-a3b-thinking-2506-json | counting | 2 | 0 | 0/2 | unavailable | 0.1808 | 143.9 | `ed790af4d451` |
| llama.cpp | kimi-vl-a3b-thinking-2506-json | ocr | 2 | 0 | 0/2 | unavailable | 0.1732 | 127.4 | `ed790af4d451` |
| llama.cpp | kimi-vl-a3b-thinking-2506-json | sequence | 2 | 0 | 2/2 | unavailable | 0.2495 | 160.3 | `ed790af4d451` |
| llama.cpp | kimi-vl-a3b-thinking-2506-json | spatial | 2 | 0 | 2/2 | unavailable | 0.1815 | 143.4 | `ed790af4d451` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261220T180811Z-864465c7-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
