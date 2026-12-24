# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-ik_llama.cpp-muse-glimmer-1.5-30b-effort-low-20261224t031127z`. Experiment run: `categorization-categorization-2`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-7952f70b5293 | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |
| categorization-categorization-2-ced2ba920444 | multi-label | 6 | 0.6667 | 0.7444 | 0.8421 | 4 | 0 | 2 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-muse-glimmer-1.5-30b-effort-low | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | muse-glimmer-1.5-30b-effort-low | failed |
| ik_llama.cpp-muse-glimmer-1.5-30b-effort-low-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | muse-glimmer-1.5-30b-effort-low-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low | text | 6 | 3 | 3/6 | unavailable | 1.54 | 40.27 | `ced2ba920444` |
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low | transcript | 9 | 0 | 9/9 | unavailable | 1.368 | 40.21 | `ced2ba920444` |
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `ced2ba920444` |
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low-json | text | 6 | 0 | 6/6 | unavailable | 0.6808 | 32.82 | `7952f70b5293` |
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low-json | transcript | 9 | 0 | 9/9 | unavailable | 0.7225 | 34.61 | `7952f70b5293` |
| ik_llama.cpp | muse-glimmer-1.5-30b-effort-low-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.724 | 34.53 | `7952f70b5293` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
