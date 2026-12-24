# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-s7-cat-muse-glimmer-1.5-30b-20261223-145723`. Experiment run: `categorization-categorization-2`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-5ece498b7481 | multi-label | 6 | 0.8333 | 0.8333 | 0.9524 | 5 | 0 | 1 / 0 / 0 |
| categorization-categorization-2-c6fc856c777f | multi-label | 6 | 0.8333 | 0.8333 | 0.9524 | 5 | 0 | 1 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-muse-glimmer-1.5-30b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | muse-glimmer-1.5-30b | failed |
| ollama-muse-glimmer-1.5-30b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | muse-glimmer-1.5-30b-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | muse-glimmer-1.5-30b | text | 6 | 3 | 3/6 | unavailable | 1.567 | 39.56 | `5ece498b7481` |
| ollama | muse-glimmer-1.5-30b | transcript | 9 | 0 | 9/9 | unavailable | 1.404 | 39.27 | `5ece498b7481` |
| ollama | muse-glimmer-1.5-30b | visual-evidence | 3 | 0 | 3/3 | unavailable | 3.034 | 39.89 | `5ece498b7481` |
| ollama | muse-glimmer-1.5-30b-json | text | 6 | 3 | 3/6 | unavailable | 1.574 | 39.38 | `c6fc856c777f` |
| ollama | muse-glimmer-1.5-30b-json | transcript | 9 | 0 | 9/9 | unavailable | 1.403 | 39.24 | `c6fc856c777f` |
| ollama | muse-glimmer-1.5-30b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 3.028 | 39.96 | `c6fc856c777f` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
