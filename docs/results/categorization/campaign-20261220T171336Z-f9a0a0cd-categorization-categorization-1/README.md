# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-lmstudio-cat-halos-safety-reasoner-20261220-121241`. Experiment run: `categorization-categorization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-3e4ea5e41a89 | single-label | 8 | 0.875 | 0.8333 | 0.9333 | 7 | 1 | 0 / 0 / 0 |
| categorization-categorization-1-639e48895f7a | single-label | 8 | 0.875 | 0.8333 | 0.9333 | 7 | 1 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-halos-safety-reasoner | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | halos-safety-reasoner | succeeded |
| lmstudio-halos-safety-reasoner-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | halos-safety-reasoner-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | halos-safety-reasoner | text | 9 | 0 | 6/9 | unavailable | 0.3964 | 30.27 | `639e48895f7a` |
| lmstudio | halos-safety-reasoner | transcript | 12 | 0 | 12/12 | unavailable | 0.4202 | 30.94 | `639e48895f7a` |
| lmstudio | halos-safety-reasoner | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.4295 | 30.27 | `639e48895f7a` |
| lmstudio | halos-safety-reasoner-json | text | 9 | 0 | 6/9 | unavailable | 0.4855 | 24.58 | `3e4ea5e41a89` |
| lmstudio | halos-safety-reasoner-json | transcript | 12 | 0 | 12/12 | unavailable | 0.4665 | 27.36 | `3e4ea5e41a89` |
| lmstudio | halos-safety-reasoner-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.454 | 28.63 | `3e4ea5e41a89` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
