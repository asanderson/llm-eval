# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-s7-cat-halos-safety-reasoner-20261220-121117`. Experiment run: `categorization-categorization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-882bf845d817 | single-label | 8 | 0.875 | 0.8333 | 0.9333 | 7 | 1 | 0 / 0 / 0 |
| categorization-categorization-1-eb482e262c59 | single-label | 8 | 0.875 | 0.8333 | 0.9333 | 7 | 1 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-halos-safety-reasoner | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | halos-safety-reasoner | succeeded |
| ollama-halos-safety-reasoner-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | halos-safety-reasoner-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | halos-safety-reasoner | text | 9 | 0 | 6/9 | unavailable | 0.3038 | 39.5 | `882bf845d817` |
| ollama | halos-safety-reasoner | transcript | 12 | 0 | 12/12 | unavailable | 0.3454 | 37.47 | `882bf845d817` |
| ollama | halos-safety-reasoner | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.2134 | 60.93 | `882bf845d817` |
| ollama | halos-safety-reasoner-json | text | 9 | 0 | 6/9 | unavailable | 0.2566 | 46.76 | `eb482e262c59` |
| ollama | halos-safety-reasoner-json | transcript | 12 | 0 | 12/12 | unavailable | 0.3243 | 38.55 | `eb482e262c59` |
| ollama | halos-safety-reasoner-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.3675 | 35.37 | `eb482e262c59` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
