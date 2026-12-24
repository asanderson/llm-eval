# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-wsl-ik_llama.cpp-medgemma2-26b-20261223t135245z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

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
| ik_llama.cpp-medgemma2-26b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | medgemma2-26b | succeeded |
| ik_llama.cpp-medgemma2-26b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | medgemma2-26b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | medgemma2-26b | chart | 2 | 0 | 2/2 | unavailable | 0.1974 | 126.6 | `002436b970cf` |
| ik_llama.cpp | medgemma2-26b | counting | 2 | 0 | 2/2 | unavailable | 0.1529 | 111.2 | `002436b970cf` |
| ik_llama.cpp | medgemma2-26b | ocr | 2 | 0 | 2/2 | unavailable | 0.1399 | 121.5 | `002436b970cf` |
| ik_llama.cpp | medgemma2-26b | sequence | 2 | 0 | 2/2 | unavailable | 0.3054 | 111.3 | `002436b970cf` |
| ik_llama.cpp | medgemma2-26b | spatial | 2 | 0 | 2/2 | unavailable | 0.232 | 120.8 | `002436b970cf` |
| ik_llama.cpp | medgemma2-26b-json | chart | 2 | 0 | 2/2 | unavailable | 0.3328 | 123.2 | `a1b959b37969` |
| ik_llama.cpp | medgemma2-26b-json | counting | 2 | 0 | 2/2 | unavailable | 0.1971 | 111.6 | `a1b959b37969` |
| ik_llama.cpp | medgemma2-26b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.1885 | 116.7 | `a1b959b37969` |
| ik_llama.cpp | medgemma2-26b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.4239 | 115.6 | `a1b959b37969` |
| ik_llama.cpp | medgemma2-26b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.2767 | 119.3 | `a1b959b37969` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261223T135333Z-16a64faa-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
