# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-llama.cpp-muse-glimmer-1.5-30b-effort-low-20261223t211140z`. Experiment run: `categorization-categorization-2`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-52549a0b2e13 | multi-label | 6 | 0.6667 | 0.7444 | 0.8421 | 4 | 0 | 2 / 0 / 0 |
| categorization-categorization-2-f4d2f6cb0cf4 | multi-label | 6 | 0.6667 | 0.7444 | 0.8421 | 4 | 0 | 2 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-muse-glimmer-1.5-30b-effort-low | raider-windows | windows-11-native | llama.cpp | muse-glimmer-1.5-30b-effort-low | failed |
| llama.cpp-muse-glimmer-1.5-30b-effort-low-json | raider-windows | windows-11-native | llama.cpp | muse-glimmer-1.5-30b-effort-low-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | muse-glimmer-1.5-30b-effort-low | text | 6 | 3 | 3/6 | unavailable | 1.562 | 39.7 | `52549a0b2e13` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low | transcript | 9 | 0 | 9/9 | unavailable | 1.391 | 39.54 | `52549a0b2e13` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `52549a0b2e13` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low-json | text | 6 | 3 | 3/6 | unavailable | 1.556 | 39.84 | `f4d2f6cb0cf4` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low-json | transcript | 9 | 0 | 9/9 | unavailable | 1.395 | 39.5 | `f4d2f6cb0cf4` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low-json | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `f4d2f6cb0cf4` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261223T211206Z-5722bf0a-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
