# visual-analysis results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-wsl-koboldcpp-nemotron3-33b-20261218t232649z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| koboldcpp-nemotron3-33b | false | 5 | 10 | 0.2 | 0.1429 | 0.2 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| koboldcpp-nemotron3-33b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | nemotron3-33b | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | nemotron3-33b | chart | 2 | 0 | 0/2 | unavailable | 0.5444 | 71.64 | `3d09aaf966f5` |
| koboldcpp | nemotron3-33b | counting | 2 | 0 | 0/2 | unavailable | 0.5234 | 55.41 | `3d09aaf966f5` |
| koboldcpp | nemotron3-33b | ocr | 2 | 0 | 2/2 | unavailable | 1.834 | 103.1 | `3d09aaf966f5` |
| koboldcpp | nemotron3-33b | sequence | 2 | 2 | 0/2 | unavailable | unavailable | unavailable | `3d09aaf966f5` |
| koboldcpp | nemotron3-33b | spatial | 2 | 0 | 0/2 | unavailable | 0.5241 | 57.24 | `3d09aaf966f5` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261218T233131Z-5cdf1057-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
