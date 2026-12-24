# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-ik_llama.cpp-medgemma2-26b-20261223t134949z`. Experiment run: `categorization-categorization-2`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-002436b970cf | multi-label | 6 | 0.1667 | 0.1944 | 0.3077 | 1 | 1 | 4 / 0 / 0 |
| categorization-categorization-2-a1b959b37969 | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-medgemma2-26b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | medgemma2-26b | failed |
| ik_llama.cpp-medgemma2-26b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | medgemma2-26b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | medgemma2-26b | text | 6 | 3 | 0/6 | unavailable | 0.08266 | 133.1 | `002436b970cf` |
| ik_llama.cpp | medgemma2-26b | transcript | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `002436b970cf` |
| ik_llama.cpp | medgemma2-26b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.1333 | 135 | `002436b970cf` |
| ik_llama.cpp | medgemma2-26b-json | text | 6 | 0 | 6/6 | unavailable | 0.2511 | 129.1 | `a1b959b37969` |
| ik_llama.cpp | medgemma2-26b-json | transcript | 9 | 0 | 9/9 | unavailable | 0.2769 | 133.4 | `a1b959b37969` |
| ik_llama.cpp | medgemma2-26b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.2933 | 126.1 | `a1b959b37969` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
