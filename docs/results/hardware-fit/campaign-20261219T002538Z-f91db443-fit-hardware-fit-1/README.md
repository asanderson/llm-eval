# hardware-fit results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `fit8k-wsl-muse-glimmer-30b-kquant-q4km`. Experiment run: `fit-hardware-fit-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](hardware-fit-summary.json)

## Hardware fit evidence

| Job | Classification | Failure stage and reason | Configured window | Observed prompt tokens | Counted / measured | Peak headroom (MiB) | Rise basis (MiB) | Host model buffer (MiB, share of weights) |
|---|---|---|---:|---:|---:|---:|---|---:|
| fit-hardware-fit-1-82d35f1d737c | backend confirmed | — | 8192 | 68–91 | 27 / 27 | 5980.0 | weights minus host buffer 15259.0 | 721.4 (5 %) |
| fit-hardware-fit-1-2672aee4239f | backend confirmed | — | 8192 | 22–45 | 27 / 27 | 5898.0 | weights minus host buffer 15259.0 | 721.4 (5 %) |
| fit-hardware-fit-1-52d9f78aefcf | backend confirmed | — | 8192 | 68–91 | 27 / 27 | 6182.0 | weights minus host buffer 15259.0 | 721.4 (5 %) |
| fit-hardware-fit-1-24831d216f41 | backend confirmed | — | 8192 | 68–91 | 27 / 27 | 5732.0 | weights minus host buffer 15259.0 | 721.4 (5 %) |
| fit-hardware-fit-1-54cda96c277e | telemetry consistent | — | 8192 | 68–91 | 27 / 27 | 6182.0 | weights 15980.4 | — |

The rise check compares the rise of GPU memory with the weights, or with the weights minus the host model buffer when every layer was on the GPU and that buffer holds no more than the input tables of the artifact (the token and per-layer embeddings, which llama.cpp keeps in host memory). A rise basis of — means that the job drew no measured verdict (a projection, a fixture run, a refusal before the launch or a run whose requests did not all complete), or that its record predates the rule.

### Frozen VRAM predictions by runtime

| Runtime | Matched / attempts | False fits / assessed predicted fits | Headroom error pairs | Mean error (MiB) | Mean absolute error (MiB) |
|---|---:|---:|---:|---:|---:|
| ik_llama.cpp 40d4ad0bf0febae50bf9893b9ea82cbe8799402d | 0 / 1 | 0 / 0 | 0 | — | — |
| koboldcpp 1.126.2 | 0 / 1 | 0 / 0 | 0 | — | — |
| llama.cpp 1579b02545274244eb159d204218d8dfab37baf0 | 0 / 1 | 0 / 0 | 0 | — | — |
| lmstudio 0.4.30+2 | 0 / 1 | 0 / 0 | 0 | — | — |
| ollama 0.40.21 | 0 / 1 | 0 / 0 | 0 | — | — |

Headroom error equals observed minus predicted after-reserve headroom. False fits require a measured capacity or placement failure. Only backend-confirmed passes and attributable failures enter the assessed denominator. A run whose host model buffer holds 10 % or more of the weights is left out of the headroom pairs, because the projection counts every weight in VRAM.

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| muse-glimmer-30b-kquant-17gb-q4_k_m-ik_llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | muse-glimmer-30b-kquant-17gb-q4_k_m | succeeded |
| muse-glimmer-30b-kquant-17gb-q4_k_m-koboldcpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | muse-glimmer-30b-kquant-17gb-q4_k_m | succeeded |
| muse-glimmer-30b-kquant-17gb-q4_k_m-llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | muse-glimmer-30b-kquant-17gb-q4_k_m | succeeded |
| muse-glimmer-30b-kquant-17gb-q4_k_m-lmstudio | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | muse-glimmer-30b-kquant-17gb-q4_k_m | succeeded |
| muse-glimmer-30b-kquant-17gb-q4_k_m-ollama | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | muse-glimmer-30b-kquant-17gb-q4_k_m | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | muse-glimmer-30b-kquant-17gb-q4_k_m | coding | 9 | 0 | 0/9 | unavailable | 3.516 | 35 | `24831d216f41` |
| ik_llama.cpp | muse-glimmer-30b-kquant-17gb-q4_k_m | math | 9 | 0 | 0/9 | unavailable | 2.638 | 34.98 | `24831d216f41` |
| ik_llama.cpp | muse-glimmer-30b-kquant-17gb-q4_k_m | reasoning | 9 | 0 | 0/9 | unavailable | 5.595 | 35.07 | `24831d216f41` |
| koboldcpp | muse-glimmer-30b-kquant-17gb-q4_k_m | coding | 9 | 0 | 9/9 | unavailable | 0.5245 | 3.819 | `2672aee4239f` |
| koboldcpp | muse-glimmer-30b-kquant-17gb-q4_k_m | math | 9 | 0 | 6/9 | unavailable | 0.5238 | 3.819 | `2672aee4239f` |
| koboldcpp | muse-glimmer-30b-kquant-17gb-q4_k_m | reasoning | 9 | 0 | 3/9 | unavailable | 0.5243 | 3.822 | `2672aee4239f` |
| llama.cpp | muse-glimmer-30b-kquant-17gb-q4_k_m | coding | 9 | 0 | 9/9 | unavailable | 3.252 | 37.82 | `52d9f78aefcf` |
| llama.cpp | muse-glimmer-30b-kquant-17gb-q4_k_m | math | 9 | 0 | 9/9 | unavailable | 2.445 | 37.63 | `52d9f78aefcf` |
| llama.cpp | muse-glimmer-30b-kquant-17gb-q4_k_m | reasoning | 9 | 0 | 6/9 | unavailable | 5.212 | 37.93 | `52d9f78aefcf` |
| lmstudio | muse-glimmer-30b-kquant-17gb-q4_k_m | coding | 9 | 0 | 9/9 | unavailable | 3.271 | 36.69 | `54cda96c277e` |
| lmstudio | muse-glimmer-30b-kquant-17gb-q4_k_m | math | 9 | 0 | 9/9 | unavailable | 2.895 | 36.61 | `54cda96c277e` |
| lmstudio | muse-glimmer-30b-kquant-17gb-q4_k_m | reasoning | 9 | 0 | 6/9 | unavailable | 6.294 | 37.02 | `54cda96c277e` |
| ollama | muse-glimmer-30b-kquant-17gb-q4_k_m | coding | 9 | 0 | 9/9 | unavailable | 3.245 | 37.9 | `82d35f1d737c` |
| ollama | muse-glimmer-30b-kquant-17gb-q4_k_m | math | 9 | 0 | 9/9 | unavailable | 2.444 | 37.65 | `82d35f1d737c` |
| ollama | muse-glimmer-30b-kquant-17gb-q4_k_m | reasoning | 9 | 0 | 6/9 | unavailable | 5.202 | 38.05 | `82d35f1d737c` |

![Request latency](../../../../diagrams/results/hardware-fit/campaign-20261219T002538Z-f91db443-fit-hardware-fit-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
