# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-s7-nospec-vis-inkling-2-mini-latest-20261218-125035`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `26c4f2b3459801cdd3f26d063d9f2f572e8de18e`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| ollama-inkling-2-mini-latest-json | false | 5 | 10 | 0 | 0.2143 | 0 |
| ollama-inkling-2-mini-latest | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-inkling-2-mini-latest | raider-windows | windows-11-native | ollama | inkling-2-mini-latest | succeeded |
| ollama-inkling-2-mini-latest-json | raider-windows | windows-11-native | ollama | inkling-2-mini-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | inkling-2-mini-latest | chart | 2 | 0 | 2/2 | unavailable | 1.243 | 90.91 | `92ce9ae40430` |
| ollama | inkling-2-mini-latest | counting | 2 | 0 | 2/2 | unavailable | 2.152 | 94.79 | `92ce9ae40430` |
| ollama | inkling-2-mini-latest | ocr | 2 | 0 | 2/2 | unavailable | 0.9414 | 91.35 | `92ce9ae40430` |
| ollama | inkling-2-mini-latest | sequence | 2 | 0 | 2/2 | unavailable | 1.834 | 91.62 | `92ce9ae40430` |
| ollama | inkling-2-mini-latest | spatial | 2 | 0 | 2/2 | unavailable | 1.26 | 91.24 | `92ce9ae40430` |
| ollama | inkling-2-mini-latest-json | chart | 2 | 0 | 0/2 | unavailable | 0.2802 | 60.67 | `6fad52a77e1c` |
| ollama | inkling-2-mini-latest-json | counting | 2 | 0 | 0/2 | unavailable | 0.2285 | 48.15 | `6fad52a77e1c` |
| ollama | inkling-2-mini-latest-json | ocr | 2 | 0 | 0/2 | unavailable | 0.2181 | 50.55 | `6fad52a77e1c` |
| ollama | inkling-2-mini-latest-json | sequence | 2 | 0 | 0/2 | unavailable | 0.4544 | 68.23 | `6fad52a77e1c` |
| ollama | inkling-2-mini-latest-json | spatial | 2 | 0 | 0/2 | unavailable | 0.4263 | 72.73 | `6fad52a77e1c` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261218T175052Z-c50760b0-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
