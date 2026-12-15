# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-llama.cpp-muse-glimmer-30b-20261215t162354z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `cdd61c91dfe7829712558c2c9a192a188a224a91`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| llama.cpp-muse-glimmer-30b | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-muse-glimmer-30b | raider-windows | windows-11-native | llama.cpp | muse-glimmer-30b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | muse-glimmer-30b | chart | 2 | 0 | 2/2 | unavailable | 5.498 | 36.92 | `bb00c2fa54db` |
| llama.cpp | muse-glimmer-30b | counting | 2 | 0 | 2/2 | unavailable | 3.357 | 36.04 | `bb00c2fa54db` |
| llama.cpp | muse-glimmer-30b | ocr | 2 | 0 | 2/2 | unavailable | 4.138 | 36.49 | `bb00c2fa54db` |
| llama.cpp | muse-glimmer-30b | sequence | 2 | 0 | 2/2 | unavailable | 7.149 | 35.25 | `bb00c2fa54db` |
| llama.cpp | muse-glimmer-30b | spatial | 2 | 0 | 2/2 | unavailable | 6.138 | 36.98 | `bb00c2fa54db` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261215T162419Z-881ff577-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
