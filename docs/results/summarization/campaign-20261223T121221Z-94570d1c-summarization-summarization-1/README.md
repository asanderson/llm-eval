# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-llama.cpp-gemma3-27b-20261223t121137z`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-a85d8a68f07e | model requests | 4 | 1/4 | 0.818 | 0.626 | 1.000 | 4 |
| summarization-summarization-1-b5396015f004 | model requests | 4 | 0/4 | 0.000 | 0.000 | 0.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-gemma3-27b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | gemma3-27b | failed |
| llama.cpp-gemma3-27b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | gemma3-27b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | gemma3-27b | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `b5396015f004` |
| llama.cpp | gemma3-27b | incident | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `b5396015f004` |
| llama.cpp | gemma3-27b | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `b5396015f004` |
| llama.cpp | gemma3-27b | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `b5396015f004` |
| llama.cpp | gemma3-27b-json | correction | 3 | 0 | 0/3 | unavailable | 3.741 | 35.55 | `a85d8a68f07e` |
| llama.cpp | gemma3-27b-json | incident | 3 | 0 | 0/3 | unavailable | 4.73 | 35.73 | `a85d8a68f07e` |
| llama.cpp | gemma3-27b-json | lecture | 3 | 0 | 0/3 | unavailable | 5.08 | 35.83 | `a85d8a68f07e` |
| llama.cpp | gemma3-27b-json | meeting | 3 | 0 | 3/3 | unavailable | 3.109 | 34.41 | `a85d8a68f07e` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261223T121221Z-94570d1c-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
