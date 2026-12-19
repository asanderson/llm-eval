# hardware-fit results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `fit8k-wsl-inkling2-mini-26b-iq4nl`. Experiment run: `fit-hardware-fit-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](hardware-fit-summary.json)

## Hardware fit evidence

| Job | Classification | Failure stage and reason | Configured window | Observed prompt tokens | Counted / measured | Peak headroom (MiB) | Rise basis (MiB) | Host model buffer (MiB, share of weights) |
|---|---|---|---:|---:|---:|---:|---|---:|
| fit-hardware-fit-1-9aa57a544a52 | backend confirmed | — | 8192 | 27–56 | 27 / 27 | 4769.0 | weights minus host buffer 16342.0 | 469.3 (3 %) |
| fit-hardware-fit-1-681665f3272a | backend confirmed | — | 8192 | 15–44 | 27 / 27 | 3883.0 | weights minus host buffer 16342.0 | 469.3 (3 %) |
| fit-hardware-fit-1-51736f1166e4 | backend confirmed | — | 8192 | 27–56 | 27 / 27 | 4713.0 | weights minus host buffer 16342.0 | 469.3 (3 %) |
| fit-hardware-fit-1-318acd781fd5 | backend confirmed | — | 8192 | 27–56 | 27 / 27 | 3447.0 | weights minus host buffer 16342.0 | 469.3 (3 %) |
| fit-hardware-fit-1-971aedbccee6 | telemetry consistent | — | 8192 | 27–56 | 27 / 27 | 4521.0 | weights 16811.3 | — |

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
| inkling2-mini-26b-iq4_nl-ik_llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | inkling2-mini-26b-iq4_nl | succeeded |
| inkling2-mini-26b-iq4_nl-koboldcpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | inkling2-mini-26b-iq4_nl | succeeded |
| inkling2-mini-26b-iq4_nl-llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | inkling2-mini-26b-iq4_nl | succeeded |
| inkling2-mini-26b-iq4_nl-lmstudio | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | inkling2-mini-26b-iq4_nl | succeeded |
| inkling2-mini-26b-iq4_nl-ollama | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | inkling2-mini-26b-iq4_nl | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | inkling2-mini-26b-iq4_nl | coding | 9 | 0 | 9/9 | unavailable | 1.071 | 79.36 | `318acd781fd5` |
| ik_llama.cpp | inkling2-mini-26b-iq4_nl | math | 9 | 0 | 9/9 | unavailable | 0.8625 | 77.85 | `318acd781fd5` |
| ik_llama.cpp | inkling2-mini-26b-iq4_nl | reasoning | 9 | 0 | 9/9 | unavailable | 1.633 | 82.89 | `318acd781fd5` |
| koboldcpp | inkling2-mini-26b-iq4_nl | coding | 9 | 0 | 9/9 | unavailable | 2.263 | 38.01 | `681665f3272a` |
| koboldcpp | inkling2-mini-26b-iq4_nl | math | 9 | 0 | 9/9 | unavailable | 1.889 | 35.99 | `681665f3272a` |
| koboldcpp | inkling2-mini-26b-iq4_nl | reasoning | 9 | 0 | 9/9 | unavailable | 3.814 | 39.25 | `681665f3272a` |
| llama.cpp | inkling2-mini-26b-iq4_nl | coding | 9 | 0 | 9/9 | unavailable | 0.8843 | 96.12 | `51736f1166e4` |
| llama.cpp | inkling2-mini-26b-iq4_nl | math | 9 | 0 | 9/9 | unavailable | 0.7215 | 93.58 | `51736f1166e4` |
| llama.cpp | inkling2-mini-26b-iq4_nl | reasoning | 9 | 0 | 9/9 | unavailable | 1.391 | 97.54 | `51736f1166e4` |
| lmstudio | inkling2-mini-26b-iq4_nl | coding | 9 | 0 | 9/9 | unavailable | 0.9549 | 89.02 | `971aedbccee6` |
| lmstudio | inkling2-mini-26b-iq4_nl | math | 9 | 0 | 9/9 | unavailable | 0.7756 | 86.89 | `971aedbccee6` |
| lmstudio | inkling2-mini-26b-iq4_nl | reasoning | 9 | 0 | 9/9 | unavailable | 1.54 | 90.89 | `971aedbccee6` |
| ollama | inkling2-mini-26b-iq4_nl | coding | 9 | 0 | 9/9 | unavailable | 0.8963 | 94.84 | `9aa57a544a52` |
| ollama | inkling2-mini-26b-iq4_nl | math | 9 | 0 | 9/9 | unavailable | 0.728 | 92.12 | `9aa57a544a52` |
| ollama | inkling2-mini-26b-iq4_nl | reasoning | 9 | 0 | 9/9 | unavailable | 1.414 | 96.18 | `9aa57a544a52` |

![Request latency](../../../../diagrams/results/hardware-fit/campaign-20261219T001710Z-58757d0d-fit-hardware-fit-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
