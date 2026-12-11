# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-s7-vis-medgemma2-e4b-20261210-145308`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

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
| ollama-medgemma2-e4b | raider-windows | windows-11-native | ollama | medgemma2-e4b | succeeded |
| ollama-medgemma2-e4b-json | raider-windows | windows-11-native | ollama | medgemma2-e4b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | medgemma2-e4b | chart | 2 | 0 | 2/2 | unavailable | 0.2241 | 111.7 | `d9476666c984` |
| ollama | medgemma2-e4b | counting | 2 | 0 | 2/2 | unavailable | 0.1705 | 100.2 | `d9476666c984` |
| ollama | medgemma2-e4b | ocr | 2 | 0 | 2/2 | unavailable | 0.1767 | 96.53 | `d9476666c984` |
| ollama | medgemma2-e4b | sequence | 2 | 0 | 2/2 | unavailable | 0.3188 | 106.6 | `d9476666c984` |
| ollama | medgemma2-e4b | spatial | 2 | 0 | 2/2 | unavailable | 0.2003 | 104.9 | `d9476666c984` |
| ollama | medgemma2-e4b-json | chart | 2 | 0 | 2/2 | unavailable | 0.2236 | 111.8 | `0308a53c2b2e` |
| ollama | medgemma2-e4b-json | counting | 2 | 0 | 2/2 | unavailable | 0.164 | 103.9 | `0308a53c2b2e` |
| ollama | medgemma2-e4b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.172 | 98.88 | `0308a53c2b2e` |
| ollama | medgemma2-e4b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.3207 | 106 | `0308a53c2b2e` |
| ollama | medgemma2-e4b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.1995 | 105.3 | `0308a53c2b2e` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261210T195318Z-d9df32b1-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
