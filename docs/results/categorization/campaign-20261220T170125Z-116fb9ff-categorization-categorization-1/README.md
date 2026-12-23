# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-s7-cat-wemm-ecom-9b-20261220-120034`. Experiment run: `categorization-categorization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-aedf75b57066 | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |
| categorization-categorization-1-c4a8c7eb7e23 | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-wemm-ecom-9b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | wemm-ecom-9b | succeeded |
| ollama-wemm-ecom-9b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | wemm-ecom-9b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | wemm-ecom-9b | text | 9 | 0 | 9/9 | unavailable | 0.3339 | 41.93 | `aedf75b57066` |
| ollama | wemm-ecom-9b | transcript | 12 | 0 | 12/12 | unavailable | 0.3082 | 48.68 | `aedf75b57066` |
| ollama | wemm-ecom-9b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.3383 | 44.34 | `aedf75b57066` |
| ollama | wemm-ecom-9b-json | text | 9 | 0 | 9/9 | unavailable | 0.3343 | 41.87 | `c4a8c7eb7e23` |
| ollama | wemm-ecom-9b-json | transcript | 12 | 0 | 12/12 | unavailable | 0.3644 | 40.82 | `c4a8c7eb7e23` |
| ollama | wemm-ecom-9b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.3104 | 48.32 | `c4a8c7eb7e23` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
