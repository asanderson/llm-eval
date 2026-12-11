# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-s7-vis-mistral-small3.1-24b-20261210-160924`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| ollama-mistral-small3.1-24b | false | 5 | 10 | 1 | 1 | 1 |
| ollama-mistral-small3.1-24b-json | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-mistral-small3.1-24b | raider-windows | windows-11-native | ollama | mistral-small3.1-24b | succeeded |
| ollama-mistral-small3.1-24b-json | raider-windows | windows-11-native | ollama | mistral-small3.1-24b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | mistral-small3.1-24b | chart | 2 | 0 | 2/2 | unavailable | 0.7374 | 43.39 | `189e281991e7` |
| ollama | mistral-small3.1-24b | counting | 2 | 0 | 2/2 | unavailable | 0.5016 | 43.86 | `189e281991e7` |
| ollama | mistral-small3.1-24b | ocr | 2 | 0 | 2/2 | unavailable | 0.4915 | 42.73 | `189e281991e7` |
| ollama | mistral-small3.1-24b | sequence | 2 | 0 | 2/2 | unavailable | 0.8947 | 42.47 | `189e281991e7` |
| ollama | mistral-small3.1-24b | spatial | 2 | 0 | 2/2 | unavailable | 0.4482 | 42.41 | `189e281991e7` |
| ollama | mistral-small3.1-24b-json | chart | 2 | 0 | 2/2 | unavailable | 0.74 | 43.25 | `e70da62568d6` |
| ollama | mistral-small3.1-24b-json | counting | 2 | 0 | 2/2 | unavailable | 0.5233 | 42.05 | `e70da62568d6` |
| ollama | mistral-small3.1-24b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.4963 | 42.33 | `e70da62568d6` |
| ollama | mistral-small3.1-24b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.8882 | 42.78 | `e70da62568d6` |
| ollama | mistral-small3.1-24b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.4532 | 41.93 | `e70da62568d6` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261210T210935Z-170d3f5a-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
