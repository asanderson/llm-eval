# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-koboldcpp-nemotron3-33b-20261218t163850z`. Experiment run: `categorization-categorization-1`. Measured code: `26c4f2b3459801cdd3f26d063d9f2f572e8de18e`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-86a1c629318f | single-label | 8 | 0.75 | 0.8889 | 0.8571 | 6 | 0 | 2 / 0 / 0 |
| categorization-categorization-1-b79e5bd85761 | single-label | 8 | 0.875 | 0.8333 | 0.9333 | 7 | 1 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| koboldcpp-nemotron3-33b | raider-windows | windows-11-native | koboldcpp | nemotron3-33b | failed |
| koboldcpp-nemotron3-33b-json | raider-windows | windows-11-native | koboldcpp | nemotron3-33b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | nemotron3-33b | text | 9 | 3 | 6/9 | unavailable | 0.7389 | 127.6 | `86a1c629318f` |
| koboldcpp | nemotron3-33b | transcript | 12 | 3 | 9/12 | unavailable | 0.6739 | 120.2 | `86a1c629318f` |
| koboldcpp | nemotron3-33b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.9199 | 133.7 | `86a1c629318f` |
| koboldcpp | nemotron3-33b-json | text | 9 | 0 | 6/9 | unavailable | 0.5919 | 30.41 | `b79e5bd85761` |
| koboldcpp | nemotron3-33b-json | transcript | 12 | 0 | 12/12 | unavailable | 0.5981 | 31.77 | `b79e5bd85761` |
| koboldcpp | nemotron3-33b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.5927 | 32.06 | `b79e5bd85761` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261218T163923Z-152e26f0-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
