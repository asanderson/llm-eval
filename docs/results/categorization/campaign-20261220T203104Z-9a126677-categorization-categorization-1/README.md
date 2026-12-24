# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-ik_llama.cpp-gpt-oss-safeguard-20b-20261220t203020z`. Experiment run: `categorization-categorization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-1ff2ec65755e | single-label | 8 | 0.875 | 0.9444 | 0.9333 | 7 | 0 | 1 / 0 / 0 |
| categorization-categorization-1-9a01464617f5 | single-label | 8 | 0.875 | 0.9444 | 0.9333 | 7 | 0 | 1 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-gpt-oss-safeguard-20b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | gpt-oss-safeguard-20b | failed |
| ik_llama.cpp-gpt-oss-safeguard-20b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | gpt-oss-safeguard-20b-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | gpt-oss-safeguard-20b | text | 9 | 3 | 6/9 | unavailable | 0.377 | 189.9 | `9a01464617f5` |
| ik_llama.cpp | gpt-oss-safeguard-20b | transcript | 12 | 0 | 12/12 | unavailable | 0.4549 | 193.5 | `9a01464617f5` |
| ik_llama.cpp | gpt-oss-safeguard-20b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.6401 | 192.2 | `9a01464617f5` |
| ik_llama.cpp | gpt-oss-safeguard-20b-json | text | 9 | 3 | 6/9 | unavailable | 0.3692 | 192.4 | `1ff2ec65755e` |
| ik_llama.cpp | gpt-oss-safeguard-20b-json | transcript | 12 | 0 | 12/12 | unavailable | 0.4541 | 192.8 | `1ff2ec65755e` |
| ik_llama.cpp | gpt-oss-safeguard-20b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.637 | 193.1 | `1ff2ec65755e` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
