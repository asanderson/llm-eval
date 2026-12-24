# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-llama.cpp-gpt-oss-20b-20261220t131528z`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-9d1b8660ddd2 | model requests | 4 | 0/4 | 0.727 | 0.590 | 1.000 | 4 |
| summarization-summarization-1-dcbaa6a1bffb | model requests | 4 | 1/4 | 0.773 | 0.606 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-gpt-oss-20b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | gpt-oss-20b | failed |
| llama.cpp-gpt-oss-20b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | gpt-oss-20b-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | gpt-oss-20b | correction | 3 | 0 | 0/3 | unavailable | 3.053 | 190.3 | `dcbaa6a1bffb` |
| llama.cpp | gpt-oss-20b | incident | 3 | 0 | 0/3 | unavailable | 3.613 | 190.4 | `dcbaa6a1bffb` |
| llama.cpp | gpt-oss-20b | lecture | 3 | 0 | 0/3 | unavailable | 3.368 | 190.3 | `dcbaa6a1bffb` |
| llama.cpp | gpt-oss-20b | meeting | 3 | 0 | 3/3 | unavailable | 1.274 | 190.7 | `dcbaa6a1bffb` |
| llama.cpp | gpt-oss-20b-json | correction | 3 | 0 | 0/3 | unavailable | 3.046 | 190.4 | `9d1b8660ddd2` |
| llama.cpp | gpt-oss-20b-json | incident | 3 | 0 | 0/3 | unavailable | 3.338 | 190.5 | `9d1b8660ddd2` |
| llama.cpp | gpt-oss-20b-json | lecture | 3 | 1 | 0/3 | unavailable | 2.886 | 190.2 | `9d1b8660ddd2` |
| llama.cpp | gpt-oss-20b-json | meeting | 3 | 0 | 0/3 | unavailable | 3.062 | 190.1 | `9d1b8660ddd2` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261220T131623Z-87aebbeb-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
