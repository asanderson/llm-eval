# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-s7-nospec-vis-qwen3.8-27b-20261218-122700`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `26c4f2b3459801cdd3f26d063d9f2f572e8de18e`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| ollama-qwen3.8-27b-json | false | 5 | 10 | 1 | 1 | 1 |
| ollama-qwen3.8-27b | false | 5 | 10 | 0.4 | 0.4286 | 0.4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-qwen3.8-27b | raider-windows | windows-11-native | ollama | qwen3.8-27b | succeeded |
| ollama-qwen3.8-27b-json | raider-windows | windows-11-native | ollama | qwen3.8-27b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | qwen3.8-27b | chart | 2 | 0 | 2/2 | unavailable | 1.042 | 35.51 | `dc561203263f` |
| ollama | qwen3.8-27b | counting | 2 | 0 | 2/2 | unavailable | 0.4469 | 31.34 | `dc561203263f` |
| ollama | qwen3.8-27b | ocr | 2 | 0 | 0/2 | unavailable | 0.6737 | 32.66 | `dc561203263f` |
| ollama | qwen3.8-27b | sequence | 2 | 0 | 0/2 | unavailable | 1.327 | 34.67 | `dc561203263f` |
| ollama | qwen3.8-27b | spatial | 2 | 0 | 0/2 | unavailable | 0.6532 | 33.71 | `dc561203263f` |
| ollama | qwen3.8-27b-json | chart | 2 | 0 | 2/2 | unavailable | 1.058 | 34.97 | `d1686175bf7f` |
| ollama | qwen3.8-27b-json | counting | 2 | 0 | 2/2 | unavailable | 0.4443 | 31.52 | `d1686175bf7f` |
| ollama | qwen3.8-27b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.7091 | 32.44 | `d1686175bf7f` |
| ollama | qwen3.8-27b-json | sequence | 2 | 0 | 2/2 | unavailable | 1.191 | 34.41 | `d1686175bf7f` |
| ollama | qwen3.8-27b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.7234 | 33.18 | `d1686175bf7f` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261218T172716Z-9f056316-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
