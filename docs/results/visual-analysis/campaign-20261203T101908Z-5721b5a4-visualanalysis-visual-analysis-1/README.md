# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-run9`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `2e83eb4ca978d47ffefcb2851166adcaa498f252`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| ollama-gemma3-12b | false | 5 | 10 | 0 | 0 | 0 |
| ollama-granite3.2-vision-2b | false | 5 | 10 | 0.4 | 0.7857 | 0.8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-gemma3-12b | raider-windows | windows-11-native | ollama | gemma3-12b | succeeded |
| ollama-granite3.2-vision-2b | raider-windows | windows-11-native | ollama | granite3.2-vision-2b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | gemma3-12b | chart | 2 | 0 | 0/2 | unavailable | 0.6586 | 62.26 | `6ae833efba7f` |
| ollama | gemma3-12b | counting | 2 | 0 | 0/2 | unavailable | 0.4577 | 61.23 | `6ae833efba7f` |
| ollama | gemma3-12b | ocr | 2 | 0 | 0/2 | unavailable | 0.4856 | 57.67 | `6ae833efba7f` |
| ollama | gemma3-12b | sequence | 2 | 0 | 0/2 | unavailable | 0.9205 | 53.24 | `6ae833efba7f` |
| ollama | gemma3-12b | spatial | 2 | 0 | 0/2 | unavailable | 0.535 | 61.69 | `6ae833efba7f` |
| ollama | granite3.2-vision-2b | chart | 2 | 0 | 2/2 | unavailable | 0.1518 | 211 | `bd0ad458daec` |
| ollama | granite3.2-vision-2b | counting | 2 | 0 | 2/2 | unavailable | 0.1155 | 190.8 | `bd0ad458daec` |
| ollama | granite3.2-vision-2b | ocr | 2 | 0 | 0/2 | unavailable | 0.1224 | 204.3 | `bd0ad458daec` |
| ollama | granite3.2-vision-2b | sequence | 2 | 0 | 0/2 | unavailable | 0.2252 | 177.6 | `bd0ad458daec` |
| ollama | granite3.2-vision-2b | spatial | 2 | 0 | 0/2 | unavailable | 0.1264 | 211.3 | `bd0ad458daec` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
