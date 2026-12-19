# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-lmstudio-cat-gemma4-31b-20261218-195613`. Experiment run: `categorization-categorization-2`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-7b51d95e10a5 | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |
| categorization-categorization-2-9c1c0556f7dc | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-gemma4-31b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | gemma4-31b | succeeded |
| lmstudio-gemma4-31b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | gemma4-31b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | gemma4-31b | text | 6 | 0 | 6/6 | unavailable | 0.6683 | 21.04 | `7b51d95e10a5` |
| lmstudio | gemma4-31b | transcript | 9 | 0 | 9/9 | unavailable | 0.7826 | 22.89 | `7b51d95e10a5` |
| lmstudio | gemma4-31b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.7949 | 22.64 | `7b51d95e10a5` |
| lmstudio | gemma4-31b-json | text | 6 | 0 | 6/6 | unavailable | 0.8446 | 22.63 | `9c1c0556f7dc` |
| lmstudio | gemma4-31b-json | transcript | 9 | 0 | 9/9 | unavailable | 0.9588 | 23.48 | `9c1c0556f7dc` |
| lmstudio | gemma4-31b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 1.412 | 26.2 | `9c1c0556f7dc` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
