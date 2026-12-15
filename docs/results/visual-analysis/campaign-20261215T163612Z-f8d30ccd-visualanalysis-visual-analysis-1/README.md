# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-ik_llama.cpp-gemma3-12b-20261215t163600z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `cdd61c91dfe7829712558c2c9a192a188a224a91`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| ik_llama.cpp-gemma3-12b-json | false | 5 | 10 | 1 | 1 | 1 |
| ik_llama.cpp-gemma3-12b | false | 5 | 10 | 0 | 0 | 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-gemma3-12b | raider-windows | windows-11-native | ik_llama.cpp | gemma3-12b | succeeded |
| ik_llama.cpp-gemma3-12b-json | raider-windows | windows-11-native | ik_llama.cpp | gemma3-12b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | gemma3-12b | chart | 2 | 0 | 0/2 | unavailable | 0.661 | 62.03 | `c8a53f4af9fb` |
| ik_llama.cpp | gemma3-12b | counting | 2 | 0 | 0/2 | unavailable | 0.3856 | 57.14 | `c8a53f4af9fb` |
| ik_llama.cpp | gemma3-12b | ocr | 2 | 0 | 0/2 | unavailable | 0.3644 | 60.37 | `c8a53f4af9fb` |
| ik_llama.cpp | gemma3-12b | sequence | 2 | 0 | 0/2 | unavailable | 0.6839 | 57.03 | `c8a53f4af9fb` |
| ik_llama.cpp | gemma3-12b | spatial | 2 | 0 | 0/2 | unavailable | 0.5429 | 60.78 | `c8a53f4af9fb` |
| ik_llama.cpp | gemma3-12b-json | chart | 2 | 0 | 2/2 | unavailable | 0.6975 | 58.78 | `1a79986c14c5` |
| ik_llama.cpp | gemma3-12b-json | counting | 2 | 0 | 2/2 | unavailable | 0.38 | 57.9 | `1a79986c14c5` |
| ik_llama.cpp | gemma3-12b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.383 | 57.45 | `1a79986c14c5` |
| ik_llama.cpp | gemma3-12b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.7111 | 54.85 | `1a79986c14c5` |
| ik_llama.cpp | gemma3-12b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.5613 | 58.79 | `1a79986c14c5` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261215T163612Z-f8d30ccd-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
