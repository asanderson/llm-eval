# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-ik_llama.cpp-gpt-oss-20b-20261220t131953z`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-68f796dc5135 | model requests | 4 | 0/4 | 0.682 | 0.638 | 1.000 | 4 |
| summarization-summarization-1-a80c19d56541 | model requests | 4 | 1/4 | 0.727 | 0.657 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-gpt-oss-20b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | gpt-oss-20b | succeeded |
| ik_llama.cpp-gpt-oss-20b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | gpt-oss-20b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | gpt-oss-20b | correction | 3 | 0 | 0/3 | unavailable | 3.549 | 197 | `a80c19d56541` |
| ik_llama.cpp | gpt-oss-20b | incident | 3 | 0 | 0/3 | unavailable | 2.845 | 195.8 | `a80c19d56541` |
| ik_llama.cpp | gpt-oss-20b | lecture | 3 | 0 | 0/3 | unavailable | 3.899 | 197 | `a80c19d56541` |
| ik_llama.cpp | gpt-oss-20b | meeting | 3 | 0 | 3/3 | unavailable | 2.306 | 196 | `a80c19d56541` |
| ik_llama.cpp | gpt-oss-20b-json | correction | 3 | 0 | 0/3 | unavailable | 3.617 | 193.3 | `68f796dc5135` |
| ik_llama.cpp | gpt-oss-20b-json | incident | 3 | 0 | 0/3 | unavailable | 2.891 | 192.7 | `68f796dc5135` |
| ik_llama.cpp | gpt-oss-20b-json | lecture | 3 | 0 | 0/3 | unavailable | 3.989 | 192.5 | `68f796dc5135` |
| ik_llama.cpp | gpt-oss-20b-json | meeting | 3 | 0 | 0/3 | unavailable | 2.613 | 192.1 | `68f796dc5135` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261220T132046Z-d42ced3d-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
