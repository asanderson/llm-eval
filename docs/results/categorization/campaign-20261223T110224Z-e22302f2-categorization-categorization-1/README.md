# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-ik_llama.cpp-medgemma2-e4b-20261223t110129z`. Experiment run: `categorization-categorization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-19682b9e98b6 | single-label | 8 | 0.75 | 0.8889 | 0.8571 | 6 | 0 | 2 / 0 / 0 |
| categorization-categorization-1-9367d356cda2 | single-label | 8 | 0 | 0 | 0 | 0 | 0 | 8 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-medgemma2-e4b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | medgemma2-e4b | failed |
| ik_llama.cpp-medgemma2-e4b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | medgemma2-e4b-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | medgemma2-e4b | text | 9 | 3 | 6/9 | unavailable | 0.1446 | 89.92 | `19682b9e98b6` |
| ik_llama.cpp | medgemma2-e4b | transcript | 12 | 0 | 12/12 | unavailable | 0.1624 | 89.88 | `19682b9e98b6` |
| ik_llama.cpp | medgemma2-e4b | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `19682b9e98b6` |
| ik_llama.cpp | medgemma2-e4b-json | text | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `9367d356cda2` |
| ik_llama.cpp | medgemma2-e4b-json | transcript | 12 | 12 | 0/12 | unavailable | unavailable | unavailable | `9367d356cda2` |
| ik_llama.cpp | medgemma2-e4b-json | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `9367d356cda2` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
