# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-ik_llama.cpp-gemma3-27b-20261223t115751z`. Experiment run: `summarization-summarization-1`. Measured code: `5c8c68d22e132bf2867f1eca803b9f1db6061709`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-775b42df101f | model requests | 4 | 1/4 | 0.818 | 0.632 | 1.000 | 4 |
| summarization-summarization-1-d2f99c9c5a13 | model requests | 4 | 0/4 | 0.000 | 0.000 | 0.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-gemma3-27b | raider-windows | windows-11-native | ik_llama.cpp | gemma3-27b | failed |
| ik_llama.cpp-gemma3-27b-json | raider-windows | windows-11-native | ik_llama.cpp | gemma3-27b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | gemma3-27b | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `d2f99c9c5a13` |
| ik_llama.cpp | gemma3-27b | incident | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `d2f99c9c5a13` |
| ik_llama.cpp | gemma3-27b | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `d2f99c9c5a13` |
| ik_llama.cpp | gemma3-27b | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `d2f99c9c5a13` |
| ik_llama.cpp | gemma3-27b-json | correction | 3 | 0 | 0/3 | unavailable | 16.27 | 8.174 | `775b42df101f` |
| ik_llama.cpp | gemma3-27b-json | incident | 3 | 0 | 0/3 | unavailable | 18.83 | 8.02 | `775b42df101f` |
| ik_llama.cpp | gemma3-27b-json | lecture | 3 | 0 | 0/3 | unavailable | 21.02 | 7.994 | `775b42df101f` |
| ik_llama.cpp | gemma3-27b-json | meeting | 3 | 0 | 3/3 | unavailable | 13.33 | 8.024 | `775b42df101f` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261223T115807Z-8aef676c-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
