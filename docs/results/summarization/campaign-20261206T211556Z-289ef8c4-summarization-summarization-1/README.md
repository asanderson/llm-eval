# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-lmstudio-sum-nemotron3-33b-20261206-161510`. Experiment run: `summarization-summarization-1`. Measured code: `789c2d8012207d126e665c4d4fbf3922ce76cb4f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-197bc71f6d1e | model requests | 4 | 1/4 | 0.727 | 0.615 | 1.000 | 4 |
| summarization-summarization-1-36db5cee16b5 | model requests | 4 | 0/4 | 0.091 | 0.094 | 0.250 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-nemotron3-33b | raider-windows | windows-11-native | lmstudio | nemotron3-33b | failed |
| lmstudio-nemotron3-33b-json | raider-windows | windows-11-native | lmstudio | nemotron3-33b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | nemotron3-33b | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `36db5cee16b5` |
| lmstudio | nemotron3-33b | incident | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `36db5cee16b5` |
| lmstudio | nemotron3-33b | lecture | 3 | 0 | 0/3 | unavailable | 5.104 | 24.29 | `36db5cee16b5` |
| lmstudio | nemotron3-33b | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `36db5cee16b5` |
| lmstudio | nemotron3-33b-json | correction | 3 | 0 | 0/3 | unavailable | 4.632 | 24.61 | `197bc71f6d1e` |
| lmstudio | nemotron3-33b-json | incident | 3 | 0 | 0/3 | unavailable | 5.082 | 24.2 | `197bc71f6d1e` |
| lmstudio | nemotron3-33b-json | lecture | 3 | 0 | 0/3 | unavailable | 4.993 | 24.84 | `197bc71f6d1e` |
| lmstudio | nemotron3-33b-json | meeting | 3 | 0 | 3/3 | unavailable | 5.125 | 24.59 | `197bc71f6d1e` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261206T211556Z-289ef8c4-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
