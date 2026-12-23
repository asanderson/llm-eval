# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-koboldcpp-muse-glimmer-1.5-30b-20261223t195005z`. Experiment run: `summarization-summarization-1`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-bde8d873dabd | model requests | 4 | 1/4 | 0.773 | 0.608 | 1.000 | 4 |
| summarization-summarization-1-eaeb4e3c4dd8 | model requests | 4 | 1/4 | 0.773 | 0.608 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| koboldcpp-muse-glimmer-1.5-30b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | muse-glimmer-1.5-30b | succeeded |
| koboldcpp-muse-glimmer-1.5-30b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | muse-glimmer-1.5-30b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | muse-glimmer-1.5-30b | correction | 3 | 0 | 0/3 | unavailable | 3.775 | 33.12 | `bde8d873dabd` |
| koboldcpp | muse-glimmer-1.5-30b | incident | 3 | 0 | 0/3 | unavailable | 3.72 | 33.07 | `bde8d873dabd` |
| koboldcpp | muse-glimmer-1.5-30b | lecture | 3 | 0 | 0/3 | unavailable | 4.06 | 33.25 | `bde8d873dabd` |
| koboldcpp | muse-glimmer-1.5-30b | meeting | 3 | 0 | 3/3 | unavailable | 3.026 | 32.72 | `bde8d873dabd` |
| koboldcpp | muse-glimmer-1.5-30b-json | correction | 3 | 0 | 0/3 | unavailable | 3.856 | 32.41 | `eaeb4e3c4dd8` |
| koboldcpp | muse-glimmer-1.5-30b-json | incident | 3 | 0 | 0/3 | unavailable | 3.816 | 32.23 | `eaeb4e3c4dd8` |
| koboldcpp | muse-glimmer-1.5-30b-json | lecture | 3 | 0 | 0/3 | unavailable | 4.161 | 32.45 | `eaeb4e3c4dd8` |
| koboldcpp | muse-glimmer-1.5-30b-json | meeting | 3 | 0 | 3/3 | unavailable | 3.102 | 31.92 | `eaeb4e3c4dd8` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261223T195107Z-9ec4300e-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
