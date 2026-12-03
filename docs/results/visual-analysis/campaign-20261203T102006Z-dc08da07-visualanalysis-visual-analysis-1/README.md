# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-run10`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `2e83eb4ca978d47ffefcb2851166adcaa498f252`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| ollama-gemma3-12b-json | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-gemma3-12b-json | raider-windows | windows-11-native | ollama | gemma3-12b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | gemma3-12b-json | chart | 2 | 0 | 2/2 | unavailable | 0.4494 | 55.64 | `2ab761c79ff7` |
| ollama | gemma3-12b-json | counting | 2 | 0 | 2/2 | unavailable | 0.348 | 48.85 | `2ab761c79ff7` |
| ollama | gemma3-12b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.3612 | 47.06 | `2ab761c79ff7` |
| ollama | gemma3-12b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.6955 | 48.88 | `2ab761c79ff7` |
| ollama | gemma3-12b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.3955 | 53.18 | `2ab761c79ff7` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
