# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-koboldcpp-nemotron3-33b-20261218t232345z`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-312dc4a0d22c | model requests | 4 | 1/4 | 0.727 | 0.581 | 1.000 | 4 |
| summarization-summarization-1-3d09aaf966f5 | model requests | 4 | 1/4 | 0.591 | 0.461 | 0.750 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| koboldcpp-nemotron3-33b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | nemotron3-33b | failed |
| koboldcpp-nemotron3-33b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | nemotron3-33b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | nemotron3-33b | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `3d09aaf966f5` |
| koboldcpp | nemotron3-33b | incident | 3 | 0 | 0/3 | unavailable | 5.505 | 113.2 | `3d09aaf966f5` |
| koboldcpp | nemotron3-33b | lecture | 3 | 0 | 0/3 | unavailable | 6.112 | 117.8 | `3d09aaf966f5` |
| koboldcpp | nemotron3-33b | meeting | 3 | 0 | 3/3 | unavailable | 4.559 | 113 | `3d09aaf966f5` |
| koboldcpp | nemotron3-33b-json | correction | 3 | 0 | 0/3 | unavailable | 1.686 | 99.07 | `312dc4a0d22c` |
| koboldcpp | nemotron3-33b-json | incident | 3 | 0 | 0/3 | unavailable | 1.467 | 100.2 | `312dc4a0d22c` |
| koboldcpp | nemotron3-33b-json | lecture | 3 | 0 | 0/3 | unavailable | 1.498 | 98.79 | `312dc4a0d22c` |
| koboldcpp | nemotron3-33b-json | meeting | 3 | 0 | 3/3 | unavailable | 1.588 | 100.8 | `312dc4a0d22c` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
