# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-llama.cpp-muse-glimmer-1.5-30b-effort-low-20261223t212319z`. Experiment run: `categorization-categorization-1`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-7b893f606c31 | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |
| categorization-categorization-1-900de721497c | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-muse-glimmer-1.5-30b-effort-low | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | muse-glimmer-1.5-30b-effort-low | succeeded |
| llama.cpp-muse-glimmer-1.5-30b-effort-low-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | muse-glimmer-1.5-30b-effort-low-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | muse-glimmer-1.5-30b-effort-low | text | 9 | 0 | 9/9 | unavailable | 1.682 | 39.84 | `7b893f606c31` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low | transcript | 12 | 0 | 12/12 | unavailable | 1.447 | 39.68 | `7b893f606c31` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low | visual-evidence | 3 | 0 | 3/3 | unavailable | 1.877 | 39.95 | `7b893f606c31` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low-json | text | 9 | 0 | 9/9 | unavailable | 1.687 | 39.71 | `900de721497c` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low-json | transcript | 12 | 0 | 12/12 | unavailable | 1.45 | 39.64 | `900de721497c` |
| llama.cpp | muse-glimmer-1.5-30b-effort-low-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 1.879 | 39.91 | `900de721497c` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
