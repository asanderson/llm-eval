# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-lmstudio-vis-kimi-vl-a3b-thinking-2506-20261210-154246`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| lmstudio-kimi-vl-a3b-thinking-2506-json | false | 5 | 10 | 0.2 | 0.5714 | 1 |
| lmstudio-kimi-vl-a3b-thinking-2506 | false | 5 | 10 | 0 | 0 | 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-kimi-vl-a3b-thinking-2506 | raider-windows | windows-11-native | lmstudio | kimi-vl-a3b-thinking-2506 | succeeded |
| lmstudio-kimi-vl-a3b-thinking-2506-json | raider-windows | windows-11-native | lmstudio | kimi-vl-a3b-thinking-2506-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | kimi-vl-a3b-thinking-2506 | chart | 2 | 0 | 0/2 | unavailable | 0.5765 | 201.2 | `b293343df464` |
| lmstudio | kimi-vl-a3b-thinking-2506 | counting | 2 | 0 | 0/2 | unavailable | 0.4772 | 199.1 | `b293343df464` |
| lmstudio | kimi-vl-a3b-thinking-2506 | ocr | 2 | 0 | 0/2 | unavailable | 0.997 | 205.6 | `b293343df464` |
| lmstudio | kimi-vl-a3b-thinking-2506 | sequence | 2 | 0 | 0/2 | unavailable | 1.277 | 200.5 | `b293343df464` |
| lmstudio | kimi-vl-a3b-thinking-2506 | spatial | 2 | 0 | 0/2 | unavailable | 0.6244 | 198.6 | `b293343df464` |
| lmstudio | kimi-vl-a3b-thinking-2506-json | chart | 2 | 0 | 0/2 | unavailable | 0.2631 | 129.5 | `418792448c61` |
| lmstudio | kimi-vl-a3b-thinking-2506-json | counting | 2 | 0 | 0/2 | unavailable | 0.1907 | 136.4 | `418792448c61` |
| lmstudio | kimi-vl-a3b-thinking-2506-json | ocr | 2 | 0 | 0/2 | unavailable | 0.2189 | 100.6 | `418792448c61` |
| lmstudio | kimi-vl-a3b-thinking-2506-json | sequence | 2 | 0 | 0/2 | unavailable | 0.2599 | 153.9 | `418792448c61` |
| lmstudio | kimi-vl-a3b-thinking-2506-json | spatial | 2 | 0 | 2/2 | unavailable | 0.197 | 132 | `418792448c61` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261210T204318Z-2400c034-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
