# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-wsl-lmstudio-vis-qwen3.8-27b-20261223-083359`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| lmstudio-qwen3.8-27b | false | 5 | 10 | 0.4 | 0.5714 | 0.4 |
| lmstudio-qwen3.8-27b-json | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-qwen3.8-27b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | qwen3.8-27b | succeeded |
| lmstudio-qwen3.8-27b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | qwen3.8-27b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | qwen3.8-27b | chart | 2 | 0 | 2/2 | unavailable | 0.7794 | 33.36 | `2aaf2029bf62` |
| lmstudio | qwen3.8-27b | counting | 2 | 0 | 0/2 | unavailable | 0.8309 | 33.7 | `2aaf2029bf62` |
| lmstudio | qwen3.8-27b | ocr | 2 | 0 | 0/2 | unavailable | 0.6714 | 32.77 | `2aaf2029bf62` |
| lmstudio | qwen3.8-27b | sequence | 2 | 0 | 2/2 | unavailable | 1.198 | 34.23 | `2aaf2029bf62` |
| lmstudio | qwen3.8-27b | spatial | 2 | 0 | 0/2 | unavailable | 0.86 | 33.72 | `2aaf2029bf62` |
| lmstudio | qwen3.8-27b-json | chart | 2 | 0 | 2/2 | unavailable | 0.7787 | 33.39 | `d622afcb43a2` |
| lmstudio | qwen3.8-27b-json | counting | 2 | 0 | 2/2 | unavailable | 0.7184 | 32.02 | `d622afcb43a2` |
| lmstudio | qwen3.8-27b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.5586 | 30.44 | `d622afcb43a2` |
| lmstudio | qwen3.8-27b-json | sequence | 2 | 0 | 2/2 | unavailable | 1.198 | 34.22 | `d622afcb43a2` |
| lmstudio | qwen3.8-27b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.7506 | 31.98 | `d622afcb43a2` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261223T133457Z-7ac9922a-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
