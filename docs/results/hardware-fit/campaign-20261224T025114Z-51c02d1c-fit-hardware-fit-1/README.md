# hardware-fit results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `fit8k-muse-glimmer15-30b-int4-q4k`. Experiment run: `fit-hardware-fit-1`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](hardware-fit-summary.json)

## Hardware fit evidence

| Job | Classification | Failure stage and reason | Configured window | Observed prompt tokens | Counted / measured | Peak headroom (MiB) | Rise basis (MiB) | Host model buffer (MiB, share of weights) |
|---|---|---|---:|---:|---:|---:|---|---:|
| fit-hardware-fit-1-f115eb42d099 | backend confirmed | — | 8192 | 22–45 | 27 / 27 | 5967.0 | weights minus host buffer 14238.2 | 721.4 (5 %) |
| fit-hardware-fit-1-6f8fcb897e4a | backend confirmed | — | 8192 | 164–187 | 27 / 27 | 5511.0 | weights minus host buffer 14238.2 | 721.4 (5 %) |

The rise check compares the rise of GPU memory with the weights, or with the weights minus the host model buffer when every layer was on the GPU and that buffer holds no more than the input tables of the artifact (the token and per-layer embeddings, which llama.cpp keeps in host memory). A rise basis of — means that the job drew no measured verdict (a projection, a fixture run, a refusal before the launch or a run whose requests did not all complete), or that its record predates the rule.

### Frozen VRAM predictions by runtime

| Runtime | Matched / attempts | False fits / assessed predicted fits | Headroom error pairs | Mean error (MiB) | Mean absolute error (MiB) |
|---|---:|---:|---:|---:|---:|
| ik_llama.cpp 4b410dc16a0a1a2857d2744f7e29f3e4a2145273 | 0 / 1 | 0 / 0 | 0 | — | — |
| koboldcpp 1.127.1 | 0 / 1 | 0 / 0 | 0 | — | — |

Headroom error equals observed minus predicted after-reserve headroom. False fits require a measured capacity or placement failure. Only backend-confirmed passes and attributable failures enter the assessed denominator. A run whose host model buffer holds 10 % or more of the weights is left out of the headroom pairs, because the projection counts every weight in VRAM.

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| muse-glimmer15-30b-int4-q4_k-ik_llama.cpp | raider-windows | windows-11-native | ik_llama.cpp | muse-glimmer15-30b-int4-q4_k | succeeded |
| muse-glimmer15-30b-int4-q4_k-koboldcpp | raider-windows | windows-11-native | koboldcpp | muse-glimmer15-30b-int4-q4_k | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | muse-glimmer15-30b-int4-q4_k | coding | 9 | 0 | 9/9 | unavailable | 3.072 | 40.63 | `6f8fcb897e4a` |
| ik_llama.cpp | muse-glimmer15-30b-int4-q4_k | math | 9 | 0 | 9/9 | unavailable | 2.64 | 40.6 | `6f8fcb897e4a` |
| ik_llama.cpp | muse-glimmer15-30b-int4-q4_k | reasoning | 9 | 0 | 6/9 | unavailable | 14.56 | 40.54 | `6f8fcb897e4a` |
| koboldcpp | muse-glimmer15-30b-int4-q4_k | coding | 9 | 0 | 9/9 | unavailable | 0.5902 | 3.416 | `f115eb42d099` |
| koboldcpp | muse-glimmer15-30b-int4-q4_k | math | 9 | 0 | 9/9 | unavailable | 0.591 | 3.384 | `f115eb42d099` |
| koboldcpp | muse-glimmer15-30b-int4-q4_k | reasoning | 9 | 0 | 6/9 | unavailable | 0.5879 | 3.469 | `f115eb42d099` |

![Request latency](../../../../diagrams/results/hardware-fit/campaign-20261224T025114Z-51c02d1c-fit-hardware-fit-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
