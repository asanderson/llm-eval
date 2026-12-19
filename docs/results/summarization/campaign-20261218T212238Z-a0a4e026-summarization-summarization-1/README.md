# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-wsl-sum-nemotron-3.5-lightning-latest-20261218-162139`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-94cfc5610806 | model requests | 4 | 1/4 | 0.727 | 0.614 | 1.000 | 4 |
| summarization-summarization-1-a974d0749c90 | model requests | 4 | 1/4 | 0.727 | 0.614 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-nemotron-3.5-lightning-latest | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | nemotron-3.5-lightning-latest | succeeded |
| ollama-nemotron-3.5-lightning-latest-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | nemotron-3.5-lightning-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | nemotron-3.5-lightning-latest | correction | 3 | 0 | 0/3 | unavailable | 2.788 | 42.68 | `a974d0749c90` |
| ollama | nemotron-3.5-lightning-latest | incident | 3 | 0 | 0/3 | unavailable | 2.145 | 56.87 | `a974d0749c90` |
| ollama | nemotron-3.5-lightning-latest | lecture | 3 | 0 | 0/3 | unavailable | 2.644 | 48.41 | `a974d0749c90` |
| ollama | nemotron-3.5-lightning-latest | meeting | 3 | 0 | 3/3 | unavailable | 3.205 | 31.2 | `a974d0749c90` |
| ollama | nemotron-3.5-lightning-latest-json | correction | 3 | 0 | 0/3 | unavailable | 2.831 | 42.04 | `94cfc5610806` |
| ollama | nemotron-3.5-lightning-latest-json | incident | 3 | 0 | 0/3 | unavailable | 3.253 | 37.5 | `94cfc5610806` |
| ollama | nemotron-3.5-lightning-latest-json | lecture | 3 | 0 | 0/3 | unavailable | 3.211 | 39.86 | `94cfc5610806` |
| ollama | nemotron-3.5-lightning-latest-json | meeting | 3 | 0 | 3/3 | unavailable | 2.859 | 34.98 | `94cfc5610806` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
