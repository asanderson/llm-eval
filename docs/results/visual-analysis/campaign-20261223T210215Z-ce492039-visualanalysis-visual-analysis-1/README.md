# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-lmstudio-vis-muse-glimmer-1.5-30b-20261223-160133`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| lmstudio-muse-glimmer-1.5-30b-json | false | 5 | 10 | 0.6 | 0.5714 | 0.6 |
| lmstudio-muse-glimmer-1.5-30b | false | 5 | 10 | 0.6 | 0.5714 | 0.6 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-muse-glimmer-1.5-30b | raider-windows | windows-11-native | lmstudio | muse-glimmer-1.5-30b | succeeded |
| lmstudio-muse-glimmer-1.5-30b-json | raider-windows | windows-11-native | lmstudio | muse-glimmer-1.5-30b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | muse-glimmer-1.5-30b | chart | 2 | 0 | 2/2 | unavailable | 4.445 | 37.35 | `9e50038ed4e6` |
| lmstudio | muse-glimmer-1.5-30b | counting | 2 | 0 | 2/2 | unavailable | 4.773 | 37.29 | `9e50038ed4e6` |
| lmstudio | muse-glimmer-1.5-30b | ocr | 2 | 0 | 2/2 | unavailable | 4.927 | 37.55 | `9e50038ed4e6` |
| lmstudio | muse-glimmer-1.5-30b | sequence | 2 | 0 | 0/2 | unavailable | 7.297 | 35.08 | `9e50038ed4e6` |
| lmstudio | muse-glimmer-1.5-30b | spatial | 2 | 0 | 0/2 | unavailable | 6.759 | 37.87 | `9e50038ed4e6` |
| lmstudio | muse-glimmer-1.5-30b-json | chart | 2 | 0 | 2/2 | unavailable | 4.612 | 35.99 | `052d814d19d2` |
| lmstudio | muse-glimmer-1.5-30b-json | counting | 2 | 0 | 2/2 | unavailable | 4.924 | 36.15 | `052d814d19d2` |
| lmstudio | muse-glimmer-1.5-30b-json | ocr | 2 | 0 | 2/2 | unavailable | 5.104 | 36.25 | `052d814d19d2` |
| lmstudio | muse-glimmer-1.5-30b-json | sequence | 2 | 0 | 0/2 | unavailable | 7.181 | 35.66 | `052d814d19d2` |
| lmstudio | muse-glimmer-1.5-30b-json | spatial | 2 | 0 | 0/2 | unavailable | 6.993 | 36.61 | `052d814d19d2` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261223T210215Z-ce492039-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
