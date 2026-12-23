# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-wsl-s7-vis-medgemma2-e4b-20261220-135138`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| ollama-medgemma2-e4b-json | false | 5 | 10 | 1 | 1 | 1 |
| ollama-medgemma2-e4b | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-medgemma2-e4b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | medgemma2-e4b | succeeded |
| ollama-medgemma2-e4b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | medgemma2-e4b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | medgemma2-e4b | chart | 2 | 0 | 2/2 | unavailable | 0.3246 | 84.97 | `e2f8533d3568` |
| ollama | medgemma2-e4b | counting | 2 | 0 | 2/2 | unavailable | 0.2832 | 67.9 | `e2f8533d3568` |
| ollama | medgemma2-e4b | ocr | 2 | 0 | 2/2 | unavailable | 0.2671 | 68.75 | `e2f8533d3568` |
| ollama | medgemma2-e4b | sequence | 2 | 0 | 2/2 | unavailable | 0.612 | 55.62 | `e2f8533d3568` |
| ollama | medgemma2-e4b | spatial | 2 | 0 | 2/2 | unavailable | 0.3807 | 55.48 | `e2f8533d3568` |
| ollama | medgemma2-e4b-json | chart | 2 | 0 | 2/2 | unavailable | 0.4839 | 51.84 | `093918ded06a` |
| ollama | medgemma2-e4b-json | counting | 2 | 0 | 2/2 | unavailable | 0.3358 | 58.92 | `093918ded06a` |
| ollama | medgemma2-e4b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.331 | 54.4 | `093918ded06a` |
| ollama | medgemma2-e4b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.4853 | 70.18 | `093918ded06a` |
| ollama | medgemma2-e4b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.441 | 48.78 | `093918ded06a` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261220T185230Z-7e890d92-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
