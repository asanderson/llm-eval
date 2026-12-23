# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-lmstudio-cat-halos-safety-reasoner-20261220-121241`. Experiment run: `categorization-categorization-2`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-3e4ea5e41a89 | multi-label | 6 | 0.8333 | 0.9444 | 0.9524 | 6 | 0 | 0 / 0 / 0 |
| categorization-categorization-2-639e48895f7a | multi-label | 6 | 0.8333 | 0.9444 | 0.9524 | 6 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-halos-safety-reasoner | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | halos-safety-reasoner | succeeded |
| lmstudio-halos-safety-reasoner-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | halos-safety-reasoner-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | halos-safety-reasoner | text | 6 | 0 | 6/6 | unavailable | 0.4248 | 30.59 | `639e48895f7a` |
| lmstudio | halos-safety-reasoner | transcript | 9 | 0 | 9/9 | unavailable | 0.4396 | 34.12 | `639e48895f7a` |
| lmstudio | halos-safety-reasoner | visual-evidence | 3 | 0 | 0/3 | unavailable | 0.4024 | 29.82 | `639e48895f7a` |
| lmstudio | halos-safety-reasoner-json | text | 6 | 0 | 6/6 | unavailable | 0.445 | 28.43 | `3e4ea5e41a89` |
| lmstudio | halos-safety-reasoner-json | transcript | 9 | 0 | 9/9 | unavailable | 0.3719 | 37.65 | `3e4ea5e41a89` |
| lmstudio | halos-safety-reasoner-json | visual-evidence | 3 | 0 | 0/3 | unavailable | 0.4275 | 28.07 | `3e4ea5e41a89` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
