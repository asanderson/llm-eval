# hardware-fit results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `fit8k-muse-glimmer15-30b-int4-q4k`. Experiment run: `fit-hardware-fit-1`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](hardware-fit-summary.json)

## Hardware fit evidence

| Job | Classification | Failure stage and reason | Configured window | Observed prompt tokens | Counted / measured | Peak headroom (MiB) | Rise basis (MiB) | Host model buffer (MiB, share of weights) |
|---|---|---|---:|---:|---:|---:|---|---:|
| fit-hardware-fit-1-189564b41591 | backend confirmed | — | 8192 | 164–187 | 27 / 27 | 6225.0 | weights minus host buffer 14238.2 | 721.4 (5 %) |
| fit-hardware-fit-1-f115eb42d099 | backend confirmed | — | 8192 | 22–45 | 27 / 27 | 6124.0 | weights minus host buffer 14238.2 | 721.4 (5 %) |
| fit-hardware-fit-1-f9f4a956ffdf | backend confirmed | — | 8192 | 164–187 | 27 / 27 | 6425.0 | weights minus host buffer 14238.2 | 721.4 (5 %) |
| fit-hardware-fit-1-6f8fcb897e4a | inconclusive | backend_startup / run_incomplete | 8192 | — | 0 / 0 | 6050.0 | — | 721.4 (5 %) |
| fit-hardware-fit-1-32e4c2cc3042 | inconclusive | backend_startup / run_incomplete | 8192 | — | 0 / 0 | 21358.0 | — | — |

The rise check compares the rise of GPU memory with the weights, or with the weights minus the host model buffer when every layer was on the GPU and that buffer holds no more than the input tables of the artifact (the token and per-layer embeddings, which llama.cpp keeps in host memory). A rise basis of — means that the job drew no measured verdict (a projection, a fixture run, a refusal before the launch or a run whose requests did not all complete), or that its record predates the rule.

### Frozen VRAM predictions by runtime

| Runtime | Matched / attempts | False fits / assessed predicted fits | Headroom error pairs | Mean error (MiB) | Mean absolute error (MiB) |
|---|---:|---:|---:|---:|---:|
| ik_llama.cpp 40d4ad0bf0febae50bf9893b9ea82cbe8799402d | 0 / 1 | 0 / 0 | 0 | — | — |
| koboldcpp 1.126.1 | 0 / 1 | 0 / 0 | 0 | — | — |
| llama.cpp 868803eb50d0c014f8c68a6ab94a877e90920416 | 0 / 1 | 0 / 0 | 0 | — | — |
| lmstudio 0.4.30+2 | 0 / 1 | 0 / 0 | 0 | — | — |
| ollama 0.40.25 | 0 / 1 | 0 / 0 | 0 | — | — |

Headroom error equals observed minus predicted after-reserve headroom. False fits require a measured capacity or placement failure. Only backend-confirmed passes and attributable failures enter the assessed denominator. A run whose host model buffer holds 10 % or more of the weights is left out of the headroom pairs, because the projection counts every weight in VRAM.

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| muse-glimmer15-30b-int4-q4_k-ik_llama.cpp | raider-windows | windows-11-native | ik_llama.cpp | muse-glimmer15-30b-int4-q4_k | failed |
| muse-glimmer15-30b-int4-q4_k-koboldcpp | raider-windows | windows-11-native | koboldcpp | muse-glimmer15-30b-int4-q4_k | succeeded |
| muse-glimmer15-30b-int4-q4_k-llama.cpp | raider-windows | windows-11-native | llama.cpp | muse-glimmer15-30b-int4-q4_k | succeeded |
| muse-glimmer15-30b-int4-q4_k-lmstudio | raider-windows | windows-11-native | lmstudio | muse-glimmer15-30b-int4-q4_k | failed |
| muse-glimmer15-30b-int4-q4_k-ollama | raider-windows | windows-11-native | ollama | muse-glimmer15-30b-int4-q4_k | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | muse-glimmer15-30b-int4-q4_k | coding | 9 | 0 | 9/9 | unavailable | 0.6055 | 3.395 | `f115eb42d099` |
| koboldcpp | muse-glimmer15-30b-int4-q4_k | math | 9 | 0 | 9/9 | unavailable | 0.5901 | 3.389 | `f115eb42d099` |
| koboldcpp | muse-glimmer15-30b-int4-q4_k | reasoning | 9 | 0 | 6/9 | unavailable | 0.5892 | 3.468 | `f115eb42d099` |
| llama.cpp | muse-glimmer15-30b-int4-q4_k | coding | 9 | 0 | 9/9 | unavailable | 4.41 | 40.81 | `f9f4a956ffdf` |
| llama.cpp | muse-glimmer15-30b-int4-q4_k | math | 9 | 0 | 9/9 | unavailable | 4.522 | 40.61 | `f9f4a956ffdf` |
| llama.cpp | muse-glimmer15-30b-int4-q4_k | reasoning | 9 | 0 | 6/9 | unavailable | 11.76 | 40.91 | `f9f4a956ffdf` |
| ollama | muse-glimmer15-30b-int4-q4_k | coding | 9 | 0 | 9/9 | unavailable | 4.416 | 40.76 | `189564b41591` |
| ollama | muse-glimmer15-30b-int4-q4_k | math | 9 | 0 | 9/9 | unavailable | 4.525 | 40.66 | `189564b41591` |
| ollama | muse-glimmer15-30b-int4-q4_k | reasoning | 9 | 0 | 6/9 | unavailable | 11.75 | 40.97 | `189564b41591` |

![Request latency](../../../../diagrams/results/hardware-fit/campaign-20261223T185841Z-b7080b8c-fit-hardware-fit-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
