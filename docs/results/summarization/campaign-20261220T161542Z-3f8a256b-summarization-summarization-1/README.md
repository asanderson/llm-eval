# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-llama.cpp-summllama3.2-3b-20261220t161533z`. Experiment run: `summarization-summarization-1`. Measured code: `cd968b198643351eeb631baa357853f978e3c315`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-29a4ecc120f3 | model requests | 4 | 0/4 | 0.364 | 0.298 | 0.500 | 4 |
| summarization-summarization-1-b443e2f11986 | model requests | 4 | 0/4 | 0.364 | 0.298 | 0.500 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-summllama3.2-3b | raider-windows | windows-11-native | llama.cpp | summllama3.2-3b | failed |
| llama.cpp-summllama3.2-3b-json | raider-windows | windows-11-native | llama.cpp | summllama3.2-3b-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | summllama3.2-3b | correction | 3 | 0 | 0/3 | unavailable | 0.5927 | 251.4 | `b443e2f11986` |
| llama.cpp | summllama3.2-3b | incident | 3 | 0 | 0/3 | unavailable | 0.6094 | 249.4 | `b443e2f11986` |
| llama.cpp | summllama3.2-3b | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `b443e2f11986` |
| llama.cpp | summllama3.2-3b | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `b443e2f11986` |
| llama.cpp | summllama3.2-3b-json | correction | 3 | 0 | 0/3 | unavailable | 0.5894 | 252.8 | `29a4ecc120f3` |
| llama.cpp | summllama3.2-3b-json | incident | 3 | 0 | 0/3 | unavailable | 0.6058 | 250.9 | `29a4ecc120f3` |
| llama.cpp | summllama3.2-3b-json | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `29a4ecc120f3` |
| llama.cpp | summllama3.2-3b-json | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `29a4ecc120f3` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261220T161542Z-3f8a256b-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
