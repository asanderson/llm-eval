# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-lmstudio-sum-gemma3-27b-20261210-163611`. Experiment run: `summarization-summarization-1`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-e836ac790e1f | model requests | 4 | 1/4 | 0.818 | 0.632 | 1.000 | 4 |
| summarization-summarization-1-f30e6297c143 | model requests | 4 | 0/4 | 0.000 | 0.000 | 0.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-gemma3-27b | raider-windows | windows-11-native | lmstudio | gemma3-27b | failed |
| lmstudio-gemma3-27b-json | raider-windows | windows-11-native | lmstudio | gemma3-27b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | gemma3-27b | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `f30e6297c143` |
| lmstudio | gemma3-27b | incident | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `f30e6297c143` |
| lmstudio | gemma3-27b | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `f30e6297c143` |
| lmstudio | gemma3-27b | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `f30e6297c143` |
| lmstudio | gemma3-27b-json | correction | 3 | 0 | 0/3 | unavailable | 3.985 | 33.38 | `e836ac790e1f` |
| lmstudio | gemma3-27b-json | incident | 3 | 0 | 0/3 | unavailable | 4.404 | 34.29 | `e836ac790e1f` |
| lmstudio | gemma3-27b-json | lecture | 3 | 0 | 0/3 | unavailable | 4.942 | 33.99 | `e836ac790e1f` |
| lmstudio | gemma3-27b-json | meeting | 3 | 0 | 3/3 | unavailable | 3.203 | 33.4 | `e836ac790e1f` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261210T213646Z-2cc2dfd1-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
