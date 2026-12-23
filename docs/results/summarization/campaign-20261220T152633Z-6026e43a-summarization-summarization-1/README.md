# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-ik_llama.cpp-inkling-2-mini-latest-20261220t152618z`. Experiment run: `summarization-summarization-1`. Measured code: `cd968b198643351eeb631baa357853f978e3c315`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-79585a0b7f17 | model requests | 4 | 1/4 | 0.773 | 0.616 | 1.000 | 4 |
| summarization-summarization-1-c4855b5ed443 | model requests | 4 | 1/4 | 0.773 | 0.616 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-inkling-2-mini-latest | raider-windows | windows-11-native | ik_llama.cpp | inkling-2-mini-latest | succeeded |
| ik_llama.cpp-inkling-2-mini-latest-json | raider-windows | windows-11-native | ik_llama.cpp | inkling-2-mini-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | inkling-2-mini-latest | correction | 3 | 0 | 0/3 | unavailable | 6.226 | 91.06 | `c4855b5ed443` |
| ik_llama.cpp | inkling-2-mini-latest | incident | 3 | 0 | 0/3 | unavailable | 5.478 | 91.45 | `c4855b5ed443` |
| ik_llama.cpp | inkling-2-mini-latest | lecture | 3 | 0 | 0/3 | unavailable | 6.168 | 91.11 | `c4855b5ed443` |
| ik_llama.cpp | inkling-2-mini-latest | meeting | 3 | 0 | 3/3 | unavailable | 6.208 | 91.81 | `c4855b5ed443` |
| ik_llama.cpp | inkling-2-mini-latest-json | correction | 3 | 0 | 0/3 | unavailable | 6.559 | 86.44 | `79585a0b7f17` |
| ik_llama.cpp | inkling-2-mini-latest-json | incident | 3 | 0 | 0/3 | unavailable | 5.78 | 86.68 | `79585a0b7f17` |
| ik_llama.cpp | inkling-2-mini-latest-json | lecture | 3 | 0 | 0/3 | unavailable | 6.506 | 86.38 | `79585a0b7f17` |
| ik_llama.cpp | inkling-2-mini-latest-json | meeting | 3 | 0 | 3/3 | unavailable | 6.593 | 86.46 | `79585a0b7f17` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261220T152633Z-6026e43a-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
