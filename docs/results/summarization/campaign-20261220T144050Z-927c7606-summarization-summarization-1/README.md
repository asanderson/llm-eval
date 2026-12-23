# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-ik_llama.cpp-nemotron-3-nano-30b-20261220t143916z`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-1fa81532ea26 | model requests | 4 | 1/4 | 0.773 | 0.604 | 1.000 | 4 |
| summarization-summarization-1-fdaff086acd3 | model requests | 4 | 1/4 | 0.773 | 0.604 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-nemotron-3-nano-30b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | nemotron-3-nano-30b | succeeded |
| ik_llama.cpp-nemotron-3-nano-30b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | nemotron-3-nano-30b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | nemotron-3-nano-30b | correction | 3 | 0 | 0/3 | unavailable | 19.54 | 6.859 | `fdaff086acd3` |
| ik_llama.cpp | nemotron-3-nano-30b | incident | 3 | 0 | 0/3 | unavailable | 21.1 | 7.014 | `fdaff086acd3` |
| ik_llama.cpp | nemotron-3-nano-30b | lecture | 3 | 0 | 0/3 | unavailable | 22.43 | 7.001 | `fdaff086acd3` |
| ik_llama.cpp | nemotron-3-nano-30b | meeting | 3 | 0 | 3/3 | unavailable | 17.89 | 6.985 | `fdaff086acd3` |
| ik_llama.cpp | nemotron-3-nano-30b-json | correction | 3 | 0 | 0/3 | unavailable | 19.89 | 6.736 | `1fa81532ea26` |
| ik_llama.cpp | nemotron-3-nano-30b-json | incident | 3 | 0 | 0/3 | unavailable | 21.77 | 6.798 | `1fa81532ea26` |
| ik_llama.cpp | nemotron-3-nano-30b-json | lecture | 3 | 0 | 0/3 | unavailable | 23.18 | 6.772 | `1fa81532ea26` |
| ik_llama.cpp | nemotron-3-nano-30b-json | meeting | 3 | 0 | 3/3 | unavailable | 18.15 | 6.889 | `1fa81532ea26` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261220T144050Z-927c7606-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
