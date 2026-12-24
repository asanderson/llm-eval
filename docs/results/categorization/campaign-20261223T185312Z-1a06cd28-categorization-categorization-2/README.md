# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-koboldcpp-muse-glimmer-1.5-30b-20261223t185235z`. Experiment run: `categorization-categorization-2`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-297b02e11b97 | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |
| categorization-categorization-2-e77f71fb82f9 | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| koboldcpp-muse-glimmer-1.5-30b | raider-windows | windows-11-native | koboldcpp | muse-glimmer-1.5-30b | succeeded |
| koboldcpp-muse-glimmer-1.5-30b-json | raider-windows | windows-11-native | koboldcpp | muse-glimmer-1.5-30b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | muse-glimmer-1.5-30b | text | 6 | 0 | 6/6 | unavailable | 0.6409 | 25.46 | `e77f71fb82f9` |
| koboldcpp | muse-glimmer-1.5-30b | transcript | 9 | 0 | 9/9 | unavailable | 0.7003 | 26.22 | `e77f71fb82f9` |
| koboldcpp | muse-glimmer-1.5-30b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.6823 | 26.38 | `e77f71fb82f9` |
| koboldcpp | muse-glimmer-1.5-30b-json | text | 6 | 0 | 6/6 | unavailable | 0.6418 | 24.29 | `297b02e11b97` |
| koboldcpp | muse-glimmer-1.5-30b-json | transcript | 9 | 0 | 9/9 | unavailable | 0.7033 | 25.59 | `297b02e11b97` |
| koboldcpp | muse-glimmer-1.5-30b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.7184 | 25.05 | `297b02e11b97` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261223T185312Z-1a06cd28-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
