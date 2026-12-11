# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-lmstudio-cat-halos-safety-reasoner-20261210-144510`. Experiment run: `categorization-categorization-2`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-cd26bbeb1044 | multi-label | 6 | 0.6667 | 0.7778 | 0.9 | 5 | 0 | 1 / 0 / 0 |
| categorization-categorization-2-d271bc6f5499 | multi-label | 6 | 0.6667 | 0.7778 | 0.9 | 5 | 0 | 1 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-halos-safety-reasoner | raider-windows | windows-11-native | lmstudio | halos-safety-reasoner | failed |
| lmstudio-halos-safety-reasoner-json | raider-windows | windows-11-native | lmstudio | halos-safety-reasoner-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | halos-safety-reasoner | text | 6 | 3 | 3/6 | unavailable | 0.1662 | 90.26 | `d271bc6f5499` |
| lmstudio | halos-safety-reasoner | transcript | 9 | 0 | 9/9 | unavailable | 0.1725 | 88.39 | `d271bc6f5499` |
| lmstudio | halos-safety-reasoner | visual-evidence | 3 | 0 | 0/3 | unavailable | 0.1494 | 80.31 | `d271bc6f5499` |
| lmstudio | halos-safety-reasoner-json | text | 6 | 3 | 3/6 | unavailable | 0.1658 | 90.45 | `cd26bbeb1044` |
| lmstudio | halos-safety-reasoner-json | transcript | 9 | 0 | 9/9 | unavailable | 0.1728 | 88.15 | `cd26bbeb1044` |
| lmstudio | halos-safety-reasoner-json | visual-evidence | 3 | 0 | 0/3 | unavailable | 0.1509 | 79.54 | `cd26bbeb1044` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261210T194538Z-6fbfc7c9-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
