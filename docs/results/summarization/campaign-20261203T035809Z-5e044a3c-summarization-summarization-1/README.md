# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-run7`. Experiment run: `summarization-summarization-1`. Measured code: `dabf6d5dd39ce90a28490f62c95380e3ded37f4a`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-0b82b3de2b62 | model requests | 4 | 1/4 | 0.500 | 0.469 | 1.000 | 4 |
| summarization-summarization-1-600260516dde | model requests | 4 | 1/4 | 0.727 | 0.594 | 1.000 | 4 |
| summarization-summarization-1-972697305412 | model requests | 4 | 0/4 | 0.000 | 0.000 | 0.000 | 4 |
| summarization-summarization-1-bc8cee0da84b | model requests | 4 | 1/4 | 0.773 | 0.598 | 1.000 | 4 |
| summarization-summarization-1-c4e0892e297b | model requests | 4 | 1/4 | 0.818 | 0.616 | 1.000 | 4 |
| summarization-summarization-1-eef0412959bd | model requests | 4 | 1/4 | 0.727 | 0.594 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-llama3.1-8b | raider-windows | windows-11-native | ollama | llama3.1-8b | failed |
| ollama-llama3.1-8b-json | raider-windows | windows-11-native | ollama | llama3.1-8b-json | succeeded |
| ollama-nemotron-3.5-lightning-latest | raider-windows | windows-11-native | ollama | nemotron-3.5-lightning-latest | succeeded |
| ollama-nemotron-3.5-lightning-latest-json | raider-windows | windows-11-native | ollama | nemotron-3.5-lightning-latest-json | succeeded |
| ollama-nemotron3-33b | raider-windows | windows-11-native | ollama | nemotron3-33b | succeeded |
| ollama-nemotron3-33b-json | raider-windows | windows-11-native | ollama | nemotron3-33b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | llama3.1-8b | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `972697305412` |
| ollama | llama3.1-8b | incident | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `972697305412` |
| ollama | llama3.1-8b | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `972697305412` |
| ollama | llama3.1-8b | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `972697305412` |
| ollama | llama3.1-8b-json | correction | 3 | 0 | 0/3 | unavailable | 0.4541 | 121.1 | `0b82b3de2b62` |
| ollama | llama3.1-8b-json | incident | 3 | 0 | 0/3 | unavailable | 0.7447 | 122.2 | `0b82b3de2b62` |
| ollama | llama3.1-8b-json | lecture | 3 | 0 | 0/3 | unavailable | 0.55 | 118.2 | `0b82b3de2b62` |
| ollama | llama3.1-8b-json | meeting | 3 | 0 | 3/3 | unavailable | 0.9783 | 122.7 | `0b82b3de2b62` |
| ollama | nemotron-3.5-lightning-latest | correction | 3 | 0 | 0/3 | unavailable | 0.9231 | 159.2 | `600260516dde` |
| ollama | nemotron-3.5-lightning-latest | incident | 3 | 0 | 0/3 | unavailable | 0.7582 | 160.9 | `600260516dde` |
| ollama | nemotron-3.5-lightning-latest | lecture | 3 | 0 | 0/3 | unavailable | 0.8362 | 153.1 | `600260516dde` |
| ollama | nemotron-3.5-lightning-latest | meeting | 3 | 0 | 3/3 | unavailable | 0.6565 | 152.3 | `600260516dde` |
| ollama | nemotron-3.5-lightning-latest-json | correction | 3 | 0 | 0/3 | unavailable | 0.947 | 155.2 | `eef0412959bd` |
| ollama | nemotron-3.5-lightning-latest-json | incident | 3 | 0 | 0/3 | unavailable | 0.757 | 161.2 | `eef0412959bd` |
| ollama | nemotron-3.5-lightning-latest-json | lecture | 3 | 0 | 0/3 | unavailable | 0.8519 | 150.3 | `eef0412959bd` |
| ollama | nemotron-3.5-lightning-latest-json | meeting | 3 | 0 | 3/3 | unavailable | 0.6635 | 150.7 | `eef0412959bd` |
| ollama | nemotron3-33b | correction | 3 | 0 | 0/3 | unavailable | 1.396 | 98.82 | `bc8cee0da84b` |
| ollama | nemotron3-33b | incident | 3 | 0 | 0/3 | unavailable | 1.29 | 97.69 | `bc8cee0da84b` |
| ollama | nemotron3-33b | lecture | 3 | 0 | 0/3 | unavailable | 1.351 | 98.47 | `bc8cee0da84b` |
| ollama | nemotron3-33b | meeting | 3 | 0 | 3/3 | unavailable | 1.474 | 101.7 | `bc8cee0da84b` |
| ollama | nemotron3-33b-json | correction | 3 | 0 | 0/3 | unavailable | 1.192 | 93.97 | `c4e0892e297b` |
| ollama | nemotron3-33b-json | incident | 3 | 0 | 0/3 | unavailable | 1.281 | 97.55 | `c4e0892e297b` |
| ollama | nemotron3-33b-json | lecture | 3 | 0 | 0/3 | unavailable | 1.498 | 95.45 | `c4e0892e297b` |
| ollama | nemotron3-33b-json | meeting | 3 | 0 | 3/3 | unavailable | 1.511 | 97.96 | `c4e0892e297b` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
