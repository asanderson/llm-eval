# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-ik_llama.cpp-medgemma2-e4b-20261223t110416z`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-19682b9e98b6 | model requests | 4 | 0/4 | 0.000 | 0.000 | 0.000 | 4 |
| summarization-summarization-1-9367d356cda2 | model requests | 4 | 1/4 | 0.773 | 0.610 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-medgemma2-e4b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | medgemma2-e4b | failed |
| ik_llama.cpp-medgemma2-e4b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | medgemma2-e4b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | medgemma2-e4b | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `19682b9e98b6` |
| ik_llama.cpp | medgemma2-e4b | incident | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `19682b9e98b6` |
| ik_llama.cpp | medgemma2-e4b | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `19682b9e98b6` |
| ik_llama.cpp | medgemma2-e4b | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `19682b9e98b6` |
| ik_llama.cpp | medgemma2-e4b-json | correction | 3 | 0 | 0/3 | unavailable | 2.086 | 89.18 | `9367d356cda2` |
| ik_llama.cpp | medgemma2-e4b-json | incident | 3 | 0 | 0/3 | unavailable | 2.253 | 88.78 | `9367d356cda2` |
| ik_llama.cpp | medgemma2-e4b-json | lecture | 3 | 0 | 0/3 | unavailable | 2.111 | 89.05 | `9367d356cda2` |
| ik_llama.cpp | medgemma2-e4b-json | meeting | 3 | 0 | 3/3 | unavailable | 1.812 | 88.85 | `9367d356cda2` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261223T110510Z-cf103437-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
