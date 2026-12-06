# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-lmstudio-vis-nemotron3-33b-20261206-164605`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `789c2d8012207d126e665c4d4fbf3922ce76cb4f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| lmstudio-nemotron3-33b | false | 5 | 10 | 0.8 | 0.8571 | 0.8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-nemotron3-33b | raider-windows | windows-11-native | lmstudio | nemotron3-33b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | nemotron3-33b | chart | 2 | 0 | 2/2 | unavailable | 1.528 | 21.6 | `36db5cee16b5` |
| lmstudio | nemotron3-33b | counting | 2 | 0 | 2/2 | unavailable | 1.085 | 21.19 | `36db5cee16b5` |
| lmstudio | nemotron3-33b | ocr | 2 | 0 | 2/2 | unavailable | 1.024 | 21.49 | `36db5cee16b5` |
| lmstudio | nemotron3-33b | sequence | 2 | 0 | 2/2 | unavailable | 1.838 | 21.22 | `36db5cee16b5` |
| lmstudio | nemotron3-33b | spatial | 2 | 0 | 0/2 | unavailable | 1.298 | 21.57 | `36db5cee16b5` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261206T214702Z-c9987d16-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
