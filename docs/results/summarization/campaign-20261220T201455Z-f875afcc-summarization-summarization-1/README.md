# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-s7-sum-laguna-xs-2.1-latest-20261220-151356`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-b3cb6b6c3846 | model requests | 4 | 1/4 | 0.773 | 0.614 | 1.000 | 4 |
| summarization-summarization-1-c7d1b5476167 | model requests | 4 | 1/4 | 0.773 | 0.614 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-laguna-xs-2.1-latest | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | laguna-xs-2.1-latest | succeeded |
| ollama-laguna-xs-2.1-latest-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | laguna-xs-2.1-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | laguna-xs-2.1-latest | correction | 3 | 0 | 0/3 | unavailable | 1.014 | 129.2 | `b3cb6b6c3846` |
| ollama | laguna-xs-2.1-latest | incident | 3 | 0 | 0/3 | unavailable | 0.9154 | 126.7 | `b3cb6b6c3846` |
| ollama | laguna-xs-2.1-latest | lecture | 3 | 0 | 0/3 | unavailable | 1.038 | 117.6 | `b3cb6b6c3846` |
| ollama | laguna-xs-2.1-latest | meeting | 3 | 0 | 3/3 | unavailable | 1.052 | 104.6 | `b3cb6b6c3846` |
| ollama | laguna-xs-2.1-latest-json | correction | 3 | 0 | 0/3 | unavailable | 0.9359 | 140 | `c7d1b5476167` |
| ollama | laguna-xs-2.1-latest-json | incident | 3 | 0 | 0/3 | unavailable | 0.8781 | 132.1 | `c7d1b5476167` |
| ollama | laguna-xs-2.1-latest-json | lecture | 3 | 0 | 0/3 | unavailable | 0.9399 | 129.8 | `c7d1b5476167` |
| ollama | laguna-xs-2.1-latest-json | meeting | 3 | 0 | 3/3 | unavailable | 1.151 | 95.55 | `c7d1b5476167` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261220T201455Z-f875afcc-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
