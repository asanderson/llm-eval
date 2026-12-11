# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-lmstudio-vis-medgemma2-26b-20261210-165940`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| lmstudio-medgemma2-26b-json | false | 5 | 10 | 1 | 1 | 1 |
| lmstudio-medgemma2-26b | false | 5 | 10 | 0.8 | 0.7143 | 0.8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-medgemma2-26b | raider-windows | windows-11-native | lmstudio | medgemma2-26b | succeeded |
| lmstudio-medgemma2-26b-json | raider-windows | windows-11-native | lmstudio | medgemma2-26b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | medgemma2-26b | chart | 2 | 0 | 2/2 | unavailable | 0.2518 | 99.49 | `efd3597750b1` |
| lmstudio | medgemma2-26b | counting | 2 | 0 | 2/2 | unavailable | 0.2287 | 74.7 | `efd3597750b1` |
| lmstudio | medgemma2-26b | ocr | 2 | 0 | 2/2 | unavailable | 0.1902 | 89.46 | `efd3597750b1` |
| lmstudio | medgemma2-26b | sequence | 2 | 0 | 0/2 | unavailable | 0.457 | 107.2 | `efd3597750b1` |
| lmstudio | medgemma2-26b | spatial | 2 | 0 | 2/2 | unavailable | 0.2257 | 93.06 | `efd3597750b1` |
| lmstudio | medgemma2-26b-json | chart | 2 | 0 | 2/2 | unavailable | 0.3909 | 104.9 | `7849a5479ab9` |
| lmstudio | medgemma2-26b-json | counting | 2 | 0 | 2/2 | unavailable | 0.2602 | 84.56 | `7849a5479ab9` |
| lmstudio | medgemma2-26b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.2483 | 88.65 | `7849a5479ab9` |
| lmstudio | medgemma2-26b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.4798 | 102.2 | `7849a5479ab9` |
| lmstudio | medgemma2-26b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.3317 | 99.52 | `7849a5479ab9` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261210T220017Z-51e4be27-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
