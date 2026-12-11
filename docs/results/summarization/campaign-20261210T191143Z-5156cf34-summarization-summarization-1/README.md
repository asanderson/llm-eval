# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-lmstudio-sum-inkling-2-mini-latest-20261210-141108`. Experiment run: `summarization-summarization-1`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-4851b5009b0a | model requests | 4 | 1/4 | 0.773 | 0.621 | 1.000 | 4 |
| summarization-summarization-1-7caa9101d84e | model requests | 4 | 1/4 | 0.773 | 0.621 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-inkling-2-mini-latest | raider-windows | windows-11-native | lmstudio | inkling-2-mini-latest | succeeded |
| lmstudio-inkling-2-mini-latest-json | raider-windows | windows-11-native | lmstudio | inkling-2-mini-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | inkling-2-mini-latest | correction | 3 | 0 | 0/3 | unavailable | 6.206 | 97.48 | `7caa9101d84e` |
| lmstudio | inkling-2-mini-latest | incident | 3 | 0 | 0/3 | unavailable | 6.185 | 97.34 | `7caa9101d84e` |
| lmstudio | inkling-2-mini-latest | lecture | 3 | 0 | 0/3 | unavailable | 7.111 | 97.46 | `7caa9101d84e` |
| lmstudio | inkling-2-mini-latest | meeting | 3 | 0 | 3/3 | unavailable | 6.739 | 97.94 | `7caa9101d84e` |
| lmstudio | inkling-2-mini-latest-json | correction | 3 | 0 | 0/3 | unavailable | 6.243 | 96.91 | `4851b5009b0a` |
| lmstudio | inkling-2-mini-latest-json | incident | 3 | 0 | 0/3 | unavailable | 6.207 | 96.98 | `4851b5009b0a` |
| lmstudio | inkling-2-mini-latest-json | lecture | 3 | 0 | 0/3 | unavailable | 7.138 | 97.09 | `4851b5009b0a` |
| lmstudio | inkling-2-mini-latest-json | meeting | 3 | 0 | 3/3 | unavailable | 6.781 | 97.34 | `4851b5009b0a` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261210T191143Z-5156cf34-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
