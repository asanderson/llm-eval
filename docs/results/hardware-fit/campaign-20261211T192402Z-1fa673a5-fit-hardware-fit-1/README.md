# hardware-fit results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `fit8k-muse-glimmer-30b-kquant-q4km`. Experiment run: `fit-hardware-fit-1`. Measured code: `36661c964703c7703b4d245b1551bd9a35ce5797`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](hardware-fit-summary.json)

## Hardware fit evidence

| Job | Classification | Failure stage and reason | Configured window | Observed prompt tokens | Counted / measured | Peak headroom (MiB) | Rise basis (MiB) | Host model buffer (MiB, share of weights) |
|---|---|---|---:|---:|---:|---:|---|---:|
| fit-hardware-fit-1-60a5c0d1d881 | backend confirmed | — | 8192 | 68–91 | 27 / 27 | 5147.0 | weights minus host buffer 15259.0 | 721.4 (5 %) |
| fit-hardware-fit-1-763411199d80 | backend confirmed | — | 8192 | 22–45 | 27 / 27 | 5063.0 | weights minus host buffer 15259.0 | 721.4 (5 %) |
| fit-hardware-fit-1-d9b4969e3654 | backend confirmed | — | 8192 | 68–91 | 27 / 27 | 5349.0 | weights minus host buffer 15259.0 | 721.4 (5 %) |
| fit-hardware-fit-1-456e94b8a39d | backend confirmed | — | 8192 | 68–91 | 27 / 27 | 4853.0 | weights minus host buffer 15259.0 | 721.4 (5 %) |
| fit-hardware-fit-1-0f8a18bcb1c4 | telemetry consistent | — | 8192 | 68–91 | 27 / 27 | 5349.0 | weights 15980.4 | — |

The rise check compares the rise of GPU memory with the weights, or with the weights minus the host model buffer when every layer was on the GPU and that buffer holds no more than the input tables of the artifact (the token and per-layer embeddings, which llama.cpp keeps in host memory). A rise basis of — means that the job drew no measured verdict (a projection, a fixture run, a refusal before the launch or a run whose requests did not all complete), or that its record predates the rule.

### Frozen VRAM predictions by runtime

| Runtime | Matched / attempts | False fits / assessed predicted fits | Headroom error pairs | Mean error (MiB) | Mean absolute error (MiB) |
|---|---:|---:|---:|---:|---:|
| ik_llama.cpp 40d4ad0bf0febae50bf9893b9ea82cbe8799402d | 0 / 1 | 0 / 0 | 0 | — | — |
| koboldcpp 1.126.1 | 0 / 1 | 0 / 0 | 0 | — | — |
| llama.cpp 1579b02545274244eb159d204218d8dfab37baf0 | 0 / 1 | 0 / 0 | 0 | — | — |
| lmstudio 0.4.30+2 | 0 / 1 | 0 / 0 | 0 | — | — |
| ollama 0.40.21 | 0 / 1 | 0 / 0 | 0 | — | — |

Headroom error equals observed minus predicted after-reserve headroom. False fits require a measured capacity or placement failure. Only backend-confirmed passes and attributable failures enter the assessed denominator. A run whose host model buffer holds 10 % or more of the weights is left out of the headroom pairs, because the projection counts every weight in VRAM.

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| muse-glimmer-30b-kquant-17gb-q4_k_m-ik_llama.cpp | raider-windows | windows-11-native | ik_llama.cpp | muse-glimmer-30b-kquant-17gb-q4_k_m | succeeded |
| muse-glimmer-30b-kquant-17gb-q4_k_m-koboldcpp | raider-windows | windows-11-native | koboldcpp | muse-glimmer-30b-kquant-17gb-q4_k_m | succeeded |
| muse-glimmer-30b-kquant-17gb-q4_k_m-llama.cpp | raider-windows | windows-11-native | llama.cpp | muse-glimmer-30b-kquant-17gb-q4_k_m | succeeded |
| muse-glimmer-30b-kquant-17gb-q4_k_m-lmstudio | raider-windows | windows-11-native | lmstudio | muse-glimmer-30b-kquant-17gb-q4_k_m | succeeded |
| muse-glimmer-30b-kquant-17gb-q4_k_m-ollama | raider-windows | windows-11-native | ollama | muse-glimmer-30b-kquant-17gb-q4_k_m | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | muse-glimmer-30b-kquant-17gb-q4_k_m | coding | 9 | 0 | 0/9 | unavailable | 3.42 | 35.09 | `456e94b8a39d` |
| ik_llama.cpp | muse-glimmer-30b-kquant-17gb-q4_k_m | math | 9 | 0 | 0/9 | unavailable | 2.624 | 35.01 | `456e94b8a39d` |
| ik_llama.cpp | muse-glimmer-30b-kquant-17gb-q4_k_m | reasoning | 9 | 0 | 0/9 | unavailable | 6.336 | 35.2 | `456e94b8a39d` |
| koboldcpp | muse-glimmer-30b-kquant-17gb-q4_k_m | coding | 9 | 0 | 9/9 | unavailable | 0.6065 | 3.384 | `763411199d80` |
| koboldcpp | muse-glimmer-30b-kquant-17gb-q4_k_m | math | 9 | 0 | 6/9 | unavailable | 0.6049 | 3.393 | `763411199d80` |
| koboldcpp | muse-glimmer-30b-kquant-17gb-q4_k_m | reasoning | 9 | 0 | 3/9 | unavailable | 0.6093 | 3.379 | `763411199d80` |
| llama.cpp | muse-glimmer-30b-kquant-17gb-q4_k_m | coding | 9 | 0 | 9/9 | unavailable | 3.23 | 38.08 | `d9b4969e3654` |
| llama.cpp | muse-glimmer-30b-kquant-17gb-q4_k_m | math | 9 | 0 | 9/9 | unavailable | 2.421 | 37.96 | `d9b4969e3654` |
| llama.cpp | muse-glimmer-30b-kquant-17gb-q4_k_m | reasoning | 9 | 0 | 6/9 | unavailable | 5.043 | 38.24 | `d9b4969e3654` |
| lmstudio | muse-glimmer-30b-kquant-17gb-q4_k_m | coding | 9 | 0 | 9/9 | unavailable | 3.388 | 36.31 | `0f8a18bcb1c4` |
| lmstudio | muse-glimmer-30b-kquant-17gb-q4_k_m | math | 9 | 0 | 9/9 | unavailable | 2.921 | 36.17 | `0f8a18bcb1c4` |
| lmstudio | muse-glimmer-30b-kquant-17gb-q4_k_m | reasoning | 9 | 0 | 6/9 | unavailable | 5.876 | 36.59 | `0f8a18bcb1c4` |
| ollama | muse-glimmer-30b-kquant-17gb-q4_k_m | coding | 9 | 0 | 9/9 | unavailable | 3.236 | 38.01 | `60a5c0d1d881` |
| ollama | muse-glimmer-30b-kquant-17gb-q4_k_m | math | 9 | 0 | 9/9 | unavailable | 2.431 | 37.9 | `60a5c0d1d881` |
| ollama | muse-glimmer-30b-kquant-17gb-q4_k_m | reasoning | 9 | 0 | 6/9 | unavailable | 5.043 | 38.22 | `60a5c0d1d881` |

![Request latency](../../../../diagrams/results/hardware-fit/campaign-20261211T192402Z-1fa673a5-fit-hardware-fit-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
