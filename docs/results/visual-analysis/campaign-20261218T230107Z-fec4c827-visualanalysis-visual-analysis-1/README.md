# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-wsl-llama.cpp-granite3.2-vision-2b-20261218t230027z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| llama.cpp-granite3.2-vision-2b | false | 5 | 10 | 0.4 | 0.7857 | 0.8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-granite3.2-vision-2b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | granite3.2-vision-2b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | granite3.2-vision-2b | chart | 2 | 0 | 2/2 | unavailable | 0.1186 | 269.8 | `0035e0fb9f51` |
| llama.cpp | granite3.2-vision-2b | counting | 2 | 0 | 2/2 | unavailable | 0.08415 | 261.4 | `0035e0fb9f51` |
| llama.cpp | granite3.2-vision-2b | ocr | 2 | 0 | 0/2 | unavailable | 0.09626 | 259.7 | `0035e0fb9f51` |
| llama.cpp | granite3.2-vision-2b | sequence | 2 | 0 | 0/2 | unavailable | 0.1715 | 233.2 | `0035e0fb9f51` |
| llama.cpp | granite3.2-vision-2b | spatial | 2 | 0 | 0/2 | unavailable | 0.09937 | 261.7 | `0035e0fb9f51` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261218T230107Z-fec4c827-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
