# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-ik_llama.cpp-medgemma2-26b-20261223t134319z`. Experiment run: `summarization-summarization-1`. Measured code: `5c8c68d22e132bf2867f1eca803b9f1db6061709`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-3fb5a6e10953 | model requests | 4 | 0/4 | 0.000 | 0.000 | 0.000 | 4 |
| summarization-summarization-1-b52d7d976886 | model requests | 4 | 0/4 | 0.682 | 0.571 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-medgemma2-26b | raider-windows | windows-11-native | ik_llama.cpp | medgemma2-26b | failed |
| ik_llama.cpp-medgemma2-26b-json | raider-windows | windows-11-native | ik_llama.cpp | medgemma2-26b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | medgemma2-26b | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `3fb5a6e10953` |
| ik_llama.cpp | medgemma2-26b | incident | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `3fb5a6e10953` |
| ik_llama.cpp | medgemma2-26b | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `3fb5a6e10953` |
| ik_llama.cpp | medgemma2-26b | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `3fb5a6e10953` |
| ik_llama.cpp | medgemma2-26b-json | correction | 3 | 0 | 0/3 | unavailable | 1.433 | 126.3 | `b52d7d976886` |
| ik_llama.cpp | medgemma2-26b-json | incident | 3 | 0 | 0/3 | unavailable | 1.517 | 125.9 | `b52d7d976886` |
| ik_llama.cpp | medgemma2-26b-json | lecture | 3 | 0 | 0/3 | unavailable | 1.499 | 126.1 | `b52d7d976886` |
| ik_llama.cpp | medgemma2-26b-json | meeting | 3 | 0 | 0/3 | unavailable | 1.317 | 125.3 | `b52d7d976886` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261223T134333Z-dd2b0ff4-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
