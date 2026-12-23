# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-ik_llama.cpp-laguna-xs-2.1-latest-20261220t200411z`. Experiment run: `summarization-summarization-1`. Measured code: `cd968b198643351eeb631baa357853f978e3c315`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-8ca1e9ad4cc2 | model requests | 4 | 2/4 | 0.818 | 0.612 | 1.000 | 4 |
| summarization-summarization-1-b15b0dc41080 | model requests | 4 | 2/4 | 0.818 | 0.612 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-laguna-xs-2.1-latest | raider-windows | windows-11-native | ik_llama.cpp | laguna-xs-2.1-latest | succeeded |
| ik_llama.cpp-laguna-xs-2.1-latest-json | raider-windows | windows-11-native | ik_llama.cpp | laguna-xs-2.1-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | laguna-xs-2.1-latest | correction | 3 | 0 | 3/3 | unavailable | 0.6925 | 190.6 | `b15b0dc41080` |
| ik_llama.cpp | laguna-xs-2.1-latest | incident | 3 | 0 | 0/3 | unavailable | 0.5957 | 194.7 | `b15b0dc41080` |
| ik_llama.cpp | laguna-xs-2.1-latest | lecture | 3 | 0 | 0/3 | unavailable | 0.5845 | 193.3 | `b15b0dc41080` |
| ik_llama.cpp | laguna-xs-2.1-latest | meeting | 3 | 0 | 3/3 | unavailable | 0.5681 | 193.6 | `b15b0dc41080` |
| ik_llama.cpp | laguna-xs-2.1-latest-json | correction | 3 | 0 | 3/3 | unavailable | 0.6983 | 189 | `8ca1e9ad4cc2` |
| ik_llama.cpp | laguna-xs-2.1-latest-json | incident | 3 | 0 | 0/3 | unavailable | 0.6214 | 186.7 | `8ca1e9ad4cc2` |
| ik_llama.cpp | laguna-xs-2.1-latest-json | lecture | 3 | 0 | 0/3 | unavailable | 0.6081 | 185.8 | `8ca1e9ad4cc2` |
| ik_llama.cpp | laguna-xs-2.1-latest-json | meeting | 3 | 0 | 3/3 | unavailable | 0.593 | 185.5 | `8ca1e9ad4cc2` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261220T200427Z-f9fcf489-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
