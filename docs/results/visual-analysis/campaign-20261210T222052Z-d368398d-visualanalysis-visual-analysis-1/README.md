# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-lmstudio-vis-qwen3.8-27b-20261210-172015`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| lmstudio-qwen3.8-27b-json | false | 5 | 10 | 1 | 1 | 1 |
| lmstudio-qwen3.8-27b | false | 5 | 10 | 0.4 | 0.5714 | 0.4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-qwen3.8-27b | raider-windows | windows-11-native | lmstudio | qwen3.8-27b | succeeded |
| lmstudio-qwen3.8-27b-json | raider-windows | windows-11-native | lmstudio | qwen3.8-27b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | qwen3.8-27b | chart | 2 | 0 | 2/2 | unavailable | 0.4039 | 64.38 | `a3be8c6952d6` |
| lmstudio | qwen3.8-27b | counting | 2 | 0 | 0/2 | unavailable | 0.405 | 69.19 | `a3be8c6952d6` |
| lmstudio | qwen3.8-27b | ocr | 2 | 0 | 0/2 | unavailable | 0.3623 | 60.83 | `a3be8c6952d6` |
| lmstudio | qwen3.8-27b | sequence | 2 | 0 | 2/2 | unavailable | 0.5281 | 77.64 | `a3be8c6952d6` |
| lmstudio | qwen3.8-27b | spatial | 2 | 0 | 0/2 | unavailable | 0.4059 | 71.47 | `a3be8c6952d6` |
| lmstudio | qwen3.8-27b-json | chart | 2 | 0 | 2/2 | unavailable | 0.3986 | 65.23 | `60ef0e6bd315` |
| lmstudio | qwen3.8-27b-json | counting | 2 | 0 | 2/2 | unavailable | 0.3866 | 59.52 | `60ef0e6bd315` |
| lmstudio | qwen3.8-27b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.3155 | 53.89 | `60ef0e6bd315` |
| lmstudio | qwen3.8-27b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.5291 | 77.51 | `60ef0e6bd315` |
| lmstudio | qwen3.8-27b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.4375 | 54.87 | `60ef0e6bd315` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261210T222052Z-d368398d-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
