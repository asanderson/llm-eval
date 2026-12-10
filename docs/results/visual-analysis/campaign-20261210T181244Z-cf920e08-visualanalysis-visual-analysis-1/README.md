# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-lmstudio-vis-gemma3-12b-20261210-131214`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| lmstudio-gemma3-12b-json | false | 5 | 10 | 1 | 1 | 1 |
| lmstudio-gemma3-12b | false | 5 | 10 | 0 | 0 | 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-gemma3-12b | raider-windows | windows-11-native | lmstudio | gemma3-12b | succeeded |
| lmstudio-gemma3-12b-json | raider-windows | windows-11-native | lmstudio | gemma3-12b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | gemma3-12b | chart | 2 | 0 | 0/2 | unavailable | 0.7017 | 58.43 | `bb6fc5fed624` |
| lmstudio | gemma3-12b | counting | 2 | 0 | 0/2 | unavailable | 0.4313 | 51.01 | `bb6fc5fed624` |
| lmstudio | gemma3-12b | ocr | 2 | 0 | 0/2 | unavailable | 0.4209 | 52.27 | `bb6fc5fed624` |
| lmstudio | gemma3-12b | sequence | 2 | 0 | 0/2 | unavailable | 0.9573 | 51.19 | `bb6fc5fed624` |
| lmstudio | gemma3-12b | spatial | 2 | 0 | 0/2 | unavailable | 0.5948 | 55.48 | `bb6fc5fed624` |
| lmstudio | gemma3-12b-json | chart | 2 | 0 | 2/2 | unavailable | 0.6594 | 62.17 | `78d5726b40ce` |
| lmstudio | gemma3-12b-json | counting | 2 | 0 | 2/2 | unavailable | 0.4085 | 53.87 | `78d5726b40ce` |
| lmstudio | gemma3-12b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.4087 | 53.83 | `78d5726b40ce` |
| lmstudio | gemma3-12b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.8954 | 54.73 | `78d5726b40ce` |
| lmstudio | gemma3-12b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.5529 | 59.69 | `78d5726b40ce` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
