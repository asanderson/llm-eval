# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-run3`. Experiment run: `summarization-summarization-1`. Measured code: `329dc126510af06807032a66bc858eff2b408ecb`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-08b7edcefd94 | model requests | 4 | 1/4 | 0.818 | 0.614 | 1.000 | 4 |
| summarization-summarization-1-61f3f2e16b4a | model requests | 4 | 0/4 | 0.682 | 0.569 | 1.000 | 4 |
| summarization-summarization-1-ee57b8111787 | model requests | 4 | 0/4 | 0.000 | 0.000 | 0.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-gemma4-31b | raider-windows | windows-11-native | ollama | gemma4-31b | failed |
| ollama-gemma4-31b-json | raider-windows | windows-11-native | ollama | gemma4-31b-json | succeeded |
| ollama-muse-glimmer-30b | raider-windows | windows-11-native | ollama | muse-glimmer-30b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | gemma4-31b | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `ee57b8111787` |
| ollama | gemma4-31b | incident | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `ee57b8111787` |
| ollama | gemma4-31b | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `ee57b8111787` |
| ollama | gemma4-31b | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `ee57b8111787` |
| ollama | gemma4-31b-json | correction | 3 | 0 | 0/3 | unavailable | 3.836 | 31.28 | `61f3f2e16b4a` |
| ollama | gemma4-31b-json | incident | 3 | 0 | 0/3 | unavailable | 3.784 | 31.19 | `61f3f2e16b4a` |
| ollama | gemma4-31b-json | lecture | 3 | 0 | 0/3 | unavailable | 4.162 | 31.23 | `61f3f2e16b4a` |
| ollama | gemma4-31b-json | meeting | 3 | 0 | 0/3 | unavailable | 3.231 | 30.95 | `61f3f2e16b4a` |
| ollama | muse-glimmer-30b | correction | 3 | 0 | 0/3 | unavailable | 9.743 | 38.59 | `08b7edcefd94` |
| ollama | muse-glimmer-30b | incident | 3 | 0 | 0/3 | unavailable | 9.101 | 38.46 | `08b7edcefd94` |
| ollama | muse-glimmer-30b | lecture | 3 | 0 | 0/3 | unavailable | 9.315 | 38.54 | `08b7edcefd94` |
| ollama | muse-glimmer-30b | meeting | 3 | 0 | 3/3 | unavailable | 7.178 | 38.45 | `08b7edcefd94` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
