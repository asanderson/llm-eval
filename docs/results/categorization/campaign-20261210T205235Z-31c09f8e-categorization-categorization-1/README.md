# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-s7-cat-gpt-oss-safeguard-20b-20261210-155223`. Experiment run: `categorization-categorization-1`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-4a63ca1b38d6 | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |
| categorization-categorization-1-a04d41fadcba | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-gpt-oss-safeguard-20b | raider-windows | windows-11-native | ollama | gpt-oss-safeguard-20b | succeeded |
| ollama-gpt-oss-safeguard-20b-json | raider-windows | windows-11-native | ollama | gpt-oss-safeguard-20b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | gpt-oss-safeguard-20b | text | 9 | 0 | 9/9 | unavailable | 0.3185 | 143.3 | `a04d41fadcba` |
| ollama | gpt-oss-safeguard-20b | transcript | 12 | 0 | 12/12 | unavailable | 0.3303 | 144.1 | `a04d41fadcba` |
| ollama | gpt-oss-safeguard-20b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.3834 | 148.7 | `a04d41fadcba` |
| ollama | gpt-oss-safeguard-20b-json | text | 9 | 0 | 9/9 | unavailable | 0.3132 | 146.2 | `4a63ca1b38d6` |
| ollama | gpt-oss-safeguard-20b-json | transcript | 12 | 0 | 12/12 | unavailable | 0.3332 | 141.8 | `4a63ca1b38d6` |
| ollama | gpt-oss-safeguard-20b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.3788 | 150.5 | `4a63ca1b38d6` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261210T205235Z-31c09f8e-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
