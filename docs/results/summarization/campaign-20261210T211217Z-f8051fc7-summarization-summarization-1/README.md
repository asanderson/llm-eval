# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-lmstudio-sum-mistral-small3.1-24b-20261210-161146`. Experiment run: `summarization-summarization-1`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-14d25a48b236 | model requests | 4 | 0/4 | 0.000 | 0.000 | 0.000 | 4 |
| summarization-summarization-1-7665711103d2 | model requests | 4 | 1/4 | 0.727 | 0.596 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-mistral-small3.1-24b | raider-windows | windows-11-native | lmstudio | mistral-small3.1-24b | failed |
| lmstudio-mistral-small3.1-24b-json | raider-windows | windows-11-native | lmstudio | mistral-small3.1-24b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | mistral-small3.1-24b | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `14d25a48b236` |
| lmstudio | mistral-small3.1-24b | incident | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `14d25a48b236` |
| lmstudio | mistral-small3.1-24b | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `14d25a48b236` |
| lmstudio | mistral-small3.1-24b | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `14d25a48b236` |
| lmstudio | mistral-small3.1-24b-json | correction | 3 | 0 | 0/3 | unavailable | 3.617 | 43.13 | `7665711103d2` |
| lmstudio | mistral-small3.1-24b-json | incident | 3 | 0 | 0/3 | unavailable | 4.325 | 43.46 | `7665711103d2` |
| lmstudio | mistral-small3.1-24b-json | lecture | 3 | 0 | 0/3 | unavailable | 4.486 | 43.47 | `7665711103d2` |
| lmstudio | mistral-small3.1-24b-json | meeting | 3 | 0 | 3/3 | unavailable | 3.514 | 43.54 | `7665711103d2` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261210T211217Z-f8051fc7-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
