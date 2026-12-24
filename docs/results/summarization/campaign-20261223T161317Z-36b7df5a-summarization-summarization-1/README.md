# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-s7-sum-deepseek-r1-32b-20261223-111231`. Experiment run: `summarization-summarization-1`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-465b0ba4de1a | model requests | 4 | 0/4 | 0.000 | 0.000 | 0.000 | 4 |
| summarization-summarization-1-a768d0b77bd6 | model requests | 4 | 0/4 | 0.636 | 0.570 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-deepseek-r1-32b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | deepseek-r1-32b | failed |
| ollama-deepseek-r1-32b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | deepseek-r1-32b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | deepseek-r1-32b | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `465b0ba4de1a` |
| ollama | deepseek-r1-32b | incident | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `465b0ba4de1a` |
| ollama | deepseek-r1-32b | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `465b0ba4de1a` |
| ollama | deepseek-r1-32b | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `465b0ba4de1a` |
| ollama | deepseek-r1-32b-json | correction | 3 | 0 | 0/3 | unavailable | 41.71 | 10.91 | `a768d0b77bd6` |
| ollama | deepseek-r1-32b-json | incident | 3 | 0 | 0/3 | unavailable | 35.88 | 12.12 | `a768d0b77bd6` |
| ollama | deepseek-r1-32b-json | lecture | 3 | 0 | 0/3 | unavailable | 32.58 | 13.17 | `a768d0b77bd6` |
| ollama | deepseek-r1-32b-json | meeting | 3 | 0 | 0/3 | unavailable | 30.84 | 12.29 | `a768d0b77bd6` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261223T161317Z-36b7df5a-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
