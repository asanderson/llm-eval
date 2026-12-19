# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-wsl-llama.cpp-nemotron3-33b-20261218t223039z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| llama.cpp-nemotron3-33b | false | 5 | 10 | 0.8 | 0.8571 | 0.8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-nemotron3-33b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | nemotron3-33b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | nemotron3-33b | chart | 2 | 0 | 2/2 | unavailable | 0.1986 | 166.1 | `bcb86c0b4520` |
| llama.cpp | nemotron3-33b | counting | 2 | 0 | 2/2 | unavailable | 0.166 | 138.6 | `bcb86c0b4520` |
| llama.cpp | nemotron3-33b | ocr | 2 | 0 | 2/2 | unavailable | 0.1465 | 150.2 | `bcb86c0b4520` |
| llama.cpp | nemotron3-33b | sequence | 2 | 0 | 2/2 | unavailable | 0.2492 | 156.5 | `bcb86c0b4520` |
| llama.cpp | nemotron3-33b | spatial | 2 | 0 | 0/2 | unavailable | 0.1757 | 159.3 | `bcb86c0b4520` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261218T223131Z-96c0a12a-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
