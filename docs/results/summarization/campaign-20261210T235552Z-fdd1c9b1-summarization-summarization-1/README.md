# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-s7-sum-laguna-xs-2.1-latest-20261210-185540`. Experiment run: `summarization-summarization-1`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-60c2bcdb1ff7 | model requests | 4 | 1/4 | 0.773 | 0.614 | 1.000 | 4 |
| summarization-summarization-1-75a5eacdd897 | model requests | 4 | 1/4 | 0.773 | 0.614 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-laguna-xs-2.1-latest | raider-windows | windows-11-native | ollama | laguna-xs-2.1-latest | succeeded |
| ollama-laguna-xs-2.1-latest-json | raider-windows | windows-11-native | ollama | laguna-xs-2.1-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | laguna-xs-2.1-latest | correction | 3 | 0 | 0/3 | unavailable | 0.6737 | 194.5 | `60c2bcdb1ff7` |
| ollama | laguna-xs-2.1-latest | incident | 3 | 0 | 0/3 | unavailable | 0.6057 | 191.5 | `60c2bcdb1ff7` |
| ollama | laguna-xs-2.1-latest | lecture | 3 | 0 | 0/3 | unavailable | 0.635 | 192.1 | `60c2bcdb1ff7` |
| ollama | laguna-xs-2.1-latest | meeting | 3 | 0 | 3/3 | unavailable | 0.5913 | 186 | `60c2bcdb1ff7` |
| ollama | laguna-xs-2.1-latest-json | correction | 3 | 0 | 0/3 | unavailable | 0.6783 | 193.1 | `75a5eacdd897` |
| ollama | laguna-xs-2.1-latest-json | incident | 3 | 0 | 0/3 | unavailable | 0.6014 | 192.9 | `75a5eacdd897` |
| ollama | laguna-xs-2.1-latest-json | lecture | 3 | 0 | 0/3 | unavailable | 0.6362 | 191.8 | `75a5eacdd897` |
| ollama | laguna-xs-2.1-latest-json | meeting | 3 | 0 | 3/3 | unavailable | 0.5807 | 189.4 | `75a5eacdd897` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261210T235552Z-fdd1c9b1-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
