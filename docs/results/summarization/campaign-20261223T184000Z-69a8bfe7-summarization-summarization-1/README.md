# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-llama.cpp-muse-glimmer-1.5-30b-20261223t183934z`. Experiment run: `summarization-summarization-1`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-9c35f2ab7c93 | model requests | 4 | 1/4 | 0.682 | 0.505 | 0.750 | 4 |
| summarization-summarization-1-dff14af6484f | model requests | 4 | 1/4 | 0.682 | 0.505 | 0.750 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-muse-glimmer-1.5-30b | raider-windows | windows-11-native | llama.cpp | muse-glimmer-1.5-30b | failed |
| llama.cpp-muse-glimmer-1.5-30b-json | raider-windows | windows-11-native | llama.cpp | muse-glimmer-1.5-30b-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | muse-glimmer-1.5-30b | correction | 3 | 0 | 0/3 | unavailable | 17.28 | 40.86 | `9c35f2ab7c93` |
| llama.cpp | muse-glimmer-1.5-30b | incident | 3 | 0 | 0/3 | unavailable | 16.81 | 40.87 | `9c35f2ab7c93` |
| llama.cpp | muse-glimmer-1.5-30b | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `9c35f2ab7c93` |
| llama.cpp | muse-glimmer-1.5-30b | meeting | 3 | 0 | 3/3 | unavailable | 13.16 | 40.79 | `9c35f2ab7c93` |
| llama.cpp | muse-glimmer-1.5-30b-json | correction | 3 | 0 | 0/3 | unavailable | 17.28 | 40.86 | `dff14af6484f` |
| llama.cpp | muse-glimmer-1.5-30b-json | incident | 3 | 0 | 0/3 | unavailable | 16.8 | 40.89 | `dff14af6484f` |
| llama.cpp | muse-glimmer-1.5-30b-json | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `dff14af6484f` |
| llama.cpp | muse-glimmer-1.5-30b-json | meeting | 3 | 0 | 3/3 | unavailable | 13.14 | 40.86 | `dff14af6484f` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261223T184000Z-69a8bfe7-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
