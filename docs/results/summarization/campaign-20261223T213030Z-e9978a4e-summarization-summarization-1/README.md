# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-llama.cpp-muse-glimmer-1.5-30b-effort-low-20261223t212740z`. Experiment run: `summarization-summarization-1`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-7b893f606c31 | model requests | 4 | 1/4 | 0.773 | 0.609 | 1.000 | 4 |
| summarization-summarization-1-900de721497c | model requests | 4 | 1/4 | 0.773 | 0.609 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-muse-glimmer-1.5-30b-effort-low | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | muse-glimmer-1.5-30b-effort-low | succeeded |
| llama.cpp-muse-glimmer-1.5-30b-effort-low-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | muse-glimmer-1.5-30b-effort-low-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | muse-glimmer-1.5-30b-effort-low | correction | 3 | 0 | 0/3 | unavailable | 5.048 | 40.61 | `7b893f606c31` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low | incident | 3 | 0 | 0/3 | unavailable | 5.93 | 40.64 | `7b893f606c31` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low | lecture | 3 | 0 | 0/3 | unavailable | 6.156 | 40.61 | `7b893f606c31` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low | meeting | 3 | 0 | 3/3 | unavailable | 4.952 | 40.59 | `7b893f606c31` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low-json | correction | 3 | 0 | 0/3 | unavailable | 5.047 | 40.62 | `900de721497c` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low-json | incident | 3 | 0 | 0/3 | unavailable | 5.936 | 40.6 | `900de721497c` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low-json | lecture | 3 | 0 | 0/3 | unavailable | 6.161 | 40.58 | `900de721497c` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low-json | meeting | 3 | 0 | 3/3 | unavailable | 4.951 | 40.59 | `900de721497c` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261223T213030Z-e9978a4e-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
