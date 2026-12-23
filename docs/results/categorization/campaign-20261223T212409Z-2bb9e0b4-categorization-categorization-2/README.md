# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-llama.cpp-muse-glimmer-1.5-30b-effort-low-20261223t212319z`. Experiment run: `categorization-categorization-2`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-7b893f606c31 | multi-label | 6 | 0.6667 | 0.7444 | 0.8421 | 4 | 0 | 2 / 0 / 0 |
| categorization-categorization-2-900de721497c | multi-label | 6 | 0.6667 | 0.7444 | 0.8421 | 4 | 0 | 2 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-muse-glimmer-1.5-30b-effort-low | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | muse-glimmer-1.5-30b-effort-low | failed |
| llama.cpp-muse-glimmer-1.5-30b-effort-low-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | muse-glimmer-1.5-30b-effort-low-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | muse-glimmer-1.5-30b-effort-low | text | 6 | 3 | 3/6 | unavailable | 1.553 | 39.92 | `7b893f606c31` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low | transcript | 9 | 0 | 9/9 | unavailable | 1.39 | 39.6 | `7b893f606c31` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `7b893f606c31` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low-json | text | 6 | 3 | 3/6 | unavailable | 1.557 | 39.81 | `900de721497c` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low-json | transcript | 9 | 0 | 9/9 | unavailable | 1.39 | 39.59 | `900de721497c` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low-json | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `900de721497c` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
