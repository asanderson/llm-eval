# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-s7-cat-halos-safety-reasoner-20261210-144431`. Experiment run: `categorization-categorization-1`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-a237f1bf768d | single-label | 8 | 0.875 | 0.8333 | 0.9333 | 7 | 1 | 0 / 0 / 0 |
| categorization-categorization-1-f4ed9e8e5a7d | single-label | 8 | 0.875 | 0.8333 | 0.9333 | 7 | 1 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-halos-safety-reasoner | raider-windows | windows-11-native | ollama | halos-safety-reasoner | succeeded |
| ollama-halos-safety-reasoner-json | raider-windows | windows-11-native | ollama | halos-safety-reasoner-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | halos-safety-reasoner | text | 9 | 0 | 6/9 | unavailable | 0.1311 | 87.92 | `f4ed9e8e5a7d` |
| ollama | halos-safety-reasoner | transcript | 12 | 0 | 12/12 | unavailable | 0.1478 | 85.6 | `f4ed9e8e5a7d` |
| ollama | halos-safety-reasoner | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.1595 | 81.5 | `f4ed9e8e5a7d` |
| ollama | halos-safety-reasoner-json | text | 9 | 0 | 6/9 | unavailable | 0.1433 | 79.35 | `a237f1bf768d` |
| ollama | halos-safety-reasoner-json | transcript | 12 | 0 | 12/12 | unavailable | 0.1537 | 83.54 | `a237f1bf768d` |
| ollama | halos-safety-reasoner-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.1572 | 82.71 | `a237f1bf768d` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261210T194441Z-10c7aa89-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
