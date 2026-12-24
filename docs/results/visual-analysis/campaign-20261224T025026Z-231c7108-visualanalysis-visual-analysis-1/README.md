# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-koboldcpp-muse-glimmer-1.5-30b-20261224t024944z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| koboldcpp-muse-glimmer-1.5-30b-json | false | 5 | 10 | 1 | 1 | 1 |
| koboldcpp-muse-glimmer-1.5-30b | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| koboldcpp-muse-glimmer-1.5-30b | raider-windows | windows-11-native | koboldcpp | muse-glimmer-1.5-30b | succeeded |
| koboldcpp-muse-glimmer-1.5-30b-json | raider-windows | windows-11-native | koboldcpp | muse-glimmer-1.5-30b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | muse-glimmer-1.5-30b | chart | 2 | 0 | 2/2 | unavailable | 0.9102 | 28.57 | `e77f71fb82f9` |
| koboldcpp | muse-glimmer-1.5-30b | counting | 2 | 0 | 2/2 | unavailable | 0.6401 | 26.56 | `e77f71fb82f9` |
| koboldcpp | muse-glimmer-1.5-30b | ocr | 2 | 0 | 2/2 | unavailable | 0.5852 | 23.93 | `e77f71fb82f9` |
| koboldcpp | muse-glimmer-1.5-30b | sequence | 2 | 0 | 2/2 | unavailable | 0.9571 | 30.3 | `e77f71fb82f9` |
| koboldcpp | muse-glimmer-1.5-30b | spatial | 2 | 0 | 2/2 | unavailable | 0.641 | 26.54 | `e77f71fb82f9` |
| koboldcpp | muse-glimmer-1.5-30b-json | chart | 2 | 0 | 2/2 | unavailable | 0.9039 | 28.77 | `297b02e11b97` |
| koboldcpp | muse-glimmer-1.5-30b-json | counting | 2 | 0 | 2/2 | unavailable | 0.673 | 25.26 | `297b02e11b97` |
| koboldcpp | muse-glimmer-1.5-30b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.5847 | 23.95 | `297b02e11b97` |
| koboldcpp | muse-glimmer-1.5-30b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.9867 | 29.39 | `297b02e11b97` |
| koboldcpp | muse-glimmer-1.5-30b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.6773 | 25.1 | `297b02e11b97` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261224T025026Z-231c7108-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
