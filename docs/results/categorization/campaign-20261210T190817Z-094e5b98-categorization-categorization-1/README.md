# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-lmstudio-cat-inkling-2-mini-latest-20261210-140742`. Experiment run: `categorization-categorization-1`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-4851b5009b0a | single-label | 8 | 0.125 | 0.1111 | 0.2222 | 1 | 0 | 7 / 0 / 0 |
| categorization-categorization-1-7caa9101d84e | single-label | 8 | 0.125 | 0.1111 | 0.2222 | 1 | 0 | 7 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-inkling-2-mini-latest | raider-windows | windows-11-native | lmstudio | inkling-2-mini-latest | failed |
| lmstudio-inkling-2-mini-latest-json | raider-windows | windows-11-native | lmstudio | inkling-2-mini-latest-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | inkling-2-mini-latest | text | 9 | 6 | 3/9 | unavailable | 1.318 | 93.33 | `7caa9101d84e` |
| lmstudio | inkling-2-mini-latest | transcript | 12 | 12 | 0/12 | unavailable | unavailable | unavailable | `7caa9101d84e` |
| lmstudio | inkling-2-mini-latest | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `7caa9101d84e` |
| lmstudio | inkling-2-mini-latest-json | text | 9 | 6 | 3/9 | unavailable | 1.326 | 92.77 | `4851b5009b0a` |
| lmstudio | inkling-2-mini-latest-json | transcript | 12 | 12 | 0/12 | unavailable | unavailable | unavailable | `4851b5009b0a` |
| lmstudio | inkling-2-mini-latest-json | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `4851b5009b0a` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261210T190817Z-094e5b98-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
