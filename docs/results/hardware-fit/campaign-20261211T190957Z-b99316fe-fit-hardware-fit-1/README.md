# hardware-fit results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `fit8k-inkling2-mini-26b-iq4nl`. Experiment run: `fit-hardware-fit-1`. Measured code: `36661c964703c7703b4d245b1551bd9a35ce5797`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](hardware-fit-summary.json)

## Hardware fit evidence

| Job | Classification | Failure stage and reason | Configured window | Observed prompt tokens | Counted / measured | Peak headroom (MiB) | Rise basis (MiB) | Host model buffer (MiB, share of weights) |
|---|---|---|---:|---:|---:|---:|---|---:|
| fit-hardware-fit-1-1ea08520e48a | backend confirmed | — | 8192 | 27–56 | 27 / 27 | 3913.0 | weights minus host buffer 16342.0 | 469.3 (3 %) |
| fit-hardware-fit-1-96e12a92e072 | backend confirmed | — | 8192 | 15–44 | 27 / 27 | 3023.0 | weights minus host buffer 16342.0 | 469.3 (3 %) |
| fit-hardware-fit-1-6f817fbf363d | backend confirmed | — | 8192 | 27–56 | 27 / 27 | 3857.0 | weights minus host buffer 16342.0 | 469.3 (3 %) |
| fit-hardware-fit-1-716576a70867 | backend confirmed | — | 8192 | 27–56 | 27 / 27 | 2591.0 | weights minus host buffer 16342.0 | 469.3 (3 %) |
| fit-hardware-fit-1-8fc3a6dd20fd | telemetry consistent | — | 8192 | 27–56 | 27 / 27 | 3879.0 | weights 16811.3 | — |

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
| inkling2-mini-26b-iq4_nl-ik_llama.cpp | raider-windows | windows-11-native | ik_llama.cpp | inkling2-mini-26b-iq4_nl | succeeded |
| inkling2-mini-26b-iq4_nl-koboldcpp | raider-windows | windows-11-native | koboldcpp | inkling2-mini-26b-iq4_nl | succeeded |
| inkling2-mini-26b-iq4_nl-llama.cpp | raider-windows | windows-11-native | llama.cpp | inkling2-mini-26b-iq4_nl | succeeded |
| inkling2-mini-26b-iq4_nl-lmstudio | raider-windows | windows-11-native | lmstudio | inkling2-mini-26b-iq4_nl | succeeded |
| inkling2-mini-26b-iq4_nl-ollama | raider-windows | windows-11-native | ollama | inkling2-mini-26b-iq4_nl | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | inkling2-mini-26b-iq4_nl | coding | 9 | 0 | 9/9 | unavailable | 1.021 | 83.29 | `716576a70867` |
| ik_llama.cpp | inkling2-mini-26b-iq4_nl | math | 9 | 0 | 9/9 | unavailable | 0.8162 | 81.28 | `716576a70867` |
| ik_llama.cpp | inkling2-mini-26b-iq4_nl | reasoning | 9 | 0 | 9/9 | unavailable | 1.53 | 88.34 | `716576a70867` |
| koboldcpp | inkling2-mini-26b-iq4_nl | coding | 9 | 0 | 9/9 | unavailable | 1.17 | 73.53 | `96e12a92e072` |
| koboldcpp | inkling2-mini-26b-iq4_nl | math | 9 | 0 | 9/9 | unavailable | 1.077 | 63.13 | `96e12a92e072` |
| koboldcpp | inkling2-mini-26b-iq4_nl | reasoning | 9 | 0 | 9/9 | unavailable | 1.899 | 76.49 | `96e12a92e072` |
| llama.cpp | inkling2-mini-26b-iq4_nl | coding | 9 | 0 | 9/9 | unavailable | 0.8907 | 95.43 | `6f817fbf363d` |
| llama.cpp | inkling2-mini-26b-iq4_nl | math | 9 | 0 | 9/9 | unavailable | 0.7285 | 93.34 | `6f817fbf363d` |
| llama.cpp | inkling2-mini-26b-iq4_nl | reasoning | 9 | 0 | 9/9 | unavailable | 1.383 | 97.83 | `6f817fbf363d` |
| lmstudio | inkling2-mini-26b-iq4_nl | coding | 9 | 0 | 9/9 | unavailable | 0.8988 | 94.57 | `8fc3a6dd20fd` |
| lmstudio | inkling2-mini-26b-iq4_nl | math | 9 | 0 | 9/9 | unavailable | 0.7414 | 91.72 | `8fc3a6dd20fd` |
| lmstudio | inkling2-mini-26b-iq4_nl | reasoning | 9 | 0 | 9/9 | unavailable | 1.404 | 96.87 | `8fc3a6dd20fd` |
| ollama | inkling2-mini-26b-iq4_nl | coding | 9 | 0 | 9/9 | unavailable | 0.9074 | 93.75 | `1ea08520e48a` |
| ollama | inkling2-mini-26b-iq4_nl | math | 9 | 0 | 9/9 | unavailable | 0.7392 | 91.65 | `1ea08520e48a` |
| ollama | inkling2-mini-26b-iq4_nl | reasoning | 9 | 0 | 9/9 | unavailable | 1.413 | 96.48 | `1ea08520e48a` |

![Request latency](../../../../diagrams/results/hardware-fit/campaign-20261211T190957Z-b99316fe-fit-hardware-fit-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
