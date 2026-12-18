# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-ik_llama.cpp-gemma4-31b-swa-compress-20261217t025151z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `d1fb06ce39eb9cd82b22f2b906df0bd0b0680c30`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| ik_llama.cpp-gemma4-31b-swa-compress | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-gemma4-31b-swa-compress | raider-windows | windows-11-native | ik_llama.cpp | gemma4-31b-swa-compress | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | gemma4-31b-swa-compress | chart | 2 | 0 | 2/2 | unavailable | 0.994 | 25.15 | `724a66bd867d` |
| ik_llama.cpp | gemma4-31b-swa-compress | counting | 2 | 0 | 2/2 | unavailable | 0.715 | 23.78 | `724a66bd867d` |
| ik_llama.cpp | gemma4-31b-swa-compress | ocr | 2 | 0 | 2/2 | unavailable | 0.7149 | 23.78 | `724a66bd867d` |
| ik_llama.cpp | gemma4-31b-swa-compress | sequence | 2 | 0 | 2/2 | unavailable | 1.59 | 21.39 | `724a66bd867d` |
| ik_llama.cpp | gemma4-31b-swa-compress | spatial | 2 | 0 | 2/2 | unavailable | 0.8623 | 24.35 | `724a66bd867d` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261217T025214Z-1ab46f64-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
