# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-wsl-ik_llama.cpp-muse-glimmer-1.5-30b-effort-low-20261224t032320z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| ik_llama.cpp-muse-glimmer-1.5-30b-effort-low-json | false | 5 | 10 | 0.8 | 0.7143 | 0.8 |
| ik_llama.cpp-muse-glimmer-1.5-30b-effort-low | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-muse-glimmer-1.5-30b-effort-low | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | muse-glimmer-1.5-30b-effort-low | succeeded |
| ik_llama.cpp-muse-glimmer-1.5-30b-effort-low-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | muse-glimmer-1.5-30b-effort-low-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low | chart | 2 | 0 | 2/2 | unavailable | 2.528 | 40.35 | `ced2ba920444` |
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low | counting | 2 | 0 | 2/2 | unavailable | 2.451 | 40.4 | `ced2ba920444` |
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low | ocr | 2 | 0 | 2/2 | unavailable | 1.79 | 40.22 | `ced2ba920444` |
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low | sequence | 2 | 0 | 2/2 | unavailable | 3.248 | 40.02 | `ced2ba920444` |
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low | spatial | 2 | 0 | 2/2 | unavailable | 1.982 | 40.37 | `ced2ba920444` |
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low-json | chart | 2 | 0 | 2/2 | unavailable | 1.069 | 36.47 | `7952f70b5293` |
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low-json | counting | 2 | 0 | 2/2 | unavailable | 0.7263 | 33.05 | `7952f70b5293` |
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low-json | ocr | 2 | 0 | 2/2 | unavailable | 2.07 | 37.69 | `7952f70b5293` |
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low-json | sequence | 2 | 0 | 0/2 | unavailable | 1.46 | 35.61 | `7952f70b5293` |
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low-json | spatial | 2 | 0 | 2/2 | unavailable | 0.7284 | 32.95 | `7952f70b5293` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261224T032414Z-aa1b3092-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
