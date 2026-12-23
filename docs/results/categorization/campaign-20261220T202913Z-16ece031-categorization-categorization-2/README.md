# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-llama.cpp-gpt-oss-safeguard-20b-20261220t202830z`. Experiment run: `categorization-categorization-2`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-03d677f4304d | multi-label | 6 | 0.3333 | 0.3556 | 0.5333 | 2 | 0 | 4 / 0 / 0 |
| categorization-categorization-2-e153b2d0ad1e | multi-label | 6 | 0.5 | 0.5778 | 0.7059 | 3 | 0 | 3 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-gpt-oss-safeguard-20b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | gpt-oss-safeguard-20b | failed |
| llama.cpp-gpt-oss-safeguard-20b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | gpt-oss-safeguard-20b-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | gpt-oss-safeguard-20b | text | 6 | 3 | 3/6 | unavailable | 0.5877 | 187.2 | `03d677f4304d` |
| llama.cpp | gpt-oss-safeguard-20b | transcript | 9 | 6 | 3/9 | unavailable | 0.4935 | 192.5 | `03d677f4304d` |
| llama.cpp | gpt-oss-safeguard-20b | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `03d677f4304d` |
| llama.cpp | gpt-oss-safeguard-20b-json | text | 6 | 3 | 3/6 | unavailable | 0.5742 | 191.6 | `e153b2d0ad1e` |
| llama.cpp | gpt-oss-safeguard-20b-json | transcript | 9 | 3 | 6/9 | unavailable | 0.6331 | 190.8 | `e153b2d0ad1e` |
| llama.cpp | gpt-oss-safeguard-20b-json | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `e153b2d0ad1e` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
