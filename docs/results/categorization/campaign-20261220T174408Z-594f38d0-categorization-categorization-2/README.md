# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-llama.cpp-rwkv7-g1m-13.3b-20261220t174353z`. Experiment run: `categorization-categorization-2`. Measured code: `cd968b198643351eeb631baa357853f978e3c315`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-5478689e8457 | multi-label | 6 | 0 | 0 | 0 | 0 | 0 | 6 / 0 / 0 |
| categorization-categorization-2-fae929452f01 | multi-label | 6 | 0.8333 | 0.9444 | 0.9524 | 6 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-rwkv7-g1m-13.3b | raider-windows | windows-11-native | llama.cpp | rwkv7-g1m-13.3b | failed |
| llama.cpp-rwkv7-g1m-13.3b-json | raider-windows | windows-11-native | llama.cpp | rwkv7-g1m-13.3b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | rwkv7-g1m-13.3b | text | 6 | 6 | 0/6 | unavailable | unavailable | unavailable | `5478689e8457` |
| llama.cpp | rwkv7-g1m-13.3b | transcript | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `5478689e8457` |
| llama.cpp | rwkv7-g1m-13.3b | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `5478689e8457` |
| llama.cpp | rwkv7-g1m-13.3b-json | text | 6 | 0 | 6/6 | unavailable | 0.7806 | 47.48 | `fae929452f01` |
| llama.cpp | rwkv7-g1m-13.3b-json | transcript | 9 | 0 | 9/9 | unavailable | 0.8821 | 45.35 | `fae929452f01` |
| llama.cpp | rwkv7-g1m-13.3b-json | visual-evidence | 3 | 0 | 0/3 | unavailable | 0.5479 | 27.38 | `fae929452f01` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T174408Z-594f38d0-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
