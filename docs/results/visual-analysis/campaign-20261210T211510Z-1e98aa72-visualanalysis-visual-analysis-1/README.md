# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-lmstudio-vis-mistral-small3.1-24b-20261210-161437`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| lmstudio-mistral-small3.1-24b | false | 5 | 10 | 0.8 | 0.8571 | 0.8 |
| lmstudio-mistral-small3.1-24b-json | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-mistral-small3.1-24b | raider-windows | windows-11-native | lmstudio | mistral-small3.1-24b | succeeded |
| lmstudio-mistral-small3.1-24b-json | raider-windows | windows-11-native | lmstudio | mistral-small3.1-24b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | mistral-small3.1-24b | chart | 2 | 0 | 2/2 | unavailable | 0.7718 | 41.46 | `14d25a48b236` |
| lmstudio | mistral-small3.1-24b | counting | 2 | 0 | 2/2 | unavailable | 0.5499 | 40.02 | `14d25a48b236` |
| lmstudio | mistral-small3.1-24b | ocr | 2 | 0 | 2/2 | unavailable | 0.3725 | 37.59 | `14d25a48b236` |
| lmstudio | mistral-small3.1-24b | sequence | 2 | 0 | 2/2 | unavailable | 0.9014 | 42.16 | `14d25a48b236` |
| lmstudio | mistral-small3.1-24b | spatial | 2 | 0 | 0/2 | unavailable | 0.6854 | 39.41 | `14d25a48b236` |
| lmstudio | mistral-small3.1-24b-json | chart | 2 | 0 | 2/2 | unavailable | 0.7462 | 42.89 | `7665711103d2` |
| lmstudio | mistral-small3.1-24b-json | counting | 2 | 0 | 2/2 | unavailable | 0.5277 | 41.69 | `7665711103d2` |
| lmstudio | mistral-small3.1-24b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.3303 | 42.38 | `7665711103d2` |
| lmstudio | mistral-small3.1-24b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.9089 | 41.81 | `7665711103d2` |
| lmstudio | mistral-small3.1-24b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.6518 | 41.43 | `7665711103d2` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261210T211510Z-1e98aa72-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
