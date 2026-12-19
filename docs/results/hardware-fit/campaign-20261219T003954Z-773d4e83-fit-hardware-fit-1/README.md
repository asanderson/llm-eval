# hardware-fit results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `fit8k-wsl-medgemma2-e4b`. Experiment run: `fit-hardware-fit-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](hardware-fit-summary.json)

## Hardware fit evidence

| Job | Classification | Failure stage and reason | Configured window | Observed prompt tokens | Counted / measured | Peak headroom (MiB) | Rise basis (MiB) | Host model buffer (MiB, share of weights) |
|---|---|---|---:|---:|---:|---:|---|---:|
| fit-hardware-fit-1-159dbfc2483d | backend confirmed | — | 8192 | 30–53 | 27 / 27 | 16535.0 | weights minus host buffer 4096.9 | 3536.0 (46 %) |
| fit-hardware-fit-1-c7166de1815b | backend confirmed | — | 8192 | 23–46 | 27 / 27 | 16010.0 | weights minus host buffer 4096.9 | 3536.0 (46 %) |
| fit-hardware-fit-1-d186601e6199 | backend confirmed | — | 8192 | 30–53 | 27 / 27 | 16664.0 | weights minus host buffer 4096.9 | 3536.0 (46 %) |
| fit-hardware-fit-1-d1ee1ce92b30 | backend confirmed | — | 8192 | 30–53 | 27 / 27 | 15978.0 | weights minus host buffer 4096.9 | 3536.0 (46 %) |
| fit-hardware-fit-1-2c33b495da46 | inconclusive | fit_check / gpu_use_below_weights | 8192 | 30–53 | 27 / 27 | 16472.0 | weights 7632.9 | — |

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
| medgemma2-e4b-q8_0-ik_llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | medgemma2-e4b-q8_0 | succeeded |
| medgemma2-e4b-q8_0-koboldcpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | medgemma2-e4b-q8_0 | succeeded |
| medgemma2-e4b-q8_0-llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | medgemma2-e4b-q8_0 | succeeded |
| medgemma2-e4b-q8_0-lmstudio | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | medgemma2-e4b-q8_0 | failed |
| medgemma2-e4b-q8_0-ollama | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | medgemma2-e4b-q8_0 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | medgemma2-e4b-q8_0 | coding | 9 | 0 | 6/9 | unavailable | 2.568 | 80.01 | `d1ee1ce92b30` |
| ik_llama.cpp | medgemma2-e4b-q8_0 | math | 9 | 0 | 9/9 | unavailable | 2.792 | 79.9 | `d1ee1ce92b30` |
| ik_llama.cpp | medgemma2-e4b-q8_0 | reasoning | 9 | 0 | 3/9 | unavailable | 2.274 | 80.04 | `d1ee1ce92b30` |
| koboldcpp | medgemma2-e4b-q8_0 | coding | 9 | 0 | 3/9 | unavailable | 0.5247 | 20.99 | `c7166de1815b` |
| koboldcpp | medgemma2-e4b-q8_0 | math | 9 | 0 | 0/9 | unavailable | 2.049 | 61.38 | `c7166de1815b` |
| koboldcpp | medgemma2-e4b-q8_0 | reasoning | 9 | 0 | 3/9 | unavailable | 1.581 | 58.82 | `c7166de1815b` |
| llama.cpp | medgemma2-e4b-q8_0 | coding | 9 | 0 | 6/9 | unavailable | 1.859 | 111 | `d186601e6199` |
| llama.cpp | medgemma2-e4b-q8_0 | math | 9 | 0 | 9/9 | unavailable | 2.082 | 110.7 | `d186601e6199` |
| llama.cpp | medgemma2-e4b-q8_0 | reasoning | 9 | 0 | 3/9 | unavailable | 1.701 | 111.7 | `d186601e6199` |
| lmstudio | medgemma2-e4b-q8_0 | coding | 9 | 0 | 6/9 | unavailable | 1.968 | 104.8 | `2c33b495da46` |
| lmstudio | medgemma2-e4b-q8_0 | math | 9 | 0 | 9/9 | unavailable | 2.198 | 104.4 | `2c33b495da46` |
| lmstudio | medgemma2-e4b-q8_0 | reasoning | 9 | 0 | 3/9 | unavailable | 1.74 | 104.6 | `2c33b495da46` |
| ollama | medgemma2-e4b-q8_0 | coding | 9 | 0 | 6/9 | unavailable | 1.881 | 111.1 | `159dbfc2483d` |
| ollama | medgemma2-e4b-q8_0 | math | 9 | 0 | 9/9 | unavailable | 2.014 | 110.9 | `159dbfc2483d` |
| ollama | medgemma2-e4b-q8_0 | reasoning | 9 | 0 | 3/9 | unavailable | 1.641 | 110.6 | `159dbfc2483d` |

![Request latency](../../../../diagrams/results/hardware-fit/campaign-20261219T003954Z-773d4e83-fit-hardware-fit-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
