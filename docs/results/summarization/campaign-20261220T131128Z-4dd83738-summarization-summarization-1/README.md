# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-ik_llama.cpp-gpt-oss-20b-20261220t131116z`. Experiment run: `summarization-summarization-1`. Measured code: `cd968b198643351eeb631baa357853f978e3c315`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-0c91a3a2378a | model requests | 4 | 1/4 | 0.727 | 0.657 | 1.000 | 4 |
| summarization-summarization-1-516a571ef7f0 | model requests | 4 | 0/4 | 0.682 | 0.638 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-gpt-oss-20b | raider-windows | windows-11-native | ik_llama.cpp | gpt-oss-20b | succeeded |
| ik_llama.cpp-gpt-oss-20b-json | raider-windows | windows-11-native | ik_llama.cpp | gpt-oss-20b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | gpt-oss-20b | correction | 3 | 0 | 0/3 | unavailable | 3.478 | 201 | `0c91a3a2378a` |
| ik_llama.cpp | gpt-oss-20b | incident | 3 | 0 | 0/3 | unavailable | 2.77 | 201.1 | `0c91a3a2378a` |
| ik_llama.cpp | gpt-oss-20b | lecture | 3 | 0 | 0/3 | unavailable | 3.823 | 200.9 | `0c91a3a2378a` |
| ik_llama.cpp | gpt-oss-20b | meeting | 3 | 0 | 3/3 | unavailable | 2.253 | 200.7 | `0c91a3a2378a` |
| ik_llama.cpp | gpt-oss-20b-json | correction | 3 | 0 | 0/3 | unavailable | 3.756 | 186.1 | `516a571ef7f0` |
| ik_llama.cpp | gpt-oss-20b-json | incident | 3 | 0 | 0/3 | unavailable | 2.973 | 187.4 | `516a571ef7f0` |
| ik_llama.cpp | gpt-oss-20b-json | lecture | 3 | 0 | 0/3 | unavailable | 4.144 | 185.3 | `516a571ef7f0` |
| ik_llama.cpp | gpt-oss-20b-json | meeting | 3 | 0 | 0/3 | unavailable | 2.695 | 186.3 | `516a571ef7f0` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261220T131128Z-4dd83738-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
