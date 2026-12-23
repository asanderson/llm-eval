# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-ik_llama.cpp-medgemma2-26b-20261223t134422z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `5c8c68d22e132bf2867f1eca803b9f1db6061709`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| ik_llama.cpp-medgemma2-26b | false | 5 | 10 | 1 | 1 | 1 |
| ik_llama.cpp-medgemma2-26b-json | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-medgemma2-26b | raider-windows | windows-11-native | ik_llama.cpp | medgemma2-26b | succeeded |
| ik_llama.cpp-medgemma2-26b-json | raider-windows | windows-11-native | ik_llama.cpp | medgemma2-26b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | medgemma2-26b | chart | 2 | 0 | 2/2 | unavailable | 0.2148 | 116.5 | `3fb5a6e10953` |
| ik_llama.cpp | medgemma2-26b | counting | 2 | 0 | 2/2 | unavailable | 0.1459 | 116.7 | `3fb5a6e10953` |
| ik_llama.cpp | medgemma2-26b | ocr | 2 | 0 | 2/2 | unavailable | 0.1532 | 111.2 | `3fb5a6e10953` |
| ik_llama.cpp | medgemma2-26b | sequence | 2 | 0 | 2/2 | unavailable | 0.3067 | 111 | `3fb5a6e10953` |
| ik_llama.cpp | medgemma2-26b | spatial | 2 | 0 | 2/2 | unavailable | 0.2291 | 122.4 | `3fb5a6e10953` |
| ik_llama.cpp | medgemma2-26b-json | chart | 2 | 0 | 2/2 | unavailable | 0.3711 | 110.6 | `b52d7d976886` |
| ik_llama.cpp | medgemma2-26b-json | counting | 2 | 0 | 2/2 | unavailable | 0.2217 | 99.26 | `b52d7d976886` |
| ik_llama.cpp | medgemma2-26b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.2238 | 98.36 | `b52d7d976886` |
| ik_llama.cpp | medgemma2-26b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.4864 | 100.7 | `b52d7d976886` |
| ik_llama.cpp | medgemma2-26b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.3112 | 106.1 | `b52d7d976886` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261223T134438Z-8525fb59-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
