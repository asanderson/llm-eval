# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-ik_llama.cpp-medgemma2-e4b-20261220t184259z`. Experiment run: `summarization-summarization-1`. Measured code: `cd968b198643351eeb631baa357853f978e3c315`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-119c1c22667c | model requests | 4 | 0/4 | 0.000 | 0.000 | 0.000 | 4 |
| summarization-summarization-1-586789f13094 | model requests | 4 | 1/4 | 0.773 | 0.610 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-medgemma2-e4b | raider-windows | windows-11-native | ik_llama.cpp | medgemma2-e4b | failed |
| ik_llama.cpp-medgemma2-e4b-json | raider-windows | windows-11-native | ik_llama.cpp | medgemma2-e4b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | medgemma2-e4b | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `119c1c22667c` |
| ik_llama.cpp | medgemma2-e4b | incident | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `119c1c22667c` |
| ik_llama.cpp | medgemma2-e4b | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `119c1c22667c` |
| ik_llama.cpp | medgemma2-e4b | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `119c1c22667c` |
| ik_llama.cpp | medgemma2-e4b-json | correction | 3 | 0 | 0/3 | unavailable | 2.257 | 82.4 | `586789f13094` |
| ik_llama.cpp | medgemma2-e4b-json | incident | 3 | 0 | 0/3 | unavailable | 2.443 | 81.86 | `586789f13094` |
| ik_llama.cpp | medgemma2-e4b-json | lecture | 3 | 0 | 0/3 | unavailable | 2.292 | 82.03 | `586789f13094` |
| ik_llama.cpp | medgemma2-e4b-json | meeting | 3 | 0 | 3/3 | unavailable | 1.959 | 82.17 | `586789f13094` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261220T184311Z-9c0ef422-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
