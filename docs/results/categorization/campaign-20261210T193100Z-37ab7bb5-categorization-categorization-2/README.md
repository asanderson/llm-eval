# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-s7-cat-dr-tulu2-4b-20261210-143050`. Experiment run: `categorization-categorization-2`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-5ecddfeedc0f | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |
| categorization-categorization-2-85e3ed5edc20 | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-dr-tulu2-4b | raider-windows | windows-11-native | ollama | dr-tulu2-4b | succeeded |
| ollama-dr-tulu2-4b-json | raider-windows | windows-11-native | ollama | dr-tulu2-4b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | dr-tulu2-4b | text | 6 | 0 | 6/6 | unavailable | 0.1559 | 139.9 | `85e3ed5edc20` |
| ollama | dr-tulu2-4b | transcript | 9 | 0 | 9/9 | unavailable | 0.2126 | 150.5 | `85e3ed5edc20` |
| ollama | dr-tulu2-4b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.2158 | 148.3 | `85e3ed5edc20` |
| ollama | dr-tulu2-4b-json | text | 6 | 0 | 6/6 | unavailable | 0.1699 | 138 | `5ecddfeedc0f` |
| ollama | dr-tulu2-4b-json | transcript | 9 | 0 | 9/9 | unavailable | 0.2191 | 144.1 | `5ecddfeedc0f` |
| ollama | dr-tulu2-4b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.2141 | 149.4 | `5ecddfeedc0f` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261210T193100Z-37ab7bb5-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
