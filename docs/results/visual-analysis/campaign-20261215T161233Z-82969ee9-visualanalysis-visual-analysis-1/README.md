# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-llama.cpp-nemotron3-33b-20261215t161206z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `cdd61c91dfe7829712558c2c9a192a188a224a91`.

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
| llama.cpp-nemotron3-33b | raider-windows | windows-11-native | llama.cpp | nemotron3-33b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | nemotron3-33b | chart | 2 | 0 | 2/2 | unavailable | 0.2163 | 152.6 | `66f990083327` |
| llama.cpp | nemotron3-33b | counting | 2 | 0 | 2/2 | unavailable | 0.1539 | 149.5 | `66f990083327` |
| llama.cpp | nemotron3-33b | ocr | 2 | 0 | 2/2 | unavailable | 0.1514 | 145.3 | `66f990083327` |
| llama.cpp | nemotron3-33b | sequence | 2 | 0 | 2/2 | unavailable | 0.2608 | 149.7 | `66f990083327` |
| llama.cpp | nemotron3-33b | spatial | 2 | 0 | 0/2 | unavailable | 0.181 | 154.9 | `66f990083327` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261215T161233Z-82969ee9-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
