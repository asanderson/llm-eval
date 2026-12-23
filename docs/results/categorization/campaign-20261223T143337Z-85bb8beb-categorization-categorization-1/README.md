# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-lmstudio-cat-gemma4-26b-20261223-093240`. Experiment run: `categorization-categorization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-5e0d947fc4cd | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |
| categorization-categorization-1-a6e0fda2a9ab | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-gemma4-26b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | gemma4-26b | succeeded |
| lmstudio-gemma4-26b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | gemma4-26b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | gemma4-26b | text | 9 | 0 | 9/9 | unavailable | 0.1684 | 77.18 | `a6e0fda2a9ab` |
| lmstudio | gemma4-26b | transcript | 12 | 0 | 12/12 | unavailable | 0.1832 | 77.22 | `a6e0fda2a9ab` |
| lmstudio | gemma4-26b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.1955 | 76.71 | `a6e0fda2a9ab` |
| lmstudio | gemma4-26b-json | text | 9 | 0 | 9/9 | unavailable | 0.2248 | 80.08 | `5e0d947fc4cd` |
| lmstudio | gemma4-26b-json | transcript | 12 | 0 | 12/12 | unavailable | 0.2333 | 81.05 | `5e0d947fc4cd` |
| lmstudio | gemma4-26b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.2394 | 83.54 | `5e0d947fc4cd` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
