# hardware-fit results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `fit8k-medgemma2-e4b`. Experiment run: `fit-hardware-fit-1`. Measured code: `36661c964703c7703b4d245b1551bd9a35ce5797`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](hardware-fit-summary.json)

## Hardware fit evidence

| Job | Classification | Failure stage and reason | Configured window | Observed prompt tokens | Counted / measured | Peak headroom (MiB) | Rise basis (MiB) | Host model buffer (MiB, share of weights) |
|---|---|---|---:|---:|---:|---:|---|---:|
| fit-hardware-fit-1-aa2ebcbf6f59 | backend confirmed | — | 8192 | 30–53 | 27 / 27 | 15747.0 | weights minus host buffer 4096.9 | 3536.0 (46 %) |
| fit-hardware-fit-1-c80026de3b59 | backend confirmed | — | 8192 | 23–46 | 27 / 27 | 15175.0 | weights minus host buffer 4096.9 | 3536.0 (46 %) |
| fit-hardware-fit-1-5d5dadb89041 | backend confirmed | — | 8192 | 30–53 | 27 / 27 | 15797.0 | weights minus host buffer 4096.9 | 3536.0 (46 %) |
| fit-hardware-fit-1-5e9285060553 | backend confirmed | — | 8192 | 30–53 | 27 / 27 | 15145.0 | weights minus host buffer 4096.9 | 3536.0 (46 %) |
| fit-hardware-fit-1-02af95d1512b | inconclusive | fit_check / gpu_use_below_weights | 8192 | 30–53 | 27 / 27 | 15887.0 | weights 7632.9 | — |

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
| medgemma2-e4b-q8_0-ik_llama.cpp | raider-windows | windows-11-native | ik_llama.cpp | medgemma2-e4b-q8_0 | succeeded |
| medgemma2-e4b-q8_0-koboldcpp | raider-windows | windows-11-native | koboldcpp | medgemma2-e4b-q8_0 | succeeded |
| medgemma2-e4b-q8_0-llama.cpp | raider-windows | windows-11-native | llama.cpp | medgemma2-e4b-q8_0 | succeeded |
| medgemma2-e4b-q8_0-lmstudio | raider-windows | windows-11-native | lmstudio | medgemma2-e4b-q8_0 | failed |
| medgemma2-e4b-q8_0-ollama | raider-windows | windows-11-native | ollama | medgemma2-e4b-q8_0 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | medgemma2-e4b-q8_0 | coding | 9 | 0 | 6/9 | unavailable | 2.525 | 81.33 | `5e9285060553` |
| ik_llama.cpp | medgemma2-e4b-q8_0 | math | 9 | 0 | 9/9 | unavailable | 2.751 | 80.79 | `5e9285060553` |
| ik_llama.cpp | medgemma2-e4b-q8_0 | reasoning | 9 | 0 | 3/9 | unavailable | 2.235 | 81.43 | `5e9285060553` |
| koboldcpp | medgemma2-e4b-q8_0 | coding | 9 | 0 | 3/9 | unavailable | 0.607 | 18.67 | `c80026de3b59` |
| koboldcpp | medgemma2-e4b-q8_0 | math | 9 | 0 | 0/9 | unavailable | 1.528 | 82.44 | `c80026de3b59` |
| koboldcpp | medgemma2-e4b-q8_0 | reasoning | 9 | 0 | 3/9 | unavailable | 1.172 | 79.36 | `c80026de3b59` |
| llama.cpp | medgemma2-e4b-q8_0 | coding | 9 | 0 | 6/9 | unavailable | 1.847 | 112 | `5d5dadb89041` |
| llama.cpp | medgemma2-e4b-q8_0 | math | 9 | 0 | 9/9 | unavailable | 2.051 | 112.1 | `5d5dadb89041` |
| llama.cpp | medgemma2-e4b-q8_0 | reasoning | 9 | 0 | 3/9 | unavailable | 1.695 | 112 | `5d5dadb89041` |
| lmstudio | medgemma2-e4b-q8_0 | coding | 9 | 0 | 6/9 | unavailable | 1.861 | 111.2 | `02af95d1512b` |
| lmstudio | medgemma2-e4b-q8_0 | math | 9 | 0 | 9/9 | unavailable | 2.019 | 110.4 | `02af95d1512b` |
| lmstudio | medgemma2-e4b-q8_0 | reasoning | 9 | 0 | 3/9 | unavailable | 1.647 | 110.4 | `02af95d1512b` |
| ollama | medgemma2-e4b-q8_0 | coding | 9 | 0 | 6/9 | unavailable | 1.872 | 111.5 | `aa2ebcbf6f59` |
| ollama | medgemma2-e4b-q8_0 | math | 9 | 0 | 9/9 | unavailable | 2.015 | 110.7 | `aa2ebcbf6f59` |
| ollama | medgemma2-e4b-q8_0 | reasoning | 9 | 0 | 3/9 | unavailable | 1.647 | 111.2 | `aa2ebcbf6f59` |

![Request latency](../../../../diagrams/results/hardware-fit/campaign-20261211T195837Z-ebff8304-fit-hardware-fit-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
