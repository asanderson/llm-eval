# hardware-fit results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `raider-windows-hardware-fit`. Experiment run: `fit-hardware-fit-1`. Measured code: `e84f641fe4da0ea567f55dca49c73d73382036fd`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](hardware-fit-summary.json)

## Hardware fit evidence

| Job | Classification | Failure stage and reason | Configured window | Observed prompt tokens | Counted / measured | Peak headroom (MiB) |
|---|---|---|---:|---:|---:|---:|
| fit-hardware-fit-1-9414c2b2e983 | projected | — | 8192 | — | — | — |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| projection-measured-models | raider-windows | windows-11-native | projection | measured-models-gguf | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| projection | measured-models-gguf | exceeds-vram | 247 | 0 | unavailable | unavailable | unavailable | unavailable | `9414c2b2e983` |
| projection | measured-models-gguf | fits | 183 | 0 | unavailable | unavailable | unavailable | unavailable | `9414c2b2e983` |

![Request latency](../../../../diagrams/results/hardware-fit/campaign-20261211T112233Z-8d2b5700-fit-hardware-fit-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
