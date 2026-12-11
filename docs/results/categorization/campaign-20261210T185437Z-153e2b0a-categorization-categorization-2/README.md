# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-s7-cat-gpt-oss-20b-20261210-135426`. Experiment run: `categorization-categorization-2`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-79c78dd31bdb | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |
| categorization-categorization-2-d8138ba14220 | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-gpt-oss-20b | raider-windows | windows-11-native | ollama | gpt-oss-20b | succeeded |
| ollama-gpt-oss-20b-json | raider-windows | windows-11-native | ollama | gpt-oss-20b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | gpt-oss-20b | text | 6 | 0 | 6/6 | unavailable | 0.2569 | 177.5 | `d8138ba14220` |
| ollama | gpt-oss-20b | transcript | 9 | 0 | 9/9 | unavailable | 0.3103 | 176.4 | `d8138ba14220` |
| ollama | gpt-oss-20b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.3708 | 178 | `d8138ba14220` |
| ollama | gpt-oss-20b-json | text | 6 | 0 | 6/6 | unavailable | 0.2498 | 175.8 | `79c78dd31bdb` |
| ollama | gpt-oss-20b-json | transcript | 9 | 0 | 9/9 | unavailable | 0.3033 | 177 | `79c78dd31bdb` |
| ollama | gpt-oss-20b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.3709 | 177.9 | `79c78dd31bdb` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261210T185437Z-153e2b0a-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
