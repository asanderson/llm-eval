# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-s7-vis-inkling-2-mini-latest-20261210-140658`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| ollama-inkling-2-mini-latest-json | false | 5 | 10 | 0.2 | 0.2857 | 0.2 |
| ollama-inkling-2-mini-latest | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-inkling-2-mini-latest | raider-windows | windows-11-native | ollama | inkling-2-mini-latest | succeeded |
| ollama-inkling-2-mini-latest-json | raider-windows | windows-11-native | ollama | inkling-2-mini-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | inkling-2-mini-latest | chart | 2 | 0 | 2/2 | unavailable | 0.783 | 144.3 | `92ce9ae40430` |
| ollama | inkling-2-mini-latest | counting | 2 | 0 | 2/2 | unavailable | 1.364 | 149.7 | `92ce9ae40430` |
| ollama | inkling-2-mini-latest | ocr | 2 | 0 | 2/2 | unavailable | 0.5678 | 151.5 | `92ce9ae40430` |
| ollama | inkling-2-mini-latest | sequence | 2 | 0 | 2/2 | unavailable | 1.214 | 138.4 | `92ce9ae40430` |
| ollama | inkling-2-mini-latest | spatial | 2 | 0 | 2/2 | unavailable | 0.8954 | 125.1 | `92ce9ae40430` |
| ollama | inkling-2-mini-latest-json | chart | 2 | 0 | 0/2 | unavailable | 0.2361 | 46.73 | `6fad52a77e1c` |
| ollama | inkling-2-mini-latest-json | counting | 2 | 0 | 0/2 | unavailable | 0.2265 | 48.61 | `6fad52a77e1c` |
| ollama | inkling-2-mini-latest-json | ocr | 2 | 0 | 0/2 | unavailable | 0.2323 | 47.38 | `6fad52a77e1c` |
| ollama | inkling-2-mini-latest-json | sequence | 2 | 0 | 2/2 | unavailable | 0.4331 | 90.1 | `6fad52a77e1c` |
| ollama | inkling-2-mini-latest-json | spatial | 2 | 0 | 0/2 | unavailable | 0.3036 | 65.9 | `6fad52a77e1c` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261210T190711Z-34916e6d-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
