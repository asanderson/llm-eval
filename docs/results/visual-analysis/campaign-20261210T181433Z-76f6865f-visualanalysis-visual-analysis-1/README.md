# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-lmstudio-vis-gemma4-31b-20261210-131347`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| lmstudio-gemma4-31b | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-gemma4-31b | raider-windows | windows-11-native | lmstudio | gemma4-31b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | gemma4-31b | chart | 2 | 0 | 2/2 | unavailable | 0.9308 | 26.86 | `f7c3caf1531d` |
| lmstudio | gemma4-31b | counting | 2 | 0 | 2/2 | unavailable | 0.6769 | 25.12 | `f7c3caf1531d` |
| lmstudio | gemma4-31b | ocr | 2 | 0 | 2/2 | unavailable | 0.677 | 25.11 | `f7c3caf1531d` |
| lmstudio | gemma4-31b | sequence | 2 | 0 | 2/2 | unavailable | 1.343 | 25.31 | `f7c3caf1531d` |
| lmstudio | gemma4-31b | spatial | 2 | 0 | 2/2 | unavailable | 0.818 | 25.67 | `f7c3caf1531d` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261210T181433Z-76f6865f-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
