# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-llama.cpp-muse-glimmer-1.5-30b-20261223t192158z`. Experiment run: `summarization-summarization-1`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-b667f463f69a | model requests | 4 | 1/4 | 0.682 | 0.505 | 0.750 | 4 |
| summarization-summarization-1-e9ecb0f48ad8 | model requests | 4 | 1/4 | 0.682 | 0.505 | 0.750 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-muse-glimmer-1.5-30b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | muse-glimmer-1.5-30b | failed |
| llama.cpp-muse-glimmer-1.5-30b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | muse-glimmer-1.5-30b-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | muse-glimmer-1.5-30b | correction | 3 | 0 | 0/3 | unavailable | 17.4 | 40.57 | `b667f463f69a` |
| llama.cpp | muse-glimmer-1.5-30b | incident | 3 | 0 | 0/3 | unavailable | 16.94 | 40.56 | `b667f463f69a` |
| llama.cpp | muse-glimmer-1.5-30b | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `b667f463f69a` |
| llama.cpp | muse-glimmer-1.5-30b | meeting | 3 | 0 | 3/3 | unavailable | 13.22 | 40.63 | `b667f463f69a` |
| llama.cpp | muse-glimmer-1.5-30b-json | correction | 3 | 0 | 0/3 | unavailable | 17.39 | 40.59 | `e9ecb0f48ad8` |
| llama.cpp | muse-glimmer-1.5-30b-json | incident | 3 | 0 | 0/3 | unavailable | 16.91 | 40.63 | `e9ecb0f48ad8` |
| llama.cpp | muse-glimmer-1.5-30b-json | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `e9ecb0f48ad8` |
| llama.cpp | muse-glimmer-1.5-30b-json | meeting | 3 | 0 | 3/3 | unavailable | 13.22 | 40.61 | `e9ecb0f48ad8` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261223T192450Z-3baaa1ff-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
