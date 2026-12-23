# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-lmstudio-sum-laguna-xs-2.1-latest-20261220-151739`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-64e27b8cc59c | model requests | 4 | 1/4 | 0.773 | 0.611 | 1.000 | 4 |
| summarization-summarization-1-69cf4fede291 | model requests | 4 | 1/4 | 0.773 | 0.611 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-laguna-xs-2.1-latest | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | laguna-xs-2.1-latest | succeeded |
| lmstudio-laguna-xs-2.1-latest-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | laguna-xs-2.1-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | laguna-xs-2.1-latest | correction | 3 | 0 | 0/3 | unavailable | 1.432 | 93.59 | `69cf4fede291` |
| lmstudio | laguna-xs-2.1-latest | incident | 3 | 0 | 0/3 | unavailable | 1.379 | 84.14 | `69cf4fede291` |
| lmstudio | laguna-xs-2.1-latest | lecture | 3 | 0 | 0/3 | unavailable | 1.365 | 88.65 | `69cf4fede291` |
| lmstudio | laguna-xs-2.1-latest | meeting | 3 | 0 | 3/3 | unavailable | 1.346 | 81.72 | `69cf4fede291` |
| lmstudio | laguna-xs-2.1-latest-json | correction | 3 | 0 | 0/3 | unavailable | 1.3 | 103 | `64e27b8cc59c` |
| lmstudio | laguna-xs-2.1-latest-json | incident | 3 | 0 | 0/3 | unavailable | 1.257 | 92.29 | `64e27b8cc59c` |
| lmstudio | laguna-xs-2.1-latest-json | lecture | 3 | 0 | 0/3 | unavailable | 1.09 | 111 | `64e27b8cc59c` |
| lmstudio | laguna-xs-2.1-latest-json | meeting | 3 | 0 | 3/3 | unavailable | 1.087 | 101.2 | `64e27b8cc59c` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261220T201836Z-e155b8a6-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
