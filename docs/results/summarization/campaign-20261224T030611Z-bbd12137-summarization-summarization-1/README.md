# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-ik_llama.cpp-muse-glimmer-1.5-30b-effort-low-20261224t030548z`. Experiment run: `summarization-summarization-1`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-072849b12bc2 | model requests | 4 | 1/4 | 0.500 | 0.336 | 0.500 | 4 |
| summarization-summarization-1-d8ffb4ccd327 | model requests | 4 | 1/4 | 0.773 | 0.610 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-muse-glimmer-1.5-30b-effort-low | raider-windows | windows-11-native | ik_llama.cpp | muse-glimmer-1.5-30b-effort-low | succeeded |
| ik_llama.cpp-muse-glimmer-1.5-30b-effort-low-json | raider-windows | windows-11-native | ik_llama.cpp | muse-glimmer-1.5-30b-effort-low-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low | correction | 3 | 0 | 0/3 | unavailable | 5.204 | 39.4 | `d8ffb4ccd327` |
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low | incident | 3 | 0 | 0/3 | unavailable | 5.955 | 40.47 | `d8ffb4ccd327` |
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low | lecture | 3 | 0 | 0/3 | unavailable | 6.31 | 40.42 | `d8ffb4ccd327` |
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low | meeting | 3 | 0 | 3/3 | unavailable | 4.96 | 40.52 | `d8ffb4ccd327` |
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low-json | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `072849b12bc2` |
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low-json | incident | 3 | 0 | 0/3 | unavailable | 3.323 | 38.52 | `072849b12bc2` |
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low-json | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `072849b12bc2` |
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low-json | meeting | 3 | 0 | 3/3 | unavailable | 2.898 | 37.61 | `072849b12bc2` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261224T030611Z-bbd12137-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
