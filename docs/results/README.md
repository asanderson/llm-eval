# Experiment results

Read the measured workload, completion counts and placement evidence for each setup. The setup pages contain run settings, raw records and machine-readable comparisons. Use the [reproduction guide](../REPRODUCE.md) to inspect a pinned job or [contribute a run](../HARDWARE_PARTICIPATION.md) on another machine.

The tables between markers are generated from published bundles. The dated field notes below describe individual campaigns and include operator observations outside the exported measurements.

## Executive summary

<!-- results-top:start -->

### What ran on this hardware?

Every published job appears once below, grouped by hardware configuration and experiment. Within each experiment, find the model and harness alphabetically, then its runs newest first. Expand an experiment to see every model, harness and job, including failed runs. Each job links to its source report.

Jump to [raider-windows](#runs-raider-windows) · [raider-wsl](#runs-raider-wsl) · [raider-ubuntu](#runs-raider-ubuntu).

| Experiment and hardware | Evidence available | Read the runs |
|---|---|---|
| [visual-analysis · raider-windows](#runs-raider-windows-visual-analysis) | 18 jobs | [Evidence and reproduction](index/recommended/raider-windows/visual-analysis.md) |
| [summarization · raider-windows](#runs-raider-windows-summarization) | 27 jobs (10 failed) | [Evidence and reproduction](index/recommended/raider-windows/summarization.md) |
| [categorization · raider-windows](#runs-raider-windows-categorization) | 54 jobs (12 failed) | [Evidence and reproduction](index/recommended/raider-windows/categorization.md) |
| [legal-models · raider-windows](#runs-raider-windows-legal-models) | 1 fixture, 42 measured model runs, 21 rescores | [Evidence and reproduction](index/recommended/raider-windows/legal-models.md) |
| [embedding-models · raider-windows](#runs-raider-windows-embedding-models) | 93 jobs (1 failed) | [Evidence and reproduction](index/recommended/raider-windows/embedding-models.md) |
| [decision-models · raider-windows](#runs-raider-windows-decision-models) | 18 model runs | [Evidence and reproduction](index/recommended/raider-windows/decision-models.md) |
| [model-offloading · raider-windows](#runs-raider-windows-model-offloading) | 127 model runs (7 failed) | [Evidence and reproduction](index/recommended/raider-windows/model-offloading.md) |
| [hardware-fit · raider-windows](#runs-raider-windows-hardware-fit) | 6 model runs (3 failed) | [Evidence and reproduction](index/recommended/raider-windows/hardware-fit.md) |
| [transcription · raider-windows](#runs-raider-windows-transcription) | 5 jobs | [Evidence and reproduction](index/recommended/raider-windows/transcription.md) |
| [hardware-fit · raider-wsl](#runs-raider-wsl-hardware-fit) | 11 model runs, 2 projections (1 failed) | [Evidence and reproduction](index/recommended/raider-wsl/hardware-fit.md) |
| [decision-models · raider-wsl](#runs-raider-wsl-decision-models) | 22 model runs | [Evidence and reproduction](index/recommended/raider-wsl/decision-models.md) |
| [model-offloading · raider-wsl](#runs-raider-wsl-model-offloading) | 54 model runs (2 failed) | [Evidence and reproduction](index/recommended/raider-wsl/model-offloading.md) |
| [legal-models · raider-wsl](#runs-raider-wsl-legal-models) | 1 fixture, 2 measured model runs, 1 rescore | [Evidence and reproduction](index/recommended/raider-wsl/legal-models.md) |
| [decision-models · raider-ubuntu](#runs-raider-ubuntu-decision-models) | 1 fixture | [Evidence and reproduction](index/recommended/raider-ubuntu/decision-models.md) |

**Human review is pending** in 66 published legal jobs on fictional matters. See the [review denominators](index/recommended/raider-windows/legal-models.md#legal-evaluation).

Native Ubuntu on the Raider has fixture coverage only. A measured result there is still open.

<a id="runs-raider-windows"></a>

#### raider-windows

412 published jobs · windows-11-native · NVIDIA GeForce RTX 5090 Laptop GPU (24 GiB)

<a id="runs-raider-windows-categorization"></a>

##### categorization

<details><summary>Show all 54 published jobs</summary>

| Model | Harness | Mode | Status | Workload | Completed | Task quality | First text (median s) | Publication / job |
|---|---|---|---|---|---|---|---|---|
| gemma4-31b | LM Studio | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.234 | [2026-12-10T14:52:29.549436+00:00 · categorization-categorization-1-f7c3caf1531d](categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/README.md) |
| gemma4-31b | LM Studio | multi-label | failed | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 0.228 | [2026-12-10T14:52:29.549436+00:00 · categorization-categorization-2-f7c3caf1531d](categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/README.md) |
| gemma4-31b | LM Studio | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.25 | [2026-12-06T20:57:03.211056+00:00 · categorization-categorization-1-f7c3caf1531d](categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/README.md) |
| gemma4-31b | LM Studio | multi-label | failed | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 0.263 | [2026-12-06T20:57:03.211056+00:00 · categorization-categorization-2-f7c3caf1531d](categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/README.md) |
| gemma4-31b | Ollama | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.211 | [2026-12-02T16:53:37.821670+00:00 · categorization-categorization-1-ee57b8111787](categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/README.md) |
| gemma4-31b | Ollama | multi-label | failed (1 failed warmup) | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.21 | [2026-12-02T16:53:37.821670+00:00 · categorization-categorization-2-ee57b8111787](categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/README.md) |
| gemma4-31b-json | LM Studio | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.341 | [2026-12-10T14:52:29.549436+00:00 · categorization-categorization-1-51601c66c246](categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/README.md) |
| gemma4-31b-json | LM Studio | multi-label | succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.333 | [2026-12-10T14:52:29.549436+00:00 · categorization-categorization-2-51601c66c246](categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/README.md) |
| gemma4-31b-json | LM Studio | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.392 | [2026-12-06T20:57:03.211056+00:00 · categorization-categorization-1-51601c66c246](categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/README.md) |
| gemma4-31b-json | LM Studio | multi-label | succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.392 | [2026-12-06T20:57:03.211056+00:00 · categorization-categorization-2-51601c66c246](categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/README.md) |
| gemma4-31b-json | Ollama | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.21 | [2026-12-02T16:53:37.821670+00:00 · categorization-categorization-1-61f3f2e16b4a](categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/README.md) |
| gemma4-31b-json | Ollama | multi-label | succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.223 | [2026-12-02T16:53:37.821670+00:00 · categorization-categorization-2-61f3f2e16b4a](categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/README.md) |
| llama3.1-8b | LM Studio | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.0177 | [2026-12-10T14:54:47.483591+00:00 · categorization-categorization-1-98071d66a0fb](categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/README.md) |
| llama3.1-8b | LM Studio | multi-label | failed (5 failed warmups) | 6 tasks × 3 measured attempts | 3/18 | exact set 16.67% on 6 tasks, macro-F1 16.67%, accepted 16.67% | 0.0232 | [2026-12-10T14:54:47.483591+00:00 · categorization-categorization-2-98071d66a0fb](categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/README.md) |
| llama3.1-8b | LM Studio | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.0225 | [2026-12-06T21:00:27.496514+00:00 · categorization-categorization-1-98071d66a0fb](categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/README.md) |
| llama3.1-8b | LM Studio | multi-label | failed (4 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 36.11%, accepted 33.33% | 0.0284 | [2026-12-06T21:00:27.496514+00:00 · categorization-categorization-2-98071d66a0fb](categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/README.md) |
| llama3.1-8b | Ollama | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.0235 | [2026-12-03T04:01:24.353106+00:00 · categorization-categorization-1-972697305412](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md) |
| llama3.1-8b | Ollama | multi-label | failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.0196 | [2026-12-03T04:01:24.353106+00:00 · categorization-categorization-2-972697305412](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) |
| llama3.1-8b-json | LM Studio | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.0177 | [2026-12-10T14:54:47.483591+00:00 · categorization-categorization-1-b29f0973e5a4](categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/README.md) |
| llama3.1-8b-json | LM Studio | multi-label | succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.044 | [2026-12-10T14:54:47.483591+00:00 · categorization-categorization-2-b29f0973e5a4](categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/README.md) |
| llama3.1-8b-json | LM Studio | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.0188 | [2026-12-06T21:00:27.496514+00:00 · categorization-categorization-1-b29f0973e5a4](categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/README.md) |
| llama3.1-8b-json | LM Studio | multi-label | succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.047 | [2026-12-06T21:00:27.496514+00:00 · categorization-categorization-2-b29f0973e5a4](categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/README.md) |
| llama3.1-8b-json | Ollama | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.0292 | [2026-12-03T04:01:24.353106+00:00 · categorization-categorization-1-0b82b3de2b62](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md) |
| llama3.1-8b-json | Ollama | multi-label | failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.0302 | [2026-12-03T04:01:24.353106+00:00 · categorization-categorization-2-0b82b3de2b62](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) |
| muse-glimmer-30b | LM Studio | single-label | failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | [2026-12-10T15:43:02.223701+00:00 · categorization-categorization-1-986559521b76](categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-1/README.md) |
| muse-glimmer-30b | LM Studio | multi-label | failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | [2026-12-10T15:43:02.223701+00:00 · categorization-categorization-2-986559521b76](categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-2/README.md) |
| muse-glimmer-30b | LM Studio | single-label | failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | [2026-12-06T21:20:45.087141+00:00 · categorization-categorization-1-986559521b76](categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-1/README.md) |
| muse-glimmer-30b | LM Studio | multi-label | failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | [2026-12-06T21:20:45.087141+00:00 · categorization-categorization-2-986559521b76](categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-2/README.md) |
| muse-glimmer-30b | Ollama | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 2.22 | [2026-12-02T16:53:37.821670+00:00 · categorization-categorization-1-08b7edcefd94](categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/README.md) |
| muse-glimmer-30b | Ollama | multi-label | failed (2 failed warmups) | 6 tasks × 3 measured attempts | 12/18 | exact set 66.67% on 6 tasks, macro-F1 68.89%, accepted 66.67% | 2.73 | [2026-12-02T16:53:37.821670+00:00 · categorization-categorization-2-08b7edcefd94](categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/README.md) |
| nemotron-3.5-lightning-latest | LM Studio | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.0461 | [2026-12-10T14:57:36.193938+00:00 · categorization-categorization-1-5847d26eb495](categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/README.md) |
| nemotron-3.5-lightning-latest | LM Studio | multi-label | succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.0468 | [2026-12-10T14:57:36.193938+00:00 · categorization-categorization-2-5847d26eb495](categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/README.md) |
| nemotron-3.5-lightning-latest | LM Studio | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.0437 | [2026-12-06T21:01:57.237676+00:00 · categorization-categorization-1-5847d26eb495](categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/README.md) |
| nemotron-3.5-lightning-latest | LM Studio | multi-label | succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.0456 | [2026-12-06T21:01:57.237676+00:00 · categorization-categorization-2-5847d26eb495](categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/README.md) |
| nemotron-3.5-lightning-latest | Ollama | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.0528 | [2026-12-03T04:01:24.353106+00:00 · categorization-categorization-1-600260516dde](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md) |
| nemotron-3.5-lightning-latest | Ollama | multi-label | succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.0514 | [2026-12-03T04:01:24.353106+00:00 · categorization-categorization-2-600260516dde](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) |
| nemotron-3.5-lightning-latest-json | LM Studio | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.0434 | [2026-12-10T14:57:36.193938+00:00 · categorization-categorization-1-76c30705f102](categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/README.md) |
| nemotron-3.5-lightning-latest-json | LM Studio | multi-label | succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.0474 | [2026-12-10T14:57:36.193938+00:00 · categorization-categorization-2-76c30705f102](categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/README.md) |
| nemotron-3.5-lightning-latest-json | LM Studio | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.0435 | [2026-12-06T21:01:57.237676+00:00 · categorization-categorization-1-76c30705f102](categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/README.md) |
| nemotron-3.5-lightning-latest-json | LM Studio | multi-label | succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.0466 | [2026-12-06T21:01:57.237676+00:00 · categorization-categorization-2-76c30705f102](categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/README.md) |
| nemotron-3.5-lightning-latest-json | Ollama | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.0577 | [2026-12-03T04:01:24.353106+00:00 · categorization-categorization-1-eef0412959bd](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md) |
| nemotron-3.5-lightning-latest-json | Ollama | multi-label | succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.0663 | [2026-12-03T04:01:24.353106+00:00 · categorization-categorization-2-eef0412959bd](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) |
| nemotron3-33b | LM Studio | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.669 | [2026-12-10T15:18:24.182474+00:00 · categorization-categorization-1-36db5cee16b5](categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/README.md) |
| nemotron3-33b | LM Studio | multi-label | succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.674 | [2026-12-10T15:18:24.182474+00:00 · categorization-categorization-2-36db5cee16b5](categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/README.md) |
| nemotron3-33b | LM Studio | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.111 | [2026-12-06T21:04:19.154292+00:00 · categorization-categorization-1-36db5cee16b5](categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/README.md) |
| nemotron3-33b | LM Studio | multi-label | succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.105 | [2026-12-06T21:04:19.154292+00:00 · categorization-categorization-2-36db5cee16b5](categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/README.md) |
| nemotron3-33b | Ollama | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.0758 | [2026-12-03T04:01:24.353106+00:00 · categorization-categorization-1-bc8cee0da84b](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md) |
| nemotron3-33b | Ollama | multi-label | succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.0873 | [2026-12-03T04:01:24.353106+00:00 · categorization-categorization-2-bc8cee0da84b](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) |
| nemotron3-33b-json | LM Studio | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.623 | [2026-12-10T15:18:24.182474+00:00 · categorization-categorization-1-197bc71f6d1e](categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/README.md) |
| nemotron3-33b-json | LM Studio | multi-label | succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.667 | [2026-12-10T15:18:24.182474+00:00 · categorization-categorization-2-197bc71f6d1e](categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/README.md) |
| nemotron3-33b-json | LM Studio | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.111 | [2026-12-06T21:04:19.154292+00:00 · categorization-categorization-1-197bc71f6d1e](categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/README.md) |
| nemotron3-33b-json | LM Studio | multi-label | succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.109 | [2026-12-06T21:04:19.154292+00:00 · categorization-categorization-2-197bc71f6d1e](categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/README.md) |
| nemotron3-33b-json | Ollama | single-label | succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.0726 | [2026-12-03T04:01:24.353106+00:00 · categorization-categorization-1-c4e0892e297b](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md) |
| nemotron3-33b-json | Ollama | multi-label | succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.0736 | [2026-12-03T04:01:24.353106+00:00 · categorization-categorization-2-c4e0892e297b](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) |

</details>

[Run settings and experiment details](index/recommended/raider-windows/categorization.md).

<a id="runs-raider-windows-decision-models"></a>

##### decision-models

<details><summary>Show all 18 published jobs</summary>

| Model | Harness | Mode | Status | Workload | Completed | Checks passed | Wall time (median s) | Publication / job |
|---|---|---|---|---|---|---|---|---|
| llm-eval-clef-flash:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.174 | [2026-12-05T12:16:06.637772+00:00 · routing-decision-models-1-53692552efaa](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) |
| llm-eval-clef:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.474 | [2026-12-05T12:16:06.637772+00:00 · routing-decision-models-1-a1e2ba931f57](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) |
| llm-eval-d1-omni:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.015 | [2026-12-05T12:16:06.637772+00:00 · routing-decision-models-1-90cc75dfb194](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) |
| llm-eval-d1:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.018 | [2026-12-05T12:16:06.637772+00:00 · routing-decision-models-1-5ade21e0220c](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) |
| llm-eval-d3-4b-q8-0:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0339 | [2026-12-05T12:16:06.637772+00:00 · routing-decision-models-1-b292eafaafa5](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) |
| llm-eval-d3-9b-q8-0:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0607 | [2026-12-05T12:16:06.637772+00:00 · routing-decision-models-1-abe4b38f4468](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) |
| llm-eval-kev-4b-q8-0:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0267 | [2026-12-05T12:16:06.637772+00:00 · routing-decision-models-1-5ef4489def37](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) |
| llm-eval-kev-9b-q8-0:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0331 | [2026-12-05T12:16:06.637772+00:00 · routing-decision-models-1-74eb85d60232](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) |
| llm-eval-laya:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.016 | [2026-12-05T12:16:06.637772+00:00 · routing-decision-models-1-092a8887aaae](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) |
| llm-eval-nimble-v3:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0623 | [2026-12-05T12:16:06.637772+00:00 · routing-decision-models-1-03dec26b1639](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) |
| llm-eval-nimble:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0524 | [2026-12-05T12:16:06.637772+00:00 · routing-decision-models-1-389a241fd7b8](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) |
| llm-eval-nimble:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0602 | [2026-11-15T13:04:20.975155+00:00 · routing-llm-routing-1-389a241fd7b8](llm-routing/campaign-20261115T130420Z-a4e6c761-routing-llm-routing-1/README.md) |
| llm-eval-nimble:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0496 | [2026-11-08T03:57:38.117849+00:00 · routing-llm-routing-1-389a241fd7b8](llm-routing/campaign-20261108T035738Z-332b0246-routing-llm-routing-1/README.md) |
| llm-eval-pplx-decider:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.113 | [2026-12-05T12:16:06.637772+00:00 · routing-decision-models-1-7e8302fbb63e](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) |
| llm-eval-tev1-0.8b:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0213 | [2026-12-05T12:16:06.637772+00:00 · routing-decision-models-1-e1434f47a6fe](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) |
| llm-eval-tev1:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0448 | [2026-12-05T12:16:06.637772+00:00 · routing-decision-models-1-25eff864a7d1](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) |
| llm-eval-tev1:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0412 | [2026-11-15T13:04:20.975155+00:00 · routing-llm-routing-1-25eff864a7d1](llm-routing/campaign-20261115T130420Z-a4e6c761-routing-llm-routing-1/README.md) |
| llm-eval-tev1:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0284 | [2026-11-08T03:57:38.117849+00:00 · routing-llm-routing-1-25eff864a7d1](llm-routing/campaign-20261108T035738Z-332b0246-routing-llm-routing-1/README.md) |

</details>

[Run settings and experiment details](index/recommended/raider-windows/decision-models.md).

<a id="runs-raider-windows-embedding-models"></a>

##### embedding-models

<details><summary>Show all 93 published jobs</summary>

| Model | Harness | Mode | Status | Workload | Completed | Task quality | Wall time (median s) | Publication / job |
|---|---|---|---|---|---|---|---|---|
| bge-m3 | KoboldCpp | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 63.60% on 284 queries, recall@10 76.66%, 46.1 passages/s indexed | 0.0611 | [2026-12-05T19:53:30.238690+00:00 · embed-embedding-models-1-238cbaec3436](embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/README.md) |
| bge-m3 | KoboldCpp | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.98% on 24 queries, recall@10 100.00%, 52.1 passages/s indexed | 0.0629 | [2026-12-05T19:53:30.238690+00:00 · embed-embedding-models-1-ad7224cc1f38](embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/README.md) |
| bge-m3 | KoboldCpp | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 64.27% on 300 queries, recall@10 78.01%, 33 passages/s indexed | 0.0334 | [2026-12-05T19:53:30.238690+00:00 · embed-embedding-models-1-1cd20b6cfca1](embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/README.md) |
| bge-m3 | LM Studio | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 63.13% on 284 queries, recall@10 76.78%, 91.6 passages/s indexed | 0.0185 | [2026-12-05T23:52:29.183568+00:00 · embed-embedding-models-1-2fd2043ae213](embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/README.md) |
| bge-m3 | LM Studio | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.98% on 24 queries, recall@10 100.00%, 102 passages/s indexed | 0.0133 | [2026-12-05T23:52:29.183568+00:00 · embed-embedding-models-1-2a1759ed347e](embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/README.md) |
| bge-m3 | LM Studio | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 64.35% on 300 queries, recall@10 78.34%, 72.2 passages/s indexed | 0.0487 | [2026-12-05T23:52:29.183568+00:00 · embed-embedding-models-1-a7cb812899e5](embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/README.md) |
| bge-m3 | Ollama | retrieval | failed (284 failed warmups) | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 63.13% on 284 queries, recall@10 76.78%, 58.4 passages/s indexed | 0.0321 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-60a7590d08be](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| bge-m3 | Ollama | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.98% on 24 queries, recall@10 100.00%, 94.1 passages/s indexed | 0.0212 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-bb961a212401](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| bge-m3 | Ollama | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 64.35% on 300 queries, recall@10 78.34%, 68 passages/s indexed | 0.0527 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-6e07a81f5d74](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| embeddinggemma-2 | LM Studio | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 62.14% on 284 queries, recall@10 73.71%, 83.5 passages/s indexed | 0.0202 | [2026-12-05T23:26:14.109919+00:00 · embed-embedding-models-1-edcf8028c3b6](embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/README.md) |
| embeddinggemma-2 | LM Studio | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.76% on 24 queries, recall@10 100.00%, 86.7 passages/s indexed | 0.0134 | [2026-12-05T23:26:14.109919+00:00 · embed-embedding-models-1-8991f4a7def3](embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/README.md) |
| embeddinggemma-2 | LM Studio | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 86.60% on 300 queries, recall@10 95.09%, 69.1 passages/s indexed | 0.0344 | [2026-12-05T23:26:14.109919+00:00 · embed-embedding-models-1-16619c644d87](embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/README.md) |
| embeddinggemma-2 | Ollama | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 62.14% on 284 queries, recall@10 73.71%, 75.8 passages/s indexed | 0.0359 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-966ee337afb6](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| embeddinggemma-2 | Ollama | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.76% on 24 queries, recall@10 100.00%, 85.4 passages/s indexed | 0.0256 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-0c9069efb513](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| embeddinggemma-2 | Ollama | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 86.60% on 300 queries, recall@10 95.09%, 65.6 passages/s indexed | 0.0341 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-e44f8a0eb004](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| embeddinggemma-300m | Ollama | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 68.53% on 284 queries, recall@10 81.53%, 87 passages/s indexed | 0.0345 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-47ab5043d97a](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| embeddinggemma-300m | Ollama | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.20% on 24 queries, recall@10 100.00%, 101 passages/s indexed | 0.0161 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-45e880e2adfa](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| embeddinggemma-300m | Ollama | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 78.65% on 300 queries, recall@10 91.62%, 71.3 passages/s indexed | 0.031 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-52d24a6df985](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| granite-embedding-311m-multilingual-r2 | KoboldCpp | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 61.83% on 284 queries, recall@10 76.54%, 97.8 passages/s indexed | 0.0565 | [2026-12-05T17:17:25.631904+00:00 · embed-embedding-models-1-871168ea6822](embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/README.md) |
| granite-embedding-311m-multilingual-r2 | KoboldCpp | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 93.78% on 24 queries, recall@10 100.00%, 98.1 passages/s indexed | 0.063 | [2026-12-05T17:17:25.631904+00:00 · embed-embedding-models-1-5ee4701fb930](embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/README.md) |
| granite-embedding-311m-multilingual-r2 | KoboldCpp | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 70.92% on 300 queries, recall@10 84.36%, 82 passages/s indexed | 0.024 | [2026-12-05T17:17:25.631904+00:00 · embed-embedding-models-1-6d7cbb2bcbb5](embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/README.md) |
| granite-embedding-311m-multilingual-r2 | Ollama | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 61.83% on 284 queries, recall@10 76.54%, 115 passages/s indexed | 0.0329 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-eca1f028cc14](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| granite-embedding-311m-multilingual-r2 | Ollama | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 93.78% on 24 queries, recall@10 100.00%, 129 passages/s indexed | 0.0129 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-1aa7b3661eb8](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| granite-embedding-311m-multilingual-r2 | Ollama | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 70.92% on 300 queries, recall@10 84.36%, 94.6 passages/s indexed | 0.0287 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-c53bc9bc73f6](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| granite-embedding-english-r2 | KoboldCpp | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 62.44% on 284 queries, recall@10 77.06%, 98.4 passages/s indexed | 0.0562 | [2026-12-05T18:21:28.350049+00:00 · embed-embedding-models-1-a3ae510f0e7d](embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/README.md) |
| granite-embedding-english-r2 | KoboldCpp | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 92.32% on 24 queries, recall@10 100.00%, 102 passages/s indexed | 0.0627 | [2026-12-05T18:21:28.350049+00:00 · embed-embedding-models-1-b832d7edd402](embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/README.md) |
| granite-embedding-english-r2 | KoboldCpp | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 75.92% on 300 queries, recall@10 89.17%, 84.6 passages/s indexed | 0.0242 | [2026-12-05T18:21:28.350049+00:00 · embed-embedding-models-1-5110c1b73a58](embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/README.md) |
| granite-embedding-english-r2 | Ollama | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 62.44% on 284 queries, recall@10 77.06%, 116 passages/s indexed | 0.0348 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-cc20a782e40f](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| granite-embedding-english-r2 | Ollama | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 92.32% on 24 queries, recall@10 100.00%, 142 passages/s indexed | 0.027 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-e5a08a64da97](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| granite-embedding-english-r2 | Ollama | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 75.92% on 300 queries, recall@10 89.17%, 98.4 passages/s indexed | 0.0301 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-e19ed37fb7f6](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| lfm2.5-embedding-350m | KoboldCpp | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 61.15% on 284 queries, recall@10 75.47%, 49.7 passages/s indexed | 0.0835 | [2026-12-05T17:26:28.857903+00:00 · embed-embedding-models-1-72a2dc93c21e](embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/README.md) |
| lfm2.5-embedding-350m | KoboldCpp | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 95.39% on 24 queries, recall@10 100.00%, 52.2 passages/s indexed | 0.0777 | [2026-12-05T17:26:28.857903+00:00 · embed-embedding-models-1-c44983e88b0c](embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/README.md) |
| lfm2.5-embedding-350m | KoboldCpp | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 70.34% on 300 queries, recall@10 83.96%, 42.1 passages/s indexed | 0.0396 | [2026-12-05T17:26:28.857903+00:00 · embed-embedding-models-1-db7682edd575](embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/README.md) |
| lfm2.5-embedding-350m | Ollama | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 61.18% on 284 queries, recall@10 75.36%, 119 passages/s indexed | 0.0321 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-08c0ab7d883c](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| lfm2.5-embedding-350m | Ollama | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 95.39% on 24 queries, recall@10 100.00%, 143 passages/s indexed | 0.0135 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-dbbbf9f972df](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| lfm2.5-embedding-350m | Ollama | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 70.15% on 300 queries, recall@10 83.62%, 110 passages/s indexed | 0.0374 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-3b2d22102f80](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| llama-nemotron-embed-1b-v2 | KoboldCpp | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 71.06% on 284 queries, recall@10 83.30%, 19.8 passages/s indexed | 0.0862 | [2026-12-05T17:41:32.837882+00:00 · embed-embedding-models-1-f7d6885dd908](embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/README.md) |
| llama-nemotron-embed-1b-v2 | KoboldCpp | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.94% on 24 queries, recall@10 100.00%, 20.1 passages/s indexed | 0.0991 | [2026-12-05T17:41:32.837882+00:00 · embed-embedding-models-1-ac5aef26274c](embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/README.md) |
| llama-nemotron-embed-1b-v2 | KoboldCpp | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 77.63% on 300 queries, recall@10 90.87%, 18 passages/s indexed | 0.125 | [2026-12-05T17:41:32.837882+00:00 · embed-embedding-models-1-6521f97011e8](embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/README.md) |
| llama-nemotron-embed-1b-v2 | Ollama | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 71.06% on 284 queries, recall@10 83.30%, 95.2 passages/s indexed | 0.0231 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-c143880b6771](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| llama-nemotron-embed-1b-v2 | Ollama | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.94% on 24 queries, recall@10 100.00%, 116 passages/s indexed | 0.0254 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-a92e620e7775](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| llama-nemotron-embed-1b-v2 | Ollama | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 77.63% on 300 queries, recall@10 90.87%, 64.1 passages/s indexed | 0.0758 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-190db6647eaf](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| nomic-embed-text-v1.5 | KoboldCpp | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 61.47% on 284 queries, recall@10 76.30%, 121 passages/s indexed | 0.0558 | [2026-12-05T14:07:05.358455+00:00 · embed-embedding-models-1-cf666a1f5c10](embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/README.md) |
| nomic-embed-text-v1.5 | KoboldCpp | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 92.71% on 24 queries, recall@10 100.00%, 126 passages/s indexed | 0.0627 | [2026-12-05T14:07:05.358455+00:00 · embed-embedding-models-1-ae1af5222fd9](embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/README.md) |
| nomic-embed-text-v1.5 | KoboldCpp | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 70.49% on 300 queries, recall@10 84.29%, 107 passages/s indexed | 0.0236 | [2026-12-05T14:07:05.358455+00:00 · embed-embedding-models-1-96d51e259910](embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/README.md) |
| nomic-embed-text-v1.5 | LM Studio | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 61.47% on 284 queries, recall@10 76.30%, 171 passages/s indexed | 0.0208 | [2026-12-05T14:14:53.647338+00:00 · embed-embedding-models-1-f37bc28b542a](embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/README.md) |
| nomic-embed-text-v1.5 | LM Studio | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 92.71% on 24 queries, recall@10 100.00%, 201 passages/s indexed | 0.0144 | [2026-12-05T14:14:53.647338+00:00 · embed-embedding-models-1-feea70f748b6](embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/README.md) |
| nomic-embed-text-v1.5 | LM Studio | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 70.49% on 300 queries, recall@10 84.29%, 150 passages/s indexed | 0.0231 | [2026-12-05T14:14:53.647338+00:00 · embed-embedding-models-1-d7666284b687](embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/README.md) |
| nomic-embed-text-v1.5 | Ollama | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 61.47% on 284 queries, recall@10 76.30%, 147 passages/s indexed | 0.0255 | [2026-12-05T13:58:52.473234+00:00 · embed-embedding-models-1-b5353e391d19](embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/README.md) |
| nomic-embed-text-v1.5 | Ollama | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 92.71% on 24 queries, recall@10 100.00%, 178 passages/s indexed | 0.0112 | [2026-12-05T13:58:52.473234+00:00 · embed-embedding-models-1-18e2d3bd4530](embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/README.md) |
| nomic-embed-text-v1.5 | Ollama | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 70.49% on 300 queries, recall@10 84.29%, 130 passages/s indexed | 0.0287 | [2026-12-05T13:58:52.473234+00:00 · embed-embedding-models-1-f9f1015098ca](embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/README.md) |
| nomic-embed-text-v2-moe | KoboldCpp | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 65.28% on 284 queries, recall@10 79.49%, 114 passages/s indexed | 0.0705 | [2026-12-05T18:13:27.704194+00:00 · embed-embedding-models-1-a10621d41113](embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/README.md) |
| nomic-embed-text-v2-moe | KoboldCpp | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.13% on 24 queries, recall@10 100.00%, 129 passages/s indexed | 0.0628 | [2026-12-05T18:13:27.704194+00:00 · embed-embedding-models-1-3b12e258ff9b](embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/README.md) |
| nomic-embed-text-v2-moe | KoboldCpp | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 66.89% on 300 queries, recall@10 80.22%, 113 passages/s indexed | 0.0268 | [2026-12-05T18:13:27.704194+00:00 · embed-embedding-models-1-9d0ef8313983](embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/README.md) |
| nomic-embed-text-v2-moe | LM Studio | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 65.17% on 284 queries, recall@10 79.93%, 176 passages/s indexed | 0.0208 | [2026-12-05T23:35:40.825426+00:00 · embed-embedding-models-1-c308df1c735f](embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/README.md) |
| nomic-embed-text-v2-moe | LM Studio | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.68% on 24 queries, recall@10 100.00%, 193 passages/s indexed | 0.00916 | [2026-12-05T23:35:40.825426+00:00 · embed-embedding-models-1-37de99b49711](embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/README.md) |
| nomic-embed-text-v2-moe | LM Studio | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 67.35% on 300 queries, recall@10 80.22%, 163 passages/s indexed | 0.0343 | [2026-12-05T23:35:40.825426+00:00 · embed-embedding-models-1-c70b2dd05a5a](embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/README.md) |
| nomic-embed-text-v2-moe | Ollama | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 65.17% on 284 queries, recall@10 79.93%, 147 passages/s indexed | 0.0288 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-04b69b7dcd42](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| nomic-embed-text-v2-moe | Ollama | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.68% on 24 queries, recall@10 100.00%, 161 passages/s indexed | 0.029 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-940b5782c370](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| nomic-embed-text-v2-moe | Ollama | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 67.35% on 300 queries, recall@10 80.22%, 143 passages/s indexed | 0.0347 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-2adffa1143b1](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| qwen3-embedding-0.6b | KoboldCpp | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 62.05% on 284 queries, recall@10 75.25%, 5.85 passages/s indexed | 0.214 | [2026-12-05T18:30:22.761130+00:00 · embed-embedding-models-1-17aa05f97b3b](embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/README.md) |
| qwen3-embedding-0.6b | KoboldCpp | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 95.53% on 24 queries, recall@10 100.00%, 5.76 passages/s indexed | 0.227 | [2026-12-05T18:30:22.761130+00:00 · embed-embedding-models-1-1f40ae9b8517](embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/README.md) |
| qwen3-embedding-0.6b | KoboldCpp | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 69.74% on 300 queries, recall@10 83.43%, 5.35 passages/s indexed | 0.178 | [2026-12-05T18:30:22.761130+00:00 · embed-embedding-models-1-f43339a0725a](embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/README.md) |
| qwen3-embedding-0.6b | LM Studio | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 62.05% on 284 queries, recall@10 75.25%, 80.3 passages/s indexed | 0.02 | [2026-12-05T23:41:45.504642+00:00 · embed-embedding-models-1-7f40a1a82191](embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/README.md) |
| qwen3-embedding-0.6b | LM Studio | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 95.53% on 24 queries, recall@10 100.00%, 88.2 passages/s indexed | 0.0207 | [2026-12-05T23:41:45.504642+00:00 · embed-embedding-models-1-7063afa6db96](embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/README.md) |
| qwen3-embedding-0.6b | LM Studio | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 69.74% on 300 queries, recall@10 83.43%, 59.6 passages/s indexed | 0.0225 | [2026-12-05T23:41:45.504642+00:00 · embed-embedding-models-1-9e904570f1a1](embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/README.md) |
| qwen3-embedding-0.6b | Ollama | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 62.05% on 284 queries, recall@10 75.25%, 83.5 passages/s indexed | 0.0328 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-f355f24c6cca](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| qwen3-embedding-0.6b | Ollama | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 95.53% on 24 queries, recall@10 100.00%, 92.9 passages/s indexed | 0.0163 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-bcd2a5716851](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| qwen3-embedding-0.6b | Ollama | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 69.74% on 300 queries, recall@10 83.43%, 64.7 passages/s indexed | 0.0498 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-af1d46262aaf](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| qwen3-embedding-4b | KoboldCpp | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 66.29% on 284 queries, recall@10 78.56%, 5.74 passages/s indexed | 0.192 | [2026-12-05T20:10:53.634809+00:00 · embed-embedding-models-1-3eb15eab73b0](embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/README.md) |
| qwen3-embedding-4b | KoboldCpp | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 94.62% on 24 queries, recall@10 100.00%, 6.03 passages/s indexed | 0.219 | [2026-12-05T20:10:53.634809+00:00 · embed-embedding-models-1-f3cf87fd8137](embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/README.md) |
| qwen3-embedding-4b | KoboldCpp | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 78.69% on 300 queries, recall@10 92.50%, 4.97 passages/s indexed | 0.183 | [2026-12-05T20:10:53.634809+00:00 · embed-embedding-models-1-1e2fc7bc62b1](embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/README.md) |
| qwen3-embedding-4b | LM Studio | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 66.22% on 284 queries, recall@10 78.57%, 38.5 passages/s indexed | 0.0318 | [2026-12-06T00:02:33.880046+00:00 · embed-embedding-models-1-15c41a1f49e2](embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/README.md) |
| qwen3-embedding-4b | LM Studio | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 96.16% on 24 queries, recall@10 100.00%, 55.1 passages/s indexed | 0.0286 | [2026-12-06T00:02:33.880046+00:00 · embed-embedding-models-1-388a949ab460](embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/README.md) |
| qwen3-embedding-4b | LM Studio | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 78.48% on 300 queries, recall@10 92.50%, 20.4 passages/s indexed | 0.0317 | [2026-12-06T00:02:33.880046+00:00 · embed-embedding-models-1-aa3d1607354a](embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/README.md) |
| qwen3-embedding-4b | Ollama | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 66.22% on 284 queries, recall@10 78.57%, 39.3 passages/s indexed | 0.0324 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-307e5002bd0c](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| qwen3-embedding-4b | Ollama | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 96.16% on 24 queries, recall@10 100.00%, 57.9 passages/s indexed | 0.0241 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-d0d2a690f996](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| qwen3-embedding-4b | Ollama | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 78.48% on 300 queries, recall@10 92.50%, 20.8 passages/s indexed | 0.0328 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-202c4f3470b4](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| qwen3-embedding-8b | KoboldCpp | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 70.52% on 284 queries, recall@10 83.22%, 5.42 passages/s indexed | 0.18 | [2026-12-05T21:42:10.245386+00:00 · embed-embedding-models-1-06ac75d64afb](embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/README.md) |
| qwen3-embedding-8b | KoboldCpp | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 95.98% on 24 queries, recall@10 100.00%, 5.75 passages/s indexed | 0.219 | [2026-12-05T21:42:10.245386+00:00 · embed-embedding-models-1-8be16fac5c5b](embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/README.md) |
| qwen3-embedding-8b | KoboldCpp | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 78.55% on 300 queries, recall@10 92.06%, 4.45 passages/s indexed | 0.188 | [2026-12-05T21:42:10.245386+00:00 · embed-embedding-models-1-ab17cf485dd3](embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/README.md) |
| qwen3-embedding-8b | LM Studio | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 70.52% on 284 queries, recall@10 83.22%, 24.7 passages/s indexed | 0.04 | [2026-12-06T00:29:45.068290+00:00 · embed-embedding-models-1-0bb39362366f](embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/README.md) |
| qwen3-embedding-8b | LM Studio | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 95.98% on 24 queries, recall@10 100.00%, 37.4 passages/s indexed | 0.0355 | [2026-12-06T00:29:45.068290+00:00 · embed-embedding-models-1-e151886f4631](embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/README.md) |
| qwen3-embedding-8b | LM Studio | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 78.55% on 300 queries, recall@10 92.06%, 12.1 passages/s indexed | 0.0421 | [2026-12-06T00:29:45.068290+00:00 · embed-embedding-models-1-4b95a2a17595](embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/README.md) |
| qwen3-embedding-8b | Ollama | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 70.52% on 284 queries, recall@10 83.22%, 25.1 passages/s indexed | 0.0402 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-e3a38bc91915](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| qwen3-embedding-8b | Ollama | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 95.98% on 24 queries, recall@10 100.00%, 38.1 passages/s indexed | 0.0393 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-addb7bd92165](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| qwen3-embedding-8b | Ollama | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 78.55% on 300 queries, recall@10 92.06%, 12.3 passages/s indexed | 0.0413 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-184915f38855](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| snowflake-arctic-embed2 | Ollama | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 66.14% on 284 queries, recall@10 80.24%, 86.9 passages/s indexed | 0.0327 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-db7cf8f51412](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| snowflake-arctic-embed2 | Ollama | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.04% on 24 queries, recall@10 100.00%, 94 passages/s indexed | 0.0245 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-49f71a9745da](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| snowflake-arctic-embed2 | Ollama | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 70.91% on 300 queries, recall@10 83.51%, 67.9 passages/s indexed | 0.0523 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-4add20d6028c](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| voyage-4-nano | Ollama | retrieval | succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 72.12% on 284 queries, recall@10 84.98%, 119 passages/s indexed | 0.0307 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-60eec540309f](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| voyage-4-nano | Ollama | retrieval | succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.17% on 24 queries, recall@10 100.00%, 136 passages/s indexed | 0.0131 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-5db683d638e1](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| voyage-4-nano | Ollama | retrieval | succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 74.97% on 300 queries, recall@10 86.59%, 98.8 passages/s indexed | 0.0336 | [2026-12-05T14:21:54.897739+00:00 · embed-embedding-models-1-906d42008477](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |

</details>

[Run settings and experiment details](index/recommended/raider-windows/embedding-models.md).

<a id="runs-raider-windows-hardware-fit"></a>

##### hardware-fit

<details><summary>Show all 6 published jobs</summary>

| Model | Harness | Mode | Status | Workload | Completed | Checks passed | First text (median s) | Input / configured context (tokens) | Placement evidence | Publication / job |
|---|---|---|---|---|---|---|---|---|---|---|
| gpt-oss-20b-mxfp4 | KoboldCpp | measured | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.574 | 33–57 / 4096 | 25 of 25 layers reported on GPU | [2026-12-04T13:36:48.124308+00:00 · fit-hardware-fit-1-8587148155bf](hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md) |
| gpt-oss-20b-mxfp4 | LM Studio | measured | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.505 | 79–103 / 4096 | fit inferred from device memory, layer count unknown | [2026-12-04T13:36:48.124308+00:00 · fit-hardware-fit-1-ac8e9fc2194f](hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md) |
| gpt-oss-20b-mxfp4 | Ollama | measured | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.419 | 79–103 / 4096 | 25 of 25 layers reported on GPU | [2026-12-04T13:36:48.124308+00:00 · fit-hardware-fit-1-6606b76c7d4d](hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md) |
| medgemma2-e4b-q8_0 | KoboldCpp | measured | failed | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 0.582 | 23–46 / 4096 | 43 of 43 layers reported on GPU | [2026-12-04T13:45:49.012279+00:00 · fit-hardware-fit-1-c80026de3b59](hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/README.md) |
| medgemma2-e4b-q8_0 | LM Studio | measured | failed | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.94 | 30–53 / 4096 | layer placement unknown | [2026-12-04T13:45:49.012279+00:00 · fit-hardware-fit-1-02af95d1512b](hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/README.md) |
| medgemma2-e4b-q8_0 | Ollama | measured | failed | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.84 | 30–53 / 4096 | 43 of 43 layers reported on GPU | [2026-12-04T13:45:49.012279+00:00 · fit-hardware-fit-1-aa2ebcbf6f59](hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/README.md) |

</details>

[Run settings and experiment details](index/recommended/raider-windows/hardware-fit.md).

<a id="runs-raider-windows-legal-models"></a>

##### legal-models

<details><summary>Show all 64 published jobs</summary>

| Model | Harness | Mode | Status | Workload | Completed | Checks passed | First text (median s) | Publication / job |
|---|---|---|---|---|---|---|---|---|
| fixture | fixture | retrieval · fixture | succeeded | 16 fictional matters | not recorded | 39/56 | not recorded | [2026-11-15T13:37:29.207211+00:00 · retrieval-legal-benchmark-1-a051474dea68](legal-benchmark/campaign-20261115T133729Z-ff84f63f-retrieval-legal-benchmark-1/README.md) |
| llm-eval-gemma4-31b | KoboldCpp | score · score-only | succeeded | 16 fictional matters | not recorded | 4/32 | not recorded | [2026-12-10T01:02:16.777441+00:00 · score-legal-models-1-29d5acead93f](legal-models/campaign-20261210T010216Z-b2a208b7-score-legal-models-1/README.md) |
| llm-eval-gemma4-31b | KoboldCpp | generation · measured | succeeded | 16 fictional matters | not recorded | 4/32 | not recorded | [2026-12-09T20:17:12.990994+00:00 · generation-legal-models-1-282ef17525cf](legal-models/campaign-20261209T201712Z-61e5ac06-generation-legal-models-1/README.md) |
| llm-eval-gemma4-31b | KoboldCpp | workflow · measured | succeeded | 16 fictional matters | not recorded | 4/32 | not recorded | [2026-12-09T20:17:12.990994+00:00 · workflow-legal-models-1-047c18a9ef19](legal-models/campaign-20261209T201712Z-61e5ac06-workflow-legal-models-1/README.md) |
| llm-eval-gemma4-31b:locked | Ollama | score · score-only | succeeded | 16 fictional matters | not recorded | 4/32 | not recorded | [2026-12-08T11:17:45.005757+00:00 · score-legal-models-1-29d5acead93f](legal-models/campaign-20261208T111745Z-4b96594c-score-legal-models-1/README.md) |
| llm-eval-gemma4-31b:locked | Ollama | generation · measured | succeeded | 16 fictional matters | not recorded | 4/32 | not recorded | [2026-12-08T06:29:55.555589+00:00 · generation-legal-models-1-282ef17525cf](legal-models/campaign-20261208T062955Z-08b0a5ef-generation-legal-models-1/README.md) |
| llm-eval-gemma4-31b:locked | Ollama | workflow · measured | succeeded | 16 fictional matters | not recorded | 4/32 | not recorded | [2026-12-08T06:29:55.555589+00:00 · workflow-legal-models-1-047c18a9ef19](legal-models/campaign-20261208T062955Z-08b0a5ef-workflow-legal-models-1/README.md) |
| llm-eval-gpt-oss-20b | KoboldCpp | score · score-only | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-07T13:56:53.576892+00:00 · score-legal-models-1-29d5acead93f](legal-models/campaign-20261207T135653Z-141b6d2e-score-legal-models-1/README.md) |
| llm-eval-gpt-oss-20b | KoboldCpp | generation · measured | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-07T13:47:22.216727+00:00 · generation-legal-models-1-282ef17525cf](legal-models/campaign-20261207T134722Z-47beb582-generation-legal-models-1/README.md) |
| llm-eval-gpt-oss-20b | KoboldCpp | workflow · measured | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-07T13:47:22.216727+00:00 · workflow-legal-models-1-047c18a9ef19](legal-models/campaign-20261207T134722Z-47beb582-workflow-legal-models-1/README.md) |
| llm-eval-gpt-oss-20b | KoboldCpp | score · score-only | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-07T13:18:12.188332+00:00 · score-legal-models-1-29d5acead93f](legal-models/campaign-20261207T131812Z-9d305c94-score-legal-models-1/README.md) |
| llm-eval-gpt-oss-20b | KoboldCpp | generation · measured | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-07T13:11:54.206559+00:00 · generation-legal-models-1-282ef17525cf](legal-models/campaign-20261207T131154Z-9012fab1-generation-legal-models-1/README.md) |
| llm-eval-gpt-oss-20b | KoboldCpp | workflow · measured | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-07T13:11:54.206559+00:00 · workflow-legal-models-1-047c18a9ef19](legal-models/campaign-20261207T131154Z-9012fab1-workflow-legal-models-1/README.md) |
| llm-eval-gpt-oss-20b | LM Studio | score · score-only | succeeded | 16 fictional matters | not recorded | 5/32 | not recorded | [2026-12-10T01:33:57.261247+00:00 · score-legal-models-1-29d5acead93f](legal-models/campaign-20261210T013357Z-256937bf-score-legal-models-1/README.md) |
| llm-eval-gpt-oss-20b | LM Studio | generation · measured | succeeded | 16 fictional matters | not recorded | 5/32 | not recorded | [2026-12-10T01:14:55.209586+00:00 · generation-legal-models-1-282ef17525cf](legal-models/campaign-20261210T011455Z-2f788ddb-generation-legal-models-1/README.md) |
| llm-eval-gpt-oss-20b | LM Studio | workflow · measured | succeeded | 16 fictional matters | not recorded | 2/32 | not recorded | [2026-12-10T01:14:55.209586+00:00 · workflow-legal-models-1-047c18a9ef19](legal-models/campaign-20261210T011455Z-2f788ddb-workflow-legal-models-1/README.md) |
| llm-eval-gpt-oss-20b | LM Studio | score · score-only | succeeded | 16 fictional matters | not recorded | 2/32 | not recorded | [2026-12-10T01:14:32.317157+00:00 · score-legal-models-1-29d5acead93f](legal-models/campaign-20261210T011432Z-2dc3e66d-score-legal-models-1/README.md) |
| llm-eval-gpt-oss-20b | LM Studio | generation · measured | succeeded | 16 fictional matters | not recorded | 2/32 | not recorded | [2026-12-10T01:03:53.756083+00:00 · generation-legal-models-1-282ef17525cf](legal-models/campaign-20261210T010353Z-49b13123-generation-legal-models-1/README.md) |
| llm-eval-gpt-oss-20b | LM Studio | workflow · measured | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-10T01:03:53.756083+00:00 · workflow-legal-models-1-047c18a9ef19](legal-models/campaign-20261210T010353Z-49b13123-workflow-legal-models-1/README.md) |
| llm-eval-gpt-oss-20b:locked | Ollama | score · score-only | succeeded | 16 fictional matters | not recorded | 3/32 | not recorded | [2026-12-07T12:56:06.169536+00:00 · score-legal-models-1-29d5acead93f](legal-models/campaign-20261207T125606Z-a649cb66-score-legal-models-1/README.md) |
| llm-eval-gpt-oss-20b:locked | Ollama | generation · measured | succeeded | 16 fictional matters | not recorded | 3/32 | not recorded | [2026-12-07T12:49:52.547832+00:00 · generation-legal-models-1-282ef17525cf](legal-models/campaign-20261207T124952Z-d65249d5-generation-legal-models-1/README.md) |
| llm-eval-gpt-oss-20b:locked | Ollama | workflow · measured | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-07T12:49:52.547832+00:00 · workflow-legal-models-1-047c18a9ef19](legal-models/campaign-20261207T124952Z-d65249d5-workflow-legal-models-1/README.md) |
| llm-eval-gpt-oss-20b:locked | Ollama | score · score-only | succeeded | 16 fictional matters | not recorded | 4/32 | not recorded | [2026-12-07T12:49:30.423784+00:00 · score-legal-models-1-29d5acead93f](legal-models/campaign-20261207T124930Z-7782ec3e-score-legal-models-1/README.md) |
| llm-eval-gpt-oss-20b:locked | Ollama | generation · measured | succeeded | 16 fictional matters | not recorded | 4/32 | not recorded | [2026-12-07T12:42:57.300869+00:00 · generation-legal-models-1-282ef17525cf](legal-models/campaign-20261207T124257Z-1d771b60-generation-legal-models-1/README.md) |
| llm-eval-gpt-oss-20b:locked | Ollama | workflow · measured | succeeded | 16 fictional matters | not recorded | 3/32 | not recorded | [2026-12-07T12:42:57.300869+00:00 · workflow-legal-models-1-047c18a9ef19](legal-models/campaign-20261207T124257Z-1d771b60-workflow-legal-models-1/README.md) |
| llm-eval-inkling2-mini-26b | KoboldCpp | score · score-only | succeeded | 16 fictional matters | not recorded | 6/32 | not recorded | [2026-12-07T17:19:59.832766+00:00 · score-legal-models-1-29d5acead93f](legal-models/campaign-20261207T171959Z-4b4cfe34-score-legal-models-1/README.md) |
| llm-eval-inkling2-mini-26b | KoboldCpp | generation · measured | succeeded | 16 fictional matters | not recorded | 6/32 | not recorded | [2026-12-07T17:01:44.545311+00:00 · generation-legal-models-1-282ef17525cf](legal-models/campaign-20261207T170144Z-3beb2bb4-generation-legal-models-1/README.md) |
| llm-eval-inkling2-mini-26b | KoboldCpp | workflow · measured | succeeded | 16 fictional matters | not recorded | 4/32 | not recorded | [2026-12-07T17:01:44.545311+00:00 · workflow-legal-models-1-047c18a9ef19](legal-models/campaign-20261207T170144Z-3beb2bb4-workflow-legal-models-1/README.md) |
| llm-eval-inkling2-mini-26b | KoboldCpp | score · score-only | succeeded | 16 fictional matters | not recorded | 6/32 | not recorded | [2026-12-07T14:39:01.779472+00:00 · score-legal-models-1-29d5acead93f](legal-models/campaign-20261207T143901Z-59d3a838-score-legal-models-1/README.md) |
| llm-eval-inkling2-mini-26b | KoboldCpp | generation · measured | succeeded | 16 fictional matters | not recorded | 6/32 | not recorded | [2026-12-07T14:21:01.331196+00:00 · generation-legal-models-1-282ef17525cf](legal-models/campaign-20261207T142101Z-aacfc33c-generation-legal-models-1/README.md) |
| llm-eval-inkling2-mini-26b | KoboldCpp | workflow · measured | succeeded | 16 fictional matters | not recorded | 4/32 | not recorded | [2026-12-07T14:21:01.331196+00:00 · workflow-legal-models-1-047c18a9ef19](legal-models/campaign-20261207T142101Z-aacfc33c-workflow-legal-models-1/README.md) |
| llm-eval-inkling2-mini-26b | LM Studio | score · score-only | succeeded | 16 fictional matters | not recorded | 5/32 | not recorded | [2026-12-10T02:58:33.017284+00:00 · score-legal-models-1-29d5acead93f](legal-models/campaign-20261210T025833Z-c99683be-score-legal-models-1/README.md) |
| llm-eval-inkling2-mini-26b | LM Studio | generation · measured | succeeded | 16 fictional matters | not recorded | 5/32 | not recorded | [2026-12-10T01:34:25.178769+00:00 · generation-legal-models-1-282ef17525cf](legal-models/campaign-20261210T013425Z-a8d6fdec-generation-legal-models-1/README.md) |
| llm-eval-inkling2-mini-26b | LM Studio | workflow · measured | succeeded | 16 fictional matters | not recorded | 2/32 | not recorded | [2026-12-10T01:34:25.178769+00:00 · workflow-legal-models-1-047c18a9ef19](legal-models/campaign-20261210T013425Z-a8d6fdec-workflow-legal-models-1/README.md) |
| llm-eval-inkling2-mini-26b:locked | Ollama | score · score-only | succeeded | 16 fictional matters | not recorded | 5/32 | not recorded | [2026-12-09T05:41:19.283689+00:00 · score-legal-models-1-29d5acead93f](legal-models/campaign-20261209T054119Z-393ca398-score-legal-models-1/README.md) |
| llm-eval-inkling2-mini-26b:locked | Ollama | generation · measured | succeeded | 16 fictional matters | not recorded | 5/32 | not recorded | [2026-12-09T04:12:26.238023+00:00 · generation-legal-models-1-282ef17525cf](legal-models/campaign-20261209T041226Z-26e4ec87-generation-legal-models-1/README.md) |
| llm-eval-inkling2-mini-26b:locked | Ollama | workflow · measured | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-09T04:12:26.238023+00:00 · workflow-legal-models-1-047c18a9ef19](legal-models/campaign-20261209T041226Z-26e4ec87-workflow-legal-models-1/README.md) |
| llm-eval-inkling2-mini-26b:locked | Ollama | score · score-only | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-07T14:15:50.252004+00:00 · score-legal-models-1-29d5acead93f](legal-models/campaign-20261207T141550Z-3ab60495-score-legal-models-1/README.md) |
| llm-eval-inkling2-mini-26b:locked | Ollama | generation · measured | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-07T13:57:38.613610+00:00 · generation-legal-models-1-282ef17525cf](legal-models/campaign-20261207T135738Z-c3ed9e80-generation-legal-models-1/README.md) |
| llm-eval-inkling2-mini-26b:locked | Ollama | workflow · measured | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-07T13:57:38.613610+00:00 · workflow-legal-models-1-047c18a9ef19](legal-models/campaign-20261207T135738Z-c3ed9e80-workflow-legal-models-1/README.md) |
| llm-eval-kimi-linear-48b:locked | Ollama | score · score-only | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-11-15T14:00:33.662753+00:00 · score-legal-benchmark-1-29d5acead93f](legal-benchmark/campaign-20261115T140033Z-ed2177f1-score-legal-benchmark-1/README.md) |
| llm-eval-kimi-linear-48b:locked | Ollama | generation · measured | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-11-15T13:37:29.207211+00:00 · generation-legal-benchmark-1-282ef17525cf](legal-benchmark/campaign-20261115T133729Z-ff84f63f-generation-legal-benchmark-1/README.md) |
| llm-eval-kimi-linear-48b:locked | Ollama | workflow · measured | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-11-15T13:37:29.207211+00:00 · workflow-legal-benchmark-1-047c18a9ef19](legal-benchmark/campaign-20261115T133729Z-ff84f63f-workflow-legal-benchmark-1/README.md) |
| llm-eval-muse-glimmer-30b | KoboldCpp | score · score-only | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-08T01:23:07.800014+00:00 · score-legal-models-1-29d5acead93f](legal-models/campaign-20261208T012307Z-ee65e112-score-legal-models-1/README.md) |
| llm-eval-muse-glimmer-30b | KoboldCpp | generation · measured | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-08T01:00:17.292020+00:00 · generation-legal-models-1-282ef17525cf](legal-models/campaign-20261208T010017Z-b10e190d-generation-legal-models-1/README.md) |
| llm-eval-muse-glimmer-30b | KoboldCpp | workflow · measured | succeeded | 16 fictional matters | not recorded | 3/32 | not recorded | [2026-12-08T01:00:17.292020+00:00 · workflow-legal-models-1-047c18a9ef19](legal-models/campaign-20261208T010017Z-b10e190d-workflow-legal-models-1/README.md) |
| llm-eval-muse-glimmer-30b | KoboldCpp | score · score-only | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-07T17:52:17.303760+00:00 · score-legal-models-1-29d5acead93f](legal-models/campaign-20261207T175217Z-8e349a56-score-legal-models-1/README.md) |
| llm-eval-muse-glimmer-30b | KoboldCpp | generation · measured | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-07T17:29:26.166135+00:00 · generation-legal-models-1-282ef17525cf](legal-models/campaign-20261207T172926Z-e6ad4ebe-generation-legal-models-1/README.md) |
| llm-eval-muse-glimmer-30b | KoboldCpp | workflow · measured | succeeded | 16 fictional matters | not recorded | 3/32 | not recorded | [2026-12-07T17:29:26.166135+00:00 · workflow-legal-models-1-047c18a9ef19](legal-models/campaign-20261207T172926Z-e6ad4ebe-workflow-legal-models-1/README.md) |
| llm-eval-muse-glimmer-30b | LM Studio | score · score-only | succeeded | 16 fictional matters | not recorded | 4/32 | not recorded | [2026-12-10T06:03:01.887195+00:00 · score-legal-models-1-29d5acead93f](legal-models/campaign-20261210T060301Z-ef825547-score-legal-models-1/README.md) |
| llm-eval-muse-glimmer-30b | LM Studio | generation · measured | succeeded | 16 fictional matters | not recorded | 4/32 | not recorded | [2026-12-10T02:58:57.896993+00:00 · generation-legal-models-1-282ef17525cf](legal-models/campaign-20261210T025857Z-98b220c9-generation-legal-models-1/README.md) |
| llm-eval-muse-glimmer-30b | LM Studio | workflow · measured | succeeded | 16 fictional matters | not recorded | 1/32 | not recorded | [2026-12-10T02:58:57.896993+00:00 · workflow-legal-models-1-047c18a9ef19](legal-models/campaign-20261210T025857Z-98b220c9-workflow-legal-models-1/README.md) |
| llm-eval-muse-glimmer-30b:locked | Ollama | score · score-only | succeeded | 16 fictional matters | not recorded | 6/32 | not recorded | [2026-12-07T22:01:46.236527+00:00 · score-legal-models-1-29d5acead93f](legal-models/campaign-20261207T220146Z-50666e52-score-legal-models-1/README.md) |
| llm-eval-muse-glimmer-30b:locked | Ollama | generation · measured | succeeded | 16 fictional matters | not recorded | 6/32 | not recorded | [2026-12-07T19:13:20.424107+00:00 · generation-legal-models-1-282ef17525cf](legal-models/campaign-20261207T191320Z-2d0adb91-generation-legal-models-1/README.md) |
| llm-eval-muse-glimmer-30b:locked | Ollama | workflow · measured | succeeded | 16 fictional matters | not recorded | 1/32 | not recorded | [2026-12-07T19:13:20.424107+00:00 · workflow-legal-models-1-047c18a9ef19](legal-models/campaign-20261207T191320Z-2d0adb91-workflow-legal-models-1/README.md) |
| llm-eval-nemotron-nano-30b | KoboldCpp | score · score-only | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-08T03:39:40.287432+00:00 · score-legal-models-1-29d5acead93f](legal-models/campaign-20261208T033940Z-b428e5ac-score-legal-models-1/README.md) |
| llm-eval-nemotron-nano-30b | KoboldCpp | generation · measured | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-08T02:59:36.224015+00:00 · generation-legal-models-1-282ef17525cf](legal-models/campaign-20261208T025936Z-32edacf9-generation-legal-models-1/README.md) |
| llm-eval-nemotron-nano-30b | KoboldCpp | workflow · measured | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-08T02:59:36.224015+00:00 · workflow-legal-models-1-047c18a9ef19](legal-models/campaign-20261208T025936Z-32edacf9-workflow-legal-models-1/README.md) |
| llm-eval-nemotron-nano-30b | LM Studio | score · score-only | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-10T14:13:54.432166+00:00 · score-legal-models-1-29d5acead93f](legal-models/campaign-20261210T141354Z-db613e41-score-legal-models-1/README.md) |
| llm-eval-nemotron-nano-30b | LM Studio | generation · measured | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-10T13:28:37.044221+00:00 · generation-legal-models-1-282ef17525cf](legal-models/campaign-20261210T132837Z-7ddc1b77-generation-legal-models-1/README.md) |
| llm-eval-nemotron-nano-30b | LM Studio | workflow · measured | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-10T13:28:37.044221+00:00 · workflow-legal-models-1-047c18a9ef19](legal-models/campaign-20261210T132837Z-7ddc1b77-workflow-legal-models-1/README.md) |
| llm-eval-nemotron-nano-30b:locked | Ollama | score · score-only | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-08T01:58:59.317782+00:00 · score-legal-models-1-29d5acead93f](legal-models/campaign-20261208T015859Z-e23b604b-score-legal-models-1/README.md) |
| llm-eval-nemotron-nano-30b:locked | Ollama | generation · measured | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-08T01:24:29.276115+00:00 · generation-legal-models-1-282ef17525cf](legal-models/campaign-20261208T012429Z-4a817079-generation-legal-models-1/README.md) |
| llm-eval-nemotron-nano-30b:locked | Ollama | workflow · measured | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-12-08T01:24:29.276115+00:00 · workflow-legal-models-1-047c18a9ef19](legal-models/campaign-20261208T012429Z-4a817079-workflow-legal-models-1/README.md) |

</details>

[Run settings and experiment details](index/recommended/raider-windows/legal-models.md).

<a id="runs-raider-windows-model-offloading"></a>

##### model-offloading

<details><summary>Show all 127 published jobs</summary>

| Model | Harness | Mode | Status | Workload | Completed | Checks passed | First text (median s) | Publication / job |
|---|---|---|---|---|---|---|---|---|
| deepseek-r1-32b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 104 | [2026-11-15T23:02:00.194999+00:00 · offload-model-offloading-1-f98a74d7c1d6](model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1/README.md) |
| deepseek-r1-32b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 82.4 | [2026-11-09T11:12:25.555879+00:00 · offload-model-offloading-1-f98a74d7c1d6](model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/README.md) |
| deepseek-r1-32b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 105 | [2026-11-15T23:02:00.194999+00:00 · offload-model-offloading-1-8cd707175ee0](model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1/README.md) |
| deepseek-r1-32b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 105 | [2026-11-09T11:12:25.555879+00:00 · offload-model-offloading-1-8cd707175ee0](model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/README.md) |
| deepseek-r1-32b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 89.8 | [2026-11-15T23:02:00.194999+00:00 · offload-model-offloading-1-a5f32470b1c5](model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1/README.md) |
| deepseek-r1-32b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 83.3 | [2026-11-09T11:12:25.555879+00:00 · offload-model-offloading-1-a5f32470b1c5](model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/README.md) |
| deepseek-r1-32b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 83.2 | [2026-11-08T14:06:51.610167+00:00 · offload-model-offloading-1-db17c5930ec0](model-offloading/campaign-20261108T140651Z-a0b0cfdf-offload-model-offloading-1/README.md) |
| deepseek-r1-32b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 27.9 | [2026-11-08T03:57:38.117849+00:00 · offload-model-offloading-1-db17c5930ec0](model-offloading/campaign-20261108T035738Z-332b0246-offload-model-offloading-1/README.md) |
| deepseek-r1-32b | Ollama | category-smoke | failed (9 failed warmups) | 9 tasks × 3 measured attempts | 0/27 | 0/27 | not recorded | [2026-11-08T03:53:31.395544+00:00 · offload-model-offloading-1-db17c5930ec0](model-offloading/campaign-20261108T035331Z-833eafe8-offload-model-offloading-1/README.md) |
| deepseek-r1-70b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 144 | [2026-11-16T02:50:21.753757+00:00 · offload-model-offloading-1-0bb8048f47a6](model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1/README.md) |
| deepseek-r1-70b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 143 | [2026-11-10T14:26:45.241321+00:00 · offload-model-offloading-1-0bb8048f47a6](model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/README.md) |
| deepseek-r1-70b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 150 | [2026-11-16T02:50:21.753757+00:00 · offload-model-offloading-1-f3eeb54d9350](model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1/README.md) |
| deepseek-r1-70b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 149 | [2026-11-10T14:26:45.241321+00:00 · offload-model-offloading-1-f3eeb54d9350](model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/README.md) |
| deepseek-r1-70b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 112 | [2026-11-16T02:50:21.753757+00:00 · offload-model-offloading-1-7a0671b05227](model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1/README.md) |
| deepseek-r1-70b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 112 | [2026-11-10T14:26:45.241321+00:00 · offload-model-offloading-1-7a0671b05227](model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/README.md) |
| gemma3-27b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.566 | [2026-11-15T19:38:35.149051+00:00 · offload-model-offloading-1-0eaa61bbc9e3](model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1/README.md) |
| gemma3-27b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.574 | [2026-11-09T17:14:30.068263+00:00 · offload-model-offloading-1-0eaa61bbc9e3](model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/README.md) |
| gemma3-27b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.833 | [2026-11-15T19:38:35.149051+00:00 · offload-model-offloading-1-ad850e1a7450](model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1/README.md) |
| gemma3-27b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.798 | [2026-11-09T17:14:30.068263+00:00 · offload-model-offloading-1-ad850e1a7450](model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/README.md) |
| gemma3-27b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.62 | [2026-11-15T19:38:35.149051+00:00 · offload-model-offloading-1-9a75229f3b0d](model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1/README.md) |
| gemma3-27b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.612 | [2026-11-09T17:14:30.068263+00:00 · offload-model-offloading-1-9a75229f3b0d](model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/README.md) |
| gemma4-26b-moe | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 0.582 | [2026-11-15T16:11:12.164523+00:00 · offload-model-offloading-1-38ffad82cecc](model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1/README.md) |
| gemma4-26b-moe | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 0.576 | [2026-11-11T11:02:34.257275+00:00 · offload-model-offloading-1-38ffad82cecc](model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/README.md) |
| gemma4-26b-moe | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 14.1 | [2026-11-15T16:11:12.164523+00:00 · offload-model-offloading-1-a02fb7d85449](model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1/README.md) |
| gemma4-26b-moe | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 14.2 | [2026-11-11T11:02:34.257275+00:00 · offload-model-offloading-1-a02fb7d85449](model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/README.md) |
| gemma4-26b-moe | Ollama | category-smoke | failed | not recorded | not recorded | unscored | not recorded | [2026-11-15T16:11:12.164523+00:00 · offload-model-offloading-1-f39ebde89ef6](model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1/README.md) |
| gemma4-26b-moe | Ollama | category-smoke | failed | not recorded | not recorded | unscored | not recorded | [2026-11-11T11:02:34.257275+00:00 · offload-model-offloading-1-f39ebde89ef6](model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/README.md) |
| gemma4-31b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 0.581 | [2026-11-15T14:36:06.640631+00:00 · offload-model-offloading-1-44feab011446](model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1/README.md) |
| gemma4-31b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 0.582 | [2026-11-09T15:43:41.594209+00:00 · offload-model-offloading-1-44feab011446](model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/README.md) |
| gemma4-31b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 58.4 | [2026-11-15T14:36:06.640631+00:00 · offload-model-offloading-1-814628ba9504](model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1/README.md) |
| gemma4-31b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 59.7 | [2026-11-09T15:43:41.594209+00:00 · offload-model-offloading-1-814628ba9504](model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/README.md) |
| gemma4-31b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 49.9 | [2026-11-15T14:36:06.640631+00:00 · offload-model-offloading-1-19937807a7ec](model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1/README.md) |
| gemma4-31b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 51.3 | [2026-11-09T18:02:47.256496+00:00 · offload-model-offloading-1-19937807a7ec](model-offloading/campaign-20261109T180247Z-c38f462b-offload-model-offloading-1/README.md) |
| gemma4-31b | Ollama | category-smoke | failed (1 failed warmup) | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 51.2 | [2026-11-09T15:43:41.594209+00:00 · offload-model-offloading-1-19937807a7ec](model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/README.md) |
| glm45-air | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 9/27 | 21.9 | [2026-12-05T08:14:29.822537+00:00 · offload-model-offloading-1-dce5411f982c](model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/README.md) |
| glm45-air | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 9/27 | 23.2 | [2026-12-05T08:14:29.822537+00:00 · offload-model-offloading-1-1bf6aee4763f](model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/README.md) |
| glm45-air | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 22.2 | [2026-12-05T08:14:29.822537+00:00 · offload-model-offloading-1-c0b9eb6e4e0e](model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/README.md) |
| gpt-oss-120b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.574 | [2026-12-05T06:02:48.925489+00:00 · offload-model-offloading-1-6cf98a937665](model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/README.md) |
| gpt-oss-120b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 2.96 | [2026-12-05T06:02:48.925489+00:00 · offload-model-offloading-1-28d96b9a8665](model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/README.md) |
| gpt-oss-120b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 2.53 | [2026-12-05T06:02:48.925489+00:00 · offload-model-offloading-1-24cd3302ecb9](model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/README.md) |
| inkling2-mini-26b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 8.68 | [2026-12-04T14:25:52.903589+00:00 · offload-model-offloading-1-8ae344a3999b](model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/README.md) |
| inkling2-mini-26b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 11.6 | [2026-12-04T14:25:52.903589+00:00 · offload-model-offloading-1-43d615bb4763](model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/README.md) |
| inkling2-mini-26b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 10.4 | [2026-12-04T14:25:52.903589+00:00 · offload-model-offloading-1-0846483be630](model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/README.md) |
| kimi-dev-72b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 0.666 | [2026-11-16T08:06:05.272633+00:00 · offload-model-offloading-1-7274223fc38b](model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1/README.md) |
| kimi-dev-72b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 0.646 | [2026-11-10T19:41:47.897604+00:00 · offload-model-offloading-1-7274223fc38b](model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/README.md) |
| kimi-dev-72b | LM Studio | category-smoke | failed (1 failed warmup) | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 0.566 | [2026-11-16T08:06:05.272633+00:00 · offload-model-offloading-1-d23d1c519653](model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1/README.md) |
| kimi-dev-72b | LM Studio | category-smoke | failed (1 failed warmup) | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 0.572 | [2026-11-10T19:41:47.897604+00:00 · offload-model-offloading-1-d23d1c519653](model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/README.md) |
| kimi-dev-72b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 0.468 | [2026-11-16T08:06:05.272633+00:00 · offload-model-offloading-1-d5ee683b6c7c](model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1/README.md) |
| kimi-dev-72b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 0.475 | [2026-11-10T19:41:47.897604+00:00 · offload-model-offloading-1-d5ee683b6c7c](model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/README.md) |
| kimi-linear-48b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.574 | [2026-11-15T14:02:13.970774+00:00 · offload-model-offloading-1-82c7918309af](model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1/README.md) |
| kimi-linear-48b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.571 | [2026-11-10T11:13:00.463564+00:00 · offload-model-offloading-1-82c7918309af](model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/README.md) |
| kimi-linear-48b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.0946 | [2026-11-15T14:02:13.970774+00:00 · offload-model-offloading-1-fdca39ed8f98](model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1/README.md) |
| kimi-linear-48b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.0922 | [2026-11-10T11:13:00.463564+00:00 · offload-model-offloading-1-fdca39ed8f98](model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/README.md) |
| kimi-linear-48b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.0937 | [2026-11-15T14:02:13.970774+00:00 · offload-model-offloading-1-400d91c422e5](model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1/README.md) |
| kimi-linear-48b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.1 | [2026-11-10T11:13:00.463564+00:00 · offload-model-offloading-1-400d91c422e5](model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/README.md) |
| laguna-xs21 | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 0.579 | [2026-11-15T16:40:43.760423+00:00 · offload-model-offloading-1-935056637371](model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1/README.md) |
| laguna-xs21 | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 0.581 | [2026-11-10T10:27:03.750807+00:00 · offload-model-offloading-1-935056637371](model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/README.md) |
| laguna-xs21 | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 12/27 | 15.3 | [2026-11-15T16:40:43.760423+00:00 · offload-model-offloading-1-de7260ca9c77](model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1/README.md) |
| laguna-xs21 | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 15.5 | [2026-11-10T10:27:03.750807+00:00 · offload-model-offloading-1-de7260ca9c77](model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/README.md) |
| laguna-xs21 | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 12.1 | [2026-11-15T16:40:43.760423+00:00 · offload-model-offloading-1-2506bfe7a950](model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1/README.md) |
| laguna-xs21 | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 11.9 | [2026-11-10T10:27:03.750807+00:00 · offload-model-offloading-1-2506bfe7a950](model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/README.md) |
| llama3-70b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.615 | [2026-11-15T21:52:31.111711+00:00 · offload-model-offloading-1-c2e750a5613c](model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1/README.md) |
| llama3-70b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.61 | [2026-11-10T13:07:29.736928+00:00 · offload-model-offloading-1-c2e750a5613c](model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/README.md) |
| llama3-70b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.477 | [2026-11-15T21:52:31.111711+00:00 · offload-model-offloading-1-efa5ea7463d1](model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1/README.md) |
| llama3-70b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.455 | [2026-11-10T13:07:29.736928+00:00 · offload-model-offloading-1-efa5ea7463d1](model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/README.md) |
| llama3-70b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.462 | [2026-11-15T21:52:31.111711+00:00 · offload-model-offloading-1-fcb1df403f7f](model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1/README.md) |
| llama3-70b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.396 | [2026-11-10T13:07:29.736928+00:00 · offload-model-offloading-1-fcb1df403f7f](model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/README.md) |
| llama31-70b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 12/27 | 0.606 | [2026-11-15T21:05:03.224807+00:00 · offload-model-offloading-1-b9f131a1a9c3](model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1/README.md) |
| llama31-70b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 12/27 | 0.609 | [2026-11-10T12:23:14.550777+00:00 · offload-model-offloading-1-b9f131a1a9c3](model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/README.md) |
| llama31-70b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 0.92 | [2026-11-15T21:05:03.224807+00:00 · offload-model-offloading-1-c10fd55e6c38](model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1/README.md) |
| llama31-70b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 0.891 | [2026-11-10T12:23:14.550777+00:00 · offload-model-offloading-1-c10fd55e6c38](model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/README.md) |
| llama31-70b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 0.783 | [2026-11-15T21:05:03.224807+00:00 · offload-model-offloading-1-ca78ec6a2979](model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1/README.md) |
| llama31-70b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 0.756 | [2026-11-10T12:23:14.550777+00:00 · offload-model-offloading-1-ca78ec6a2979](model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/README.md) |
| llama33-70b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.614 | [2026-11-15T20:15:25.393388+00:00 · offload-model-offloading-1-2974ef96487f](model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1/README.md) |
| llama33-70b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.615 | [2026-11-10T11:36:59.213334+00:00 · offload-model-offloading-1-2974ef96487f](model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/README.md) |
| llama33-70b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.479 | [2026-11-15T20:15:25.393388+00:00 · offload-model-offloading-1-0390c62a7124](model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1/README.md) |
| llama33-70b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.455 | [2026-11-10T11:36:59.213334+00:00 · offload-model-offloading-1-0390c62a7124](model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/README.md) |
| llama33-70b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.414 | [2026-11-15T20:15:25.393388+00:00 · offload-model-offloading-1-691c92382f24](model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1/README.md) |
| llama33-70b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.394 | [2026-11-10T11:36:59.213334+00:00 · offload-model-offloading-1-691c92382f24](model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/README.md) |
| medgemma2-26b-moe | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 0.579 | [2026-12-04T14:03:52.221545+00:00 · offload-model-offloading-1-c552cf9ecb5f](model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/README.md) |
| medgemma2-26b-moe | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 5.47 | [2026-12-04T14:03:52.221545+00:00 · offload-model-offloading-1-678e365a89fa](model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/README.md) |
| medgemma2-26b-moe | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 4.67 | [2026-12-04T14:03:52.221545+00:00 · offload-model-offloading-1-84fd8f928b2a](model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/README.md) |
| mistral-small31 | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 0.583 | [2026-11-15T18:49:31.853876+00:00 · offload-model-offloading-1-129abf22eb9d](model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1/README.md) |
| mistral-small31 | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 0.583 | [2026-11-10T08:34:34.409387+00:00 · offload-model-offloading-1-129abf22eb9d](model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/README.md) |
| mistral-small31 | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 0.46 | [2026-11-15T18:49:31.853876+00:00 · offload-model-offloading-1-d7be41a213b0](model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1/README.md) |
| mistral-small31 | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 0.451 | [2026-11-10T08:34:34.409387+00:00 · offload-model-offloading-1-d7be41a213b0](model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/README.md) |
| mistral-small31 | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 0.369 | [2026-11-15T18:49:31.853876+00:00 · offload-model-offloading-1-7fe65a7e7e83](model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1/README.md) |
| mistral-small31 | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 0.363 | [2026-11-10T08:34:34.409387+00:00 · offload-model-offloading-1-7fe65a7e7e83](model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/README.md) |
| muse-glimmer-30b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.582 | [2026-12-04T16:28:33.876245+00:00 · offload-model-offloading-1-1cdda96dd020](model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/README.md) |
| muse-glimmer-30b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 45.3 | [2026-12-04T16:28:33.876245+00:00 · offload-model-offloading-1-8b6c78ec4977](model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/README.md) |
| muse-glimmer-30b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 33.1 | [2026-12-04T16:28:33.876245+00:00 · offload-model-offloading-1-644ff6254d23](model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/README.md) |
| nemotron-nano-30b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 0.58 | [2026-11-15T17:29:56.449469+00:00 · offload-model-offloading-1-d181c9d1571a](model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1/README.md) |
| nemotron-nano-30b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 0.582 | [2026-11-09T17:49:15.300387+00:00 · offload-model-offloading-1-d181c9d1571a](model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/README.md) |
| nemotron-nano-30b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 4.53 | [2026-11-15T17:29:56.449469+00:00 · offload-model-offloading-1-efb881da8017](model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1/README.md) |
| nemotron-nano-30b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 4.3 | [2026-11-09T17:49:15.300387+00:00 · offload-model-offloading-1-efb881da8017](model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/README.md) |
| nemotron-nano-30b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 2.27 | [2026-11-15T17:29:56.449469+00:00 · offload-model-offloading-1-0ea783c16fdf](model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1/README.md) |
| nemotron-nano-30b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 2.22 | [2026-11-09T17:49:15.300387+00:00 · offload-model-offloading-1-0ea783c16fdf](model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/README.md) |
| nemotron-super-49b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 181 | [2026-11-16T20:10:01.097584+00:00 · offload-model-offloading-1-e10f80682fcb](model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1/README.md) |
| nemotron-super-49b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 182 | [2026-11-09T18:48:09.860085+00:00 · offload-model-offloading-1-e10f80682fcb](model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/README.md) |
| nemotron-super-49b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 9/27 | 192 | [2026-11-16T20:10:01.097584+00:00 · offload-model-offloading-1-39784eb03258](model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1/README.md) |
| nemotron-super-49b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 12/27 | 219 | [2026-11-09T18:48:09.860085+00:00 · offload-model-offloading-1-39784eb03258](model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/README.md) |
| nemotron-super-49b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 12/27 | 144 | [2026-11-16T20:10:01.097584+00:00 · offload-model-offloading-1-f8f3b4e3e15b](model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1/README.md) |
| nemotron-super-49b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 12/27 | 144 | [2026-11-09T18:48:09.860085+00:00 · offload-model-offloading-1-f8f3b4e3e15b](model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/README.md) |
| phi4-reasoning-plus | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.574 | [2026-11-16T13:32:13.817510+00:00 · offload-model-offloading-1-daebf80475d1](model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1/README.md) |
| phi4-reasoning-plus | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.584 | [2026-11-10T01:40:22.002998+00:00 · offload-model-offloading-1-daebf80475d1](model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/README.md) |
| phi4-reasoning-plus | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 0.488 | [2026-11-16T13:32:13.817510+00:00 · offload-model-offloading-1-dbb471ed01d8](model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1/README.md) |
| phi4-reasoning-plus | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 0.494 | [2026-11-10T01:40:22.002998+00:00 · offload-model-offloading-1-dbb471ed01d8](model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/README.md) |
| phi4-reasoning-plus | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 0.404 | [2026-11-16T13:32:13.817510+00:00 · offload-model-offloading-1-7f239688f788](model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1/README.md) |
| phi4-reasoning-plus | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 0.396 | [2026-11-10T01:40:22.002998+00:00 · offload-model-offloading-1-7f239688f788](model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/README.md) |
| qwen35-122b-moe | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 1.1 | [2026-12-05T06:39:37.233351+00:00 · offload-model-offloading-1-2ca5ded77df1](model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/README.md) |
| qwen35-122b-moe | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 23.5 | [2026-12-05T06:39:37.233351+00:00 · offload-model-offloading-1-02b8e8db0a72](model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/README.md) |
| qwen35-122b-moe | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 23.5 | [2026-12-05T06:39:37.233351+00:00 · offload-model-offloading-1-d1e240148b2f](model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/README.md) |
| qwen35-35b-moe | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.573 | [2026-11-15T18:00:32.957722+00:00 · offload-model-offloading-1-3440c611be06](model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1/README.md) |
| qwen35-35b-moe | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.581 | [2026-11-10T09:45:56.493890+00:00 · offload-model-offloading-1-3440c611be06](model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/README.md) |
| qwen35-35b-moe | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 7.65 | [2026-11-15T18:00:32.957722+00:00 · offload-model-offloading-1-dccf5345b081](model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1/README.md) |
| qwen35-35b-moe | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 7.08 | [2026-11-10T09:45:56.493890+00:00 · offload-model-offloading-1-dccf5345b081](model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/README.md) |
| qwen35-35b-moe | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 12 | [2026-11-15T18:00:32.957722+00:00 · offload-model-offloading-1-11dcd9c81ae3](model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1/README.md) |
| qwen35-35b-moe | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 11.3 | [2026-11-10T09:45:56.493890+00:00 · offload-model-offloading-1-11dcd9c81ae3](model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/README.md) |
| qwen38-27b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 24.3 | [2026-11-15T22:24:22.141203+00:00 · offload-model-offloading-1-a9c9aeebbc4d](model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1/README.md) |
| qwen38-27b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 23.7 | [2026-11-09T14:52:55.092230+00:00 · offload-model-offloading-1-a9c9aeebbc4d](model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/README.md) |
| qwen38-27b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 7.46 | [2026-11-15T22:24:22.141203+00:00 · offload-model-offloading-1-fac3127225ae](model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1/README.md) |
| qwen38-27b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 7.27 | [2026-11-09T14:52:55.092230+00:00 · offload-model-offloading-1-fac3127225ae](model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/README.md) |
| qwen38-27b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 17.2 | [2026-11-15T22:24:22.141203+00:00 · offload-model-offloading-1-e1feb0ce918f](model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1/README.md) |
| qwen38-27b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 16.6 | [2026-11-09T14:52:55.092230+00:00 · offload-model-offloading-1-e1feb0ce918f](model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/README.md) |
| qwen4-35b-moe | KoboldCpp | category-smoke | failed | not recorded | not recorded | unscored | not recorded | [2026-12-04T17:39:15.830608+00:00 · offload-model-offloading-1-d9cdcd4bc318](model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/README.md) |
| qwen4-35b-moe | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 12/27 | 1.26 | [2026-12-04T17:39:15.830608+00:00 · offload-model-offloading-1-13f18504a3fa](model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/README.md) |
| qwen4-35b-moe | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.17 | [2026-12-04T17:39:15.830608+00:00 · offload-model-offloading-1-f8423907224f](model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/README.md) |

</details>

[Run settings and experiment details](index/recommended/raider-windows/model-offloading.md).

<a id="runs-raider-windows-summarization"></a>

##### summarization

<details><summary>Show all 27 published jobs</summary>

| Model | Harness | Mode | Status | Workload | Completed | Task quality | First text (median s) | Publication / job |
|---|---|---|---|---|---|---|---|---|
| gemma4-31b | LM Studio | evaluate | failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | [2026-12-10T15:47:14.714515+00:00 · summarization-summarization-1-f7c3caf1531d](summarization/campaign-20261210T154714Z-ddce9b39-summarization-summarization-1/README.md) |
| gemma4-31b | LM Studio | evaluate | failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | [2026-12-06T21:07:01.878212+00:00 · summarization-summarization-1-f7c3caf1531d](summarization/campaign-20261206T210701Z-d8fd577f-summarization-summarization-1/README.md) |
| gemma4-31b | Ollama | evaluate | failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | [2026-12-02T04:07:47.388328+00:00 · summarization-summarization-1-ee57b8111787](summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/README.md) |
| gemma4-31b-json | LM Studio | evaluate | succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 0.292 | [2026-12-10T15:47:14.714515+00:00 · summarization-summarization-1-51601c66c246](summarization/campaign-20261210T154714Z-ddce9b39-summarization-summarization-1/README.md) |
| gemma4-31b-json | LM Studio | evaluate | succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 0.344 | [2026-12-06T21:07:01.878212+00:00 · summarization-summarization-1-51601c66c246](summarization/campaign-20261206T210701Z-d8fd577f-summarization-summarization-1/README.md) |
| gemma4-31b-json | Ollama | evaluate | succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 0.208 | [2026-12-02T04:07:47.388328+00:00 · summarization-summarization-1-61f3f2e16b4a](summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/README.md) |
| llama3.1-8b | LM Studio | evaluate | failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | [2026-12-10T15:49:59.717545+00:00 · summarization-summarization-1-98071d66a0fb](summarization/campaign-20261210T154959Z-515e9d85-summarization-summarization-1/README.md) |
| llama3.1-8b | LM Studio | evaluate | failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 0/4 proxy passes, 4 awaiting human review | 0.0249 | [2026-12-06T21:11:08.347985+00:00 · summarization-summarization-1-98071d66a0fb](summarization/campaign-20261206T211108Z-472651a2-summarization-summarization-1/README.md) |
| llama3.1-8b | Ollama | evaluate | failed (3 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | [2026-12-03T03:58:09.771320+00:00 · summarization-summarization-1-972697305412](summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) |
| llama3.1-8b-json | LM Studio | evaluate | succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.0194 | [2026-12-10T15:49:59.717545+00:00 · summarization-summarization-1-b29f0973e5a4](summarization/campaign-20261210T154959Z-515e9d85-summarization-summarization-1/README.md) |
| llama3.1-8b-json | LM Studio | evaluate | succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 0.0231 | [2026-12-06T21:11:08.347985+00:00 · summarization-summarization-1-b29f0973e5a4](summarization/campaign-20261206T211108Z-472651a2-summarization-summarization-1/README.md) |
| llama3.1-8b-json | Ollama | evaluate | succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.0331 | [2026-12-03T03:58:09.771320+00:00 · summarization-summarization-1-0b82b3de2b62](summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) |
| muse-glimmer-30b | LM Studio | evaluate | failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 1/4 proxy passes, 4 awaiting human review | 15.9 | [2026-12-10T17:22:30.853822+00:00 · summarization-summarization-1-986559521b76](summarization/campaign-20261210T172230Z-98edbf19-summarization-summarization-1/README.md) |
| muse-glimmer-30b | LM Studio | evaluate | failed | 4 tasks × 3 measured attempts | 9/12 | 0/4 proxy passes, 4 awaiting human review | 18.6 | [2026-12-06T21:25:43.448733+00:00 · summarization-summarization-1-986559521b76](summarization/campaign-20261206T212543Z-00c6af3b-summarization-summarization-1/README.md) |
| muse-glimmer-30b | Ollama | evaluate | succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 5.49 | [2026-12-02T04:07:47.388328+00:00 · summarization-summarization-1-08b7edcefd94](summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/README.md) |
| nemotron-3.5-lightning-latest | LM Studio | evaluate | succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.05 | [2026-12-10T15:52:55.728782+00:00 · summarization-summarization-1-5847d26eb495](summarization/campaign-20261210T155255Z-3d94135c-summarization-summarization-1/README.md) |
| nemotron-3.5-lightning-latest | LM Studio | evaluate | succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 0.0489 | [2026-12-06T21:12:39.002704+00:00 · summarization-summarization-1-5847d26eb495](summarization/campaign-20261206T211239Z-5aa66d5d-summarization-summarization-1/README.md) |
| nemotron-3.5-lightning-latest | Ollama | evaluate | succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.0692 | [2026-12-03T03:58:09.771320+00:00 · summarization-summarization-1-600260516dde](summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) |
| nemotron-3.5-lightning-latest-json | LM Studio | evaluate | succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.0429 | [2026-12-10T15:52:55.728782+00:00 · summarization-summarization-1-76c30705f102](summarization/campaign-20261210T155255Z-3d94135c-summarization-summarization-1/README.md) |
| nemotron-3.5-lightning-latest-json | LM Studio | evaluate | succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 0.0473 | [2026-12-06T21:12:39.002704+00:00 · summarization-summarization-1-76c30705f102](summarization/campaign-20261206T211239Z-5aa66d5d-summarization-summarization-1/README.md) |
| nemotron-3.5-lightning-latest-json | Ollama | evaluate | succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.0647 | [2026-12-03T03:58:09.771320+00:00 · summarization-summarization-1-eef0412959bd](summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) |
| nemotron3-33b | LM Studio | evaluate | failed (3 failed warmups) | 4 tasks × 3 measured attempts | 3/12 | 0/4 proxy passes, 4 awaiting human review | 0.653 | [2026-12-10T16:34:17.744665+00:00 · summarization-summarization-1-36db5cee16b5](summarization/campaign-20261210T163417Z-51df458c-summarization-summarization-1/README.md) |
| nemotron3-33b | LM Studio | evaluate | failed (3 failed warmups) | 4 tasks × 3 measured attempts | 3/12 | 0/4 proxy passes, 4 awaiting human review | 0.0981 | [2026-12-06T21:15:56.972364+00:00 · summarization-summarization-1-36db5cee16b5](summarization/campaign-20261206T211556Z-289ef8c4-summarization-summarization-1/README.md) |
| nemotron3-33b | Ollama | evaluate | succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.0876 | [2026-12-03T03:58:09.771320+00:00 · summarization-summarization-1-bc8cee0da84b](summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) |
| nemotron3-33b-json | LM Studio | evaluate | succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.682 | [2026-12-10T16:34:17.744665+00:00 · summarization-summarization-1-197bc71f6d1e](summarization/campaign-20261210T163417Z-51df458c-summarization-summarization-1/README.md) |
| nemotron3-33b-json | LM Studio | evaluate | succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.115 | [2026-12-06T21:15:56.972364+00:00 · summarization-summarization-1-197bc71f6d1e](summarization/campaign-20261206T211556Z-289ef8c4-summarization-summarization-1/README.md) |
| nemotron3-33b-json | Ollama | evaluate | succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.0813 | [2026-12-03T03:58:09.771320+00:00 · summarization-summarization-1-c4e0892e297b](summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) |

</details>

[Run settings and experiment details](index/recommended/raider-windows/summarization.md).

<a id="runs-raider-windows-transcription"></a>

##### transcription

<details><summary>Show all 5 published jobs</summary>

| Model | Harness | Mode | Status | Workload | Completed | Task quality | First text (median s) | Publication / job |
|---|---|---|---|---|---|---|---|---|
| gemma4-e4b | ollama-api-audio | transcribe | succeeded | 9 tasks × 3 measured attempts | 27/27 | WER 6.61% (15/227 words), 9/9 clips scored, RTF 0.040 | not recorded | [2026-12-03T10:41:13.668796+00:00 · transcription-transcription-1-801cc6ae0a7a](transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/README.md) |
| granite-speech-5.0-2b-q8_0 | ollama-audio-cli | transcribe | succeeded | 9 tasks × 3 measured attempts | 27/27 | WER 5.73% (13/227 words), 9/9 clips scored, RTF 0.055 | not recorded | [2026-12-02T20:45:12.177427+00:00 · transcription-transcription-1-74350ec7a244](transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/README.md) |
| lfm3-audio-2b | ollama-api-audio | transcribe | succeeded | 9 tasks × 3 measured attempts | 27/27 | WER 33.48% (76/227 words), 9/9 clips scored, RTF 0.033 | not recorded | [2026-12-03T10:41:13.668796+00:00 · transcription-transcription-1-1f3fa72fecd8](transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/README.md) |
| whisper-large-v3-float16 | openai-whisper | transcribe | succeeded | 9 tasks × 3 measured attempts | 27/27 | WER 4.41% (10/227 words), 9/9 clips scored, RTF 1.054 | not recorded | [2026-12-02T20:45:12.177427+00:00 · transcription-transcription-1-ed72236227f8](transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/README.md) |
| whisper-large-v3-turbo-float16 | openai-whisper | transcribe | succeeded | 9 tasks × 3 measured attempts | 27/27 | WER 5.29% (12/227 words), 9/9 clips scored, RTF 0.632 | not recorded | [2026-12-03T10:41:13.668796+00:00 · transcription-transcription-1-47804539b139](transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/README.md) |

</details>

[Run settings and experiment details](index/recommended/raider-windows/transcription.md).

<a id="runs-raider-windows-visual-analysis"></a>

##### visual-analysis

<details><summary>Show all 18 published jobs</summary>

| Model | Harness | Mode | Status | Workload | Completed | Task quality | First text (median s) | Publication / job |
|---|---|---|---|---|---|---|---|---|
| gemma3-12b | LM Studio | evaluate | succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.135 | [2026-12-10T18:12:44.674861+00:00 · visualanalysis-visual-analysis-1-bb6fc5fed624](visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/README.md) |
| gemma3-12b | LM Studio | evaluate | succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.149 | [2026-12-06T21:40:31.988641+00:00 · visualanalysis-visual-analysis-1-bb6fc5fed624](visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/README.md) |
| gemma3-12b | Ollama | evaluate | succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.144 | [2026-12-03T10:19:08.547429+00:00 · visualanalysis-visual-analysis-1-6ae833efba7f](visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/README.md) |
| gemma3-12b-json | LM Studio | evaluate | succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.164 | [2026-12-10T18:12:44.674861+00:00 · visualanalysis-visual-analysis-1-78d5726b40ce](visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/README.md) |
| gemma3-12b-json | LM Studio | evaluate | succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.191 | [2026-12-06T21:40:31.988641+00:00 · visualanalysis-visual-analysis-1-78d5726b40ce](visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/README.md) |
| gemma3-12b-json | Ollama | evaluate | succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.155 | [2026-12-03T10:20:06.514845+00:00 · visualanalysis-visual-analysis-1-2ab761c79ff7](visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/README.md) |
| gemma4-31b | LM Studio | evaluate | succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.177 | [2026-12-10T18:14:33.502878+00:00 · visualanalysis-visual-analysis-1-f7c3caf1531d](visual-analysis/campaign-20261210T181433Z-76f6865f-visualanalysis-visual-analysis-1/README.md) |
| gemma4-31b | LM Studio | evaluate | succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.226 | [2026-12-06T21:42:27.678745+00:00 · visualanalysis-visual-analysis-1-f7c3caf1531d](visual-analysis/campaign-20261206T214227Z-f8c021be-visualanalysis-visual-analysis-1/README.md) |
| gemma4-31b | Ollama | evaluate | succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.181 | [2026-12-02T03:53:32.567934+00:00 · visualanalysis-visual-analysis-1-ee57b8111787](visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/README.md) |
| granite3.2-vision-2b | LM Studio | evaluate | succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 80.00% | 0.0233 | [2026-12-10T18:13:35.571352+00:00 · visualanalysis-visual-analysis-1-fb8bfa234b16](visual-analysis/campaign-20261210T181335Z-61216fa3-visualanalysis-visual-analysis-1/README.md) |
| granite3.2-vision-2b | LM Studio | evaluate | succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 80.00% | 0.0331 | [2026-12-06T21:41:27.022788+00:00 · visualanalysis-visual-analysis-1-fb8bfa234b16](visual-analysis/campaign-20261206T214127Z-afd8fbf2-visualanalysis-visual-analysis-1/README.md) |
| granite3.2-vision-2b | Ollama | evaluate | succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 80.00% | 0.0485 | [2026-12-03T10:19:08.547429+00:00 · visualanalysis-visual-analysis-1-bd0ad458daec](visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/README.md) |
| muse-glimmer-30b | LM Studio | evaluate | succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 60.00% on 5 tasks, valid format 60.00% | 5.49 | [2026-12-10T18:17:30.872907+00:00 · visualanalysis-visual-analysis-1-986559521b76](visual-analysis/campaign-20261210T181730Z-1e49ad16-visualanalysis-visual-analysis-1/README.md) |
| muse-glimmer-30b | LM Studio | evaluate | succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 7.83 | [2026-12-06T21:48:43.483614+00:00 · visualanalysis-visual-analysis-1-986559521b76](visual-analysis/campaign-20261206T214843Z-0827cc34-visualanalysis-visual-analysis-1/README.md) |
| muse-glimmer-30b | Ollama | evaluate | succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 3.13 | [2026-12-02T03:53:32.567934+00:00 · visualanalysis-visual-analysis-1-08b7edcefd94](visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/README.md) |
| nemotron3-33b | LM Studio | evaluate | succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 0.107 | [2026-12-10T18:15:52.929493+00:00 · visualanalysis-visual-analysis-1-36db5cee16b5](visual-analysis/campaign-20261210T181552Z-741584bb-visualanalysis-visual-analysis-1/README.md) |
| nemotron3-33b | LM Studio | evaluate | succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 0.135 | [2026-12-06T21:47:02.194874+00:00 · visualanalysis-visual-analysis-1-36db5cee16b5](visual-analysis/campaign-20261206T214702Z-c9987d16-visualanalysis-visual-analysis-1/README.md) |
| nemotron3-33b | Ollama | evaluate | succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.108 | [2026-12-03T03:57:04.954349+00:00 · visualanalysis-visual-analysis-1-bc8cee0da84b](visual-analysis/campaign-20261203T035704Z-e2784aeb-visualanalysis-visual-analysis-1/README.md) |

</details>

[Run settings and experiment details](index/recommended/raider-windows/visual-analysis.md).

<a id="runs-raider-wsl"></a>

#### raider-wsl

93 published jobs · windows-11-wsl2-ubuntu-26.04 · NVIDIA GeForce RTX 5090 Laptop GPU (24 GiB)

<a id="runs-raider-wsl-decision-models"></a>

##### decision-models

<details><summary>Show all 22 published jobs</summary>

| Model | Harness | Mode | Status | Workload | Completed | Checks passed | Wall time (median s) | Publication / job |
|---|---|---|---|---|---|---|---|---|
| llm-eval-clef-flash:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0453 | [2026-11-24T22:46:34.923711+00:00 · routing-decision-models-1-0701e943af0c](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md) |
| llm-eval-clef-flash:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0554 | [2026-11-24T22:41:17.740366+00:00 · routing-decision-models-1-0701e943af0c](decision-models/campaign-20261124T224117Z-ce08f5a6-routing-decision-models-1/README.md) |
| llm-eval-clef:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.441 | [2026-11-24T22:46:34.923711+00:00 · routing-decision-models-1-cff82f501cf5](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md) |
| llm-eval-clef:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.534 | [2026-11-24T22:41:17.740366+00:00 · routing-decision-models-1-cff82f501cf5](decision-models/campaign-20261124T224117Z-ce08f5a6-routing-decision-models-1/README.md) |
| llm-eval-d1-omni:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0131 | [2026-11-24T22:46:34.923711+00:00 · routing-decision-models-1-473146c3e729](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md) |
| llm-eval-d1-omni:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0379 | [2026-11-24T22:41:17.740366+00:00 · routing-decision-models-1-473146c3e729](decision-models/campaign-20261124T224117Z-ce08f5a6-routing-decision-models-1/README.md) |
| llm-eval-d1:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0119 | [2026-11-24T22:46:34.923711+00:00 · routing-decision-models-1-b72471bb152f](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md) |
| llm-eval-d1:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0177 | [2026-11-24T22:41:17.740366+00:00 · routing-decision-models-1-b72471bb152f](decision-models/campaign-20261124T224117Z-ce08f5a6-routing-decision-models-1/README.md) |
| llm-eval-laya:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0179 | [2026-11-24T22:46:34.923711+00:00 · routing-decision-models-1-8f34219dcce9](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md) |
| llm-eval-laya:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0141 | [2026-11-24T22:41:17.740366+00:00 · routing-decision-models-1-8f34219dcce9](decision-models/campaign-20261124T224117Z-ce08f5a6-routing-decision-models-1/README.md) |
| llm-eval-nimble-v3:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0442 | [2026-11-24T22:46:34.923711+00:00 · routing-decision-models-1-2cfe79fef460](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md) |
| llm-eval-nimble-v3:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.055 | [2026-11-24T22:41:17.740366+00:00 · routing-decision-models-1-2cfe79fef460](decision-models/campaign-20261124T224117Z-ce08f5a6-routing-decision-models-1/README.md) |
| llm-eval-nimble:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0514 | [2026-11-24T22:46:34.923711+00:00 · routing-decision-models-1-ac901abb4fcd](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md) |
| llm-eval-nimble:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0519 | [2026-11-24T22:41:17.740366+00:00 · routing-decision-models-1-ac901abb4fcd](decision-models/campaign-20261124T224117Z-ce08f5a6-routing-decision-models-1/README.md) |
| llm-eval-nimble:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0526 | [2026-11-18T05:10:19.056084+00:00 · routing-llm-routing-1-ac901abb4fcd](llm-routing/campaign-20261118T051019Z-d72bad77-routing-llm-routing-1/README.md) |
| llm-eval-pplx-decider:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.104 | [2026-11-24T22:46:34.923711+00:00 · routing-decision-models-1-efcc2160debc](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md) |
| llm-eval-pplx-decider:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.103 | [2026-11-24T22:41:17.740366+00:00 · routing-decision-models-1-efcc2160debc](decision-models/campaign-20261124T224117Z-ce08f5a6-routing-decision-models-1/README.md) |
| llm-eval-tev1-0.8b:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.017 | [2026-11-24T22:46:34.923711+00:00 · routing-decision-models-1-49a41a2986fd](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md) |
| llm-eval-tev1-0.8b:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0147 | [2026-11-24T22:41:17.740366+00:00 · routing-decision-models-1-49a41a2986fd](decision-models/campaign-20261124T224117Z-ce08f5a6-routing-decision-models-1/README.md) |
| llm-eval-tev1:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0311 | [2026-11-24T22:46:34.923711+00:00 · routing-decision-models-1-c6e41214da48](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md) |
| llm-eval-tev1:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0265 | [2026-11-24T22:41:17.740366+00:00 · routing-decision-models-1-c6e41214da48](decision-models/campaign-20261124T224117Z-ce08f5a6-routing-decision-models-1/README.md) |
| llm-eval-tev1:locked | Ollama | decision | succeeded | 2 tasks × 3 measured attempts | 6/6 | 6/6 | 0.0249 | [2026-11-18T05:10:19.056084+00:00 · routing-llm-routing-1-c6e41214da48](llm-routing/campaign-20261118T051019Z-d72bad77-routing-llm-routing-1/README.md) |

</details>

[Run settings and experiment details](index/recommended/raider-wsl/decision-models.md).

<a id="runs-raider-wsl-hardware-fit"></a>

##### hardware-fit

<details><summary>Show all 13 published jobs</summary>

| Model | Harness | Mode | Status | Workload | Completed | Checks passed | First text (median s) | Input / configured context (tokens) | Placement evidence | Publication / job |
|---|---|---|---|---|---|---|---|---|---|---|
| inkling2-mini-26b-iq4_nl | KoboldCpp | measured | succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 6.48 | 15–44 / 8192 | 49 of 49 layers reported on GPU | [2026-11-24T22:52:10.518917+00:00 · fit-hardware-fit-1-681665f3272a](hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/README.md) |
| inkling2-mini-26b-iq4_nl | LM Studio | measured | succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 1.72 | 27–56 / 8192 | fit inferred from device memory, layer count unknown | [2026-11-24T23:22:44.997235+00:00 · fit-hardware-fit-1-971aedbccee6](hardware-fit/campaign-20261124T232244Z-86c68e03-fit-hardware-fit-1/README.md) |
| inkling2-mini-26b-iq4_nl | Ollama | measured | failed (9 failed warmups) | 9 tasks × 3 measured attempts | 0/27 | 0/27 | not recorded | not recorded / 8192 | failed before any request completed | [2026-11-24T23:08:11.066043+00:00 · fit-hardware-fit-1-9aa57a544a52](hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/README.md) |
| measured-models-gguf | projection | projection | succeeded | capacity estimates | no model call | unscored | not recorded | not recorded / not recorded | capacity estimate | [2026-11-23T06:01:20.669483+00:00 · fit-hardware-fit-1-350a43aad20a](hardware-fit/campaign-20261123T060120Z-252fece8-fit-hardware-fit-1/README.md) |
| measured-models-gguf-as-found | projection | projection | succeeded | capacity estimates | no model call | unscored | not recorded | not recorded / not recorded | capacity estimate | [2026-11-23T06:01:20.669483+00:00 · fit-hardware-fit-1-f008c633e429](hardware-fit/campaign-20261123T060120Z-252fece8-fit-hardware-fit-1/README.md) |
| muse-glimmer-30b-kquant-17gb-q4_k_m | KoboldCpp | measured | succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.524 | 22–45 / 8192 | 53 of 53 layers reported on GPU | [2026-11-24T22:52:10.518917+00:00 · fit-hardware-fit-1-2672aee4239f](hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/README.md) |
| muse-glimmer-30b-kquant-17gb-q4_k_m | LM Studio | measured | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 4.13 | 68–91 / 8192 | fit inferred from device memory, layer count unknown | [2026-11-24T23:22:44.997235+00:00 · fit-hardware-fit-1-54cda96c277e](hardware-fit/campaign-20261124T232244Z-86c68e03-fit-hardware-fit-1/README.md) |
| muse-glimmer-30b-kquant-17gb-q4_k_m | Ollama | measured | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 4.05 | 68–91 / 8192 | 53 of 53 layers reported on GPU | [2026-11-24T23:08:11.066043+00:00 · fit-hardware-fit-1-82d35f1d737c](hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/README.md) |
| qwen38-27b-ud-q4_k_xl | KoboldCpp | measured | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 2.96 | 23–45 / 8192 | 66 of 66 layers reported on GPU | [2026-11-24T22:52:10.518917+00:00 · fit-hardware-fit-1-1479e5e031a5](hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/README.md) |
| qwen38-27b-ud-q4_k_xl | KoboldCpp | measured | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 2.78 | 23–45 / 8192 | 66 of 66 layers reported on GPU | [2026-11-23T06:04:54.502356+00:00 · fit-hardware-fit-1-1479e5e031a5](hardware-fit/campaign-20261123T060454Z-d3e0de27-fit-hardware-fit-1/README.md) |
| qwen38-27b-ud-q4_k_xl | LM Studio | measured | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.886 | 66–88 / 8192 | fit inferred from device memory, layer count unknown | [2026-11-23T12:06:32.733902+00:00 · fit-hardware-fit-1-4b1c74ff0cbf](hardware-fit/campaign-20261123T120632Z-53d7833d-fit-hardware-fit-1/README.md) |
| qwen38-27b-ud-q4_k_xl | Ollama | measured | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 1.87 | 66–88 / 8192 | 66 of 66 layers reported on GPU | [2026-11-24T23:08:11.066043+00:00 · fit-hardware-fit-1-aca7cd52ca80](hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/README.md) |
| qwen38-27b-ud-q4_k_xl | Ollama | measured | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 1.88 | 66–88 / 8192 | 66 of 66 layers reported on GPU | [2026-11-23T12:06:32.733902+00:00 · fit-hardware-fit-1-aca7cd52ca80](hardware-fit/campaign-20261123T120632Z-53d7833d-fit-hardware-fit-1/README.md) |

</details>

[Run settings and experiment details](index/recommended/raider-wsl/hardware-fit.md).

<a id="runs-raider-wsl-legal-models"></a>

##### legal-models

<details><summary>Show all 4 published jobs</summary>

| Model | Harness | Mode | Status | Workload | Completed | Checks passed | First text (median s) | Publication / job |
|---|---|---|---|---|---|---|---|---|
| fixture | fixture | retrieval · fixture | succeeded | 16 fictional matters | not recorded | 39/56 | not recorded | [2026-11-18T06:48:54.008458+00:00 · retrieval-legal-benchmark-1-5aef2f285d5d](legal-benchmark/campaign-20261118T064854Z-6746b621-retrieval-legal-benchmark-1/README.md) |
| llm-eval-kimi-linear-48b:locked | Ollama | score · score-only | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-11-18T07:17:04.491102+00:00 · score-legal-benchmark-1-ff60ca399ae0](legal-benchmark/campaign-20261118T071704Z-9ee36cc3-score-legal-benchmark-1/README.md) |
| llm-eval-kimi-linear-48b:locked | Ollama | generation · measured | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-11-18T06:48:54.008458+00:00 · generation-legal-benchmark-1-727308bd9fb4](legal-benchmark/campaign-20261118T064854Z-6746b621-generation-legal-benchmark-1/README.md) |
| llm-eval-kimi-linear-48b:locked | Ollama | workflow · measured | succeeded | 16 fictional matters | not recorded | 0/32 | not recorded | [2026-11-18T06:48:54.008458+00:00 · workflow-legal-benchmark-1-00efc50ea670](legal-benchmark/campaign-20261118T064854Z-6746b621-workflow-legal-benchmark-1/README.md) |

</details>

[Run settings and experiment details](index/recommended/raider-wsl/legal-models.md).

<a id="runs-raider-wsl-model-offloading"></a>

##### model-offloading

<details><summary>Show all 54 published jobs</summary>

| Model | Harness | Mode | Status | Workload | Completed | Checks passed | First text (median s) | Publication / job |
|---|---|---|---|---|---|---|---|---|
| deepseek-r1-32b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 87 | [2026-11-17T08:03:18.282801+00:00 · offload-model-offloading-1-be7755f6bfa6](model-offloading/campaign-20261117T080318Z-29021cec-offload-model-offloading-1/README.md) |
| deepseek-r1-32b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 95.6 | [2026-11-22T03:52:37.115669+00:00 · offload-model-offloading-1-10419522d3de](model-offloading/campaign-20261122T035237Z-c1de26ec-offload-model-offloading-1/README.md) |
| deepseek-r1-32b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 82.7 | [2026-11-17T08:03:18.282801+00:00 · offload-model-offloading-1-09645320a4dd](model-offloading/campaign-20261117T080318Z-29021cec-offload-model-offloading-1/README.md) |
| deepseek-r1-70b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 133 | [2026-11-17T22:09:44.960621+00:00 · offload-model-offloading-1-4f5a36938fca](model-offloading/campaign-20261117T220944Z-fb65881a-offload-model-offloading-1/README.md) |
| deepseek-r1-70b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 150 | [2026-11-22T10:10:18.265305+00:00 · offload-model-offloading-1-9eda56ea4102](model-offloading/campaign-20261122T101018Z-e2ea6a6f-offload-model-offloading-1/README.md) |
| deepseek-r1-70b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 148 | [2026-11-17T22:09:44.960621+00:00 · offload-model-offloading-1-2321c8a27cbf](model-offloading/campaign-20261117T220944Z-fb65881a-offload-model-offloading-1/README.md) |
| gemma3-27b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.524 | [2026-11-17T07:37:53.627878+00:00 · offload-model-offloading-1-3c527ba7186d](model-offloading/campaign-20261117T073753Z-bee9d8ce-offload-model-offloading-1/README.md) |
| gemma3-27b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.746 | [2026-11-22T00:48:54.495143+00:00 · offload-model-offloading-1-097e8d2fdfb9](model-offloading/campaign-20261122T004854Z-df06d9cb-offload-model-offloading-1/README.md) |
| gemma3-27b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.604 | [2026-11-17T07:37:53.627878+00:00 · offload-model-offloading-1-192aa0635cfc](model-offloading/campaign-20261117T073753Z-bee9d8ce-offload-model-offloading-1/README.md) |
| gemma4-26b-moe | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 0.523 | [2026-11-18T05:04:51.044818+00:00 · offload-model-offloading-1-44b1e0ca0edb](model-offloading/campaign-20261118T050451Z-60d1fe39-offload-model-offloading-1/README.md) |
| gemma4-26b-moe | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 14.2 | [2026-11-22T14:37:02.810790+00:00 · offload-model-offloading-1-d6bed139f905](model-offloading/campaign-20261122T143702Z-f61498fb-offload-model-offloading-1/README.md) |
| gemma4-26b-moe | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 12.5 | [2026-11-23T10:47:21.531863+00:00 · offload-model-offloading-1-a5de5a44d6b9](model-offloading/campaign-20261123T104721Z-e2a3aa26-offload-model-offloading-1/README.md) |
| gemma4-26b-moe | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 12.5 | [2026-11-18T12:06:58.177136+00:00 · offload-model-offloading-1-a5de5a44d6b9](model-offloading/campaign-20261118T120658Z-2f4fa5af-offload-model-offloading-1/README.md) |
| gemma4-26b-moe | Ollama | category-smoke | failed | not recorded | not recorded | unscored | not recorded | [2026-11-18T05:04:51.044818+00:00 · offload-model-offloading-1-a5de5a44d6b9](model-offloading/campaign-20261118T050451Z-60d1fe39-offload-model-offloading-1/README.md) |
| gemma4-31b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 0.524 | [2026-11-17T05:29:08.767878+00:00 · offload-model-offloading-1-9729952f4b4b](model-offloading/campaign-20261117T052908Z-16a250ab-offload-model-offloading-1/README.md) |
| gemma4-31b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 52.6 | [2026-11-22T03:01:32.201045+00:00 · offload-model-offloading-1-3f1d0d5d9170](model-offloading/campaign-20261122T030132Z-4cfa054c-offload-model-offloading-1/README.md) |
| gemma4-31b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 50.3 | [2026-11-17T05:29:08.767878+00:00 · offload-model-offloading-1-3a3ebc52dbf6](model-offloading/campaign-20261117T052908Z-16a250ab-offload-model-offloading-1/README.md) |
| kimi-dev-72b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 0.626 | [2026-11-18T01:48:08.266672+00:00 · offload-model-offloading-1-2357915b8f64](model-offloading/campaign-20261118T014808Z-cc8eec8c-offload-model-offloading-1/README.md) |
| kimi-dev-72b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 0.577 | [2026-11-22T12:48:04.925010+00:00 · offload-model-offloading-1-e5b59b4414ba](model-offloading/campaign-20261122T124804Z-80069b0a-offload-model-offloading-1/README.md) |
| kimi-dev-72b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 0.473 | [2026-11-18T09:18:47.453461+00:00 · offload-model-offloading-1-83cefbf471c1](model-offloading/campaign-20261118T091847Z-e5ed63b4-offload-model-offloading-1/README.md) |
| kimi-dev-72b | Ollama | category-smoke | failed (1 failed warmup) | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 0.474 | [2026-11-18T01:48:08.266672+00:00 · offload-model-offloading-1-83cefbf471c1](model-offloading/campaign-20261118T014808Z-cc8eec8c-offload-model-offloading-1/README.md) |
| kimi-linear-48b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.524 | [2026-11-17T04:38:57.176908+00:00 · offload-model-offloading-1-0663edde83e7](model-offloading/campaign-20261117T043857Z-d2cbbd81-offload-model-offloading-1/README.md) |
| kimi-linear-48b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.0948 | [2026-11-22T00:17:56.525316+00:00 · offload-model-offloading-1-271b4a18bdab](model-offloading/campaign-20261122T001756Z-e1adff6b-offload-model-offloading-1/README.md) |
| kimi-linear-48b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.0915 | [2026-11-17T04:38:57.176908+00:00 · offload-model-offloading-1-1ae17d24547e](model-offloading/campaign-20261117T043857Z-d2cbbd81-offload-model-offloading-1/README.md) |
| laguna-xs21 | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 0.531 | [2026-11-17T06:17:20.323277+00:00 · offload-model-offloading-1-29fef6a4c03e](model-offloading/campaign-20261117T061720Z-22ef705a-offload-model-offloading-1/README.md) |
| laguna-xs21 | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 15.4 | [2026-11-22T08:09:15.198976+00:00 · offload-model-offloading-1-763cbda33c3c](model-offloading/campaign-20261122T080915Z-a8f825b0-offload-model-offloading-1/README.md) |
| laguna-xs21 | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 15 | [2026-11-17T06:17:20.323277+00:00 · offload-model-offloading-1-e08cf58f281b](model-offloading/campaign-20261117T061720Z-22ef705a-offload-model-offloading-1/README.md) |
| llama3-70b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.566 | [2026-11-17T21:37:17.798254+00:00 · offload-model-offloading-1-cf340a409611](model-offloading/campaign-20261117T213717Z-0797f5e5-offload-model-offloading-1/README.md) |
| llama3-70b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.446 | [2026-11-22T09:47:09.688631+00:00 · offload-model-offloading-1-d4a0e8e8470a](model-offloading/campaign-20261122T094709Z-cbbdfa68-offload-model-offloading-1/README.md) |
| llama3-70b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.383 | [2026-11-17T21:37:17.798254+00:00 · offload-model-offloading-1-a40c31013f27](model-offloading/campaign-20261117T213717Z-0797f5e5-offload-model-offloading-1/README.md) |
| llama31-70b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 12/27 | 0.566 | [2026-11-17T20:27:20.288013+00:00 · offload-model-offloading-1-1466120223c6](model-offloading/campaign-20261117T202720Z-89dcd579-offload-model-offloading-1/README.md) |
| llama31-70b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 0.888 | [2026-11-22T09:24:00.424942+00:00 · offload-model-offloading-1-10e3fa786966](model-offloading/campaign-20261122T092400Z-30894afc-offload-model-offloading-1/README.md) |
| llama31-70b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 0.767 | [2026-11-17T20:27:20.288013+00:00 · offload-model-offloading-1-52df5e5eccae](model-offloading/campaign-20261117T202720Z-89dcd579-offload-model-offloading-1/README.md) |
| llama33-70b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.565 | [2026-11-17T21:03:08.664966+00:00 · offload-model-offloading-1-10b30d53fd20](model-offloading/campaign-20261117T210308Z-f839a69f-offload-model-offloading-1/README.md) |
| llama33-70b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.447 | [2026-11-22T09:00:27.097149+00:00 · offload-model-offloading-1-c705435db276](model-offloading/campaign-20261122T090027Z-2fbb4fe0-offload-model-offloading-1/README.md) |
| llama33-70b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.386 | [2026-11-17T21:03:08.664966+00:00 · offload-model-offloading-1-bd49a015ccb1](model-offloading/campaign-20261117T210308Z-f839a69f-offload-model-offloading-1/README.md) |
| mistral-small31 | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 0.544 | [2026-11-17T19:50:01.642107+00:00 · offload-model-offloading-1-4fdd4a317ab7](model-offloading/campaign-20261117T195001Z-d94a644a-offload-model-offloading-1/README.md) |
| mistral-small31 | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 0.422 | [2026-11-22T12:21:21.407264+00:00 · offload-model-offloading-1-0c83a717d527](model-offloading/campaign-20261122T122121Z-ad75034c-offload-model-offloading-1/README.md) |
| mistral-small31 | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 0.357 | [2026-11-17T19:50:01.642107+00:00 · offload-model-offloading-1-6415edfa1ed2](model-offloading/campaign-20261117T195001Z-d94a644a-offload-model-offloading-1/README.md) |
| nemotron-nano-30b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 0.525 | [2026-11-17T06:46:06.438005+00:00 · offload-model-offloading-1-28129d927ca2](model-offloading/campaign-20261117T064606Z-ca04bbea-offload-model-offloading-1/README.md) |
| nemotron-nano-30b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 4.99 | [2026-11-22T00:33:48.737507+00:00 · offload-model-offloading-1-04df176a7bbb](model-offloading/campaign-20261122T003348Z-8d8d894b-offload-model-offloading-1/README.md) |
| nemotron-nano-30b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 2.39 | [2026-11-17T06:46:06.438005+00:00 · offload-model-offloading-1-94b0edd74bf6](model-offloading/campaign-20261117T064606Z-ca04bbea-offload-model-offloading-1/README.md) |
| nemotron-super-49b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 188 | [2026-11-17T15:25:29.656314+00:00 · offload-model-offloading-1-3143d7ff5534](model-offloading/campaign-20261117T152529Z-a4c8f742-offload-model-offloading-1/README.md) |
| nemotron-super-49b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 12/27 | 228 | [2026-11-22T05:19:19.283193+00:00 · offload-model-offloading-1-fa9dc87abb1d](model-offloading/campaign-20261122T051919Z-18802dd7-offload-model-offloading-1/README.md) |
| nemotron-super-49b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 12/27 | 164 | [2026-11-17T15:25:29.656314+00:00 · offload-model-offloading-1-d4bf061daedb](model-offloading/campaign-20261117T152529Z-a4c8f742-offload-model-offloading-1/README.md) |
| phi4-reasoning-plus | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.524 | [2026-11-17T10:16:36.611138+00:00 · offload-model-offloading-1-26eb342f820d](model-offloading/campaign-20261117T101636Z-6ef57688-offload-model-offloading-1/README.md) |
| phi4-reasoning-plus | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 0.467 | [2026-11-22T01:22:51.901483+00:00 · offload-model-offloading-1-3f84789d43f0](model-offloading/campaign-20261122T012251Z-02ce34e6-offload-model-offloading-1/README.md) |
| phi4-reasoning-plus | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 0.396 | [2026-11-17T10:16:36.611138+00:00 · offload-model-offloading-1-9a6470999bac](model-offloading/campaign-20261117T101636Z-6ef57688-offload-model-offloading-1/README.md) |
| qwen35-35b-moe | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.636 | [2026-11-17T07:05:52.741538+00:00 · offload-model-offloading-1-2c78be84112a](model-offloading/campaign-20261117T070552Z-eb1d47f8-offload-model-offloading-1/README.md) |
| qwen35-35b-moe | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 7.48 | [2026-11-22T08:39:21.689539+00:00 · offload-model-offloading-1-2c1d7fe5267e](model-offloading/campaign-20261122T083921Z-1f20982a-offload-model-offloading-1/README.md) |
| qwen35-35b-moe | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 13.2 | [2026-11-17T07:05:52.741538+00:00 · offload-model-offloading-1-117277261757](model-offloading/campaign-20261117T070552Z-eb1d47f8-offload-model-offloading-1/README.md) |
| qwen38-27b | KoboldCpp | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 23.5 | [2026-11-17T04:47:26.017294+00:00 · offload-model-offloading-1-60da8e110b61](model-offloading/campaign-20261117T044726Z-01d2a5a1-offload-model-offloading-1/README.md) |
| qwen38-27b | LM Studio | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 7.25 | [2026-11-22T01:07:25.413237+00:00 · offload-model-offloading-1-14e1a00935ac](model-offloading/campaign-20261122T010725Z-569a049b-offload-model-offloading-1/README.md) |
| qwen38-27b | Ollama | category-smoke | succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 16.1 | [2026-11-17T04:47:26.017294+00:00 · offload-model-offloading-1-f310d5966d5c](model-offloading/campaign-20261117T044726Z-01d2a5a1-offload-model-offloading-1/README.md) |

</details>

[Run settings and experiment details](index/recommended/raider-wsl/model-offloading.md).

<a id="runs-raider-ubuntu"></a>

#### raider-ubuntu

1 published job · ubuntu-26.04-native · NVIDIA GeForce RTX 5090 Laptop GPU (24 GiB)

<a id="runs-raider-ubuntu-decision-models"></a>

##### decision-models

<details><summary>Show all 1 published jobs</summary>

| Model | Harness | Mode | Status | Workload | Completed | Checks passed | Wall time (median s) | Publication / job |
|---|---|---|---|---|---|---|---|---|
| category | category | decision · fixture | succeeded | 2 tasks × 1 measured attempts | 2/2 | 2/2 | 3.39e-05 | [2026-11-08T01:38:14.202071+00:00 · routing-llm-routing-1-290257f5d5ab](llm-routing/campaign-20261108T013814Z-7ff2610d-routing-llm-routing-1/README.md) |

</details>

[Run settings and experiment details](index/recommended/raider-ubuntu/decision-models.md).

[Browse by model, date or runtime](index/README.md) · [US model results](index/origin/us.md).

<!-- results-top:end -->

## Historical run notes by hardware configuration

<details><summary>Read dated field notes and operator observations</summary>

These notes describe the dated campaigns below. Later reruns, different protocols and missing placement evidence limit comparisons. Use the setup evidence above to inspect the observed conditions.

#### `raider-windows`

MSI Raider 18 HX AI A2XWJG, Intel Core Ultra 9 285HX, NVIDIA RTX 5090 Laptop (24,463 MiB, driver 610.74), 63.4 GiB RAM, Phison 2 TB NVMe (NTFS), Windows 11 Pro 10.0.26300, AC power, MSI Center "Best Performance", MUX in MSHybrid mode. VMware, the consumer Ollama tray app and Teams were closed before the measured runs, with one exception: the Ollama tray app was running idle, with no model loaded, during the Gemma 4 26B A4B campaign of 2026-11-11, and a Claude Code session with background agents was reading source files on the host during that campaign. The sections from 2026-12-02 on state their own conditions, and the attestations of those runs list the other programs that were running.

<!-- content-lmstudio-greedy-windows-2026-12-10-bullet:start -->
- **Categorization, summarization and visual analysis on LM Studio with greedy sampling, Windows, 2026-12-10** ([tables and notes](#categorization-summarization-and-visual-analysis-on-lm-studio-with-greedy-sampling-windows-2026-12-10)). The LM Studio arm of 2026-12-06 again, on LM Studio 0.4.30+2 with `sampling: greedy`: each request sends neutral penalties, where the earlier runs kept LM Studio's default sampling (on 0.4.30+2 a repeat penalty of 1.1, which Ollama does not apply). These 20 reports are the LM Studio arm to compare with Ollama. The categorization answers did not change, except on one multi-label task of plain `llama3.1-8b`, which it now fences. Most summaries changed, and those of Gemma 4 31B, Llama 3.1 8B and Nemotron 3.5 Lightning moved toward Ollama's: both Gemma 4 31B cases give Ollama's text on three of four tasks (one before), both Llama 3.1 8B cases on two (none), and `llama3.1-8b-json` covers 14 key facts instead of 9. The penalty does not explain plain Nemotron 3 33B's invalid summaries. Muse Glimmer reasons on LM Studio whatever it is asked; in this run its answers to two of five visual tasks ran past the cap after its reasoning and were cut off. Both Nemotron models decoded at 1.5 to 1.7 tokens per second in categorization and summarization, 14 to 18 times as long per request as on 2026-12-06 for answers of about the same length; the cause is not established, and those request times are unrepresentative.
<!-- content-lmstudio-greedy-windows-2026-12-10-bullet:end -->
<!-- legal-us-windows-2026-12-bullet:start -->
- **Legal models: five US models on Ollama, LM Studio and KoboldCpp, Windows, 2026-12-07 to 2026-12-10** ([tables and notes](#legal-models-five-us-models-on-ollama-lm-studio-and-koboldcpp-windows-2026-12-07-to-2026-12-10)). Version 2 of the `legal-models` experiment on the public-synthetic fixture suite `legal-original-smoke` with gpt-oss-20b, Inkling 2 Mini, Muse Glimmer 30B, Nemotron 3 Nano 30B and Gemma 4 31B, each model from one GGUF file on all three platforms: 20 runs of a model, a platform and a budget (11 at the shipped context of 4,096 tokens and output cap of 1,024, 9 in a separately labelled `r8k` cohort at 8,192 and 4,096), each with a generation, a workflow and a score report, 60 in all. Four shipped pairs have no evaluation, for memory or truncation. LM Studio ran with greedy sampling, since its default repeat penalty of 1.1 changes replies at temperature 0; its first runs at its defaults are not published. Human review of the outputs is pending.
<!-- legal-us-windows-2026-12-bullet:end -->
<!-- content-lmstudio-windows-2026-12-06-bullet:start -->
- **Categorization, summarization and visual analysis on LM Studio, Windows, 2026-12-06** ([tables and notes](#categorization-summarization-and-visual-analysis-on-lm-studio-windows-2026-12-06)). The LM Studio arm of the three experiments, with the same models, tasks, caps and seeds as the Ollama runs of 2026-12-02 and 2026-12-03: 15 campaigns on LM Studio 0.4.29+2, nine cases in categorization and summarization, six in visual analysis. Every case with a JSON-schema constraint answered in a valid format. Without it the largest differences from Ollama are in format: answers wrapped in a Markdown fence or an unclosed JSON object, which the output contracts reject, appear in other tasks and cases than on Ollama (for example plain Nemotron 3 33B: one valid summary of four here, four there; plain Llama 3.1 8B: two here, none there). Scores also differ slightly in content, as expected from separately quantized files. Muse Glimmer 30B cannot turn thinking off in LM Studio, so all its categorization answers hit the 128-token cap with no text and three of its twelve summaries hit the 768-token cap. Both Nemotron files nearly fill the GPU (with its projector, Nemotron 3 33B's exceeds it); their requests took about three to six times as long as on Ollama (medians), and nvidia-smi gave impossible memory readings while they were loaded. **Corrected on 2026-12-10:** these runs kept LM Studio's default sampling (on 0.4.30+2 a repeat penalty of 1.1); compare the [greedy rerun](#categorization-summarization-and-visual-analysis-on-lm-studio-with-greedy-sampling-windows-2026-12-10) with Ollama instead.
<!-- content-lmstudio-windows-2026-12-06-bullet:end -->
<!-- embedding-models-windows-2026-12-05-bullet:start -->
- **Embedding models on Windows, 2026-12-05** ([tables and notes](#embedding-models-on-windows-2026-12-05)). The first measurement of the experiment: fourteen embedding models on three retrieval suites, every model on Ollama 0.40.21, ten on KoboldCpp 1.126 and seven on LM Studio 0.4.29+2, 93 jobs in 19 campaigns. On the mean nDCG@10 of SciFact and LegalSummarization, Qwen3-Embedding-8B (0.7453), EmbeddingGemma 2 (0.7437) and Llama Nemotron Embed 1B v2 (0.7434) lead, within 0.002 of each other; the last two are US models and index SciFact about five times as fast as Qwen3-Embedding-8B. LM Studio gives Ollama's scores to four decimals for all seven models it ran; KoboldCpp differs on four of its ten models, by up to 0.0154, and indexes the Qwen3 models at 4 to 6 passages per second. Ollama's runner failed three times with a CUDA error and a reset of the GPU, on the 16-bit library models `snowflake-arctic-embed2` and `bge-m3`; one job is recorded as failed. The host wrote to its page file in one of 19,944 two-second samples taken from 14:28 UTC to the end of the last campaign.
<!-- embedding-models-windows-2026-12-05-bullet:end -->
<!-- decision-models-windows-2026-12-05-bullet:start -->
- **Decision models on Windows, 2026-12-05** ([table and notes](#decision-models-on-windows-2026-12-05)). All fourteen case templates of the experiment, the ten of the WSL2 run of 2026-11-24 and four new ones for `d3` and `kev` at 4B and 9B, choose the right category in six of six decisions on Ollama 0.40.21. `d1-omni`, `laya` and `d1` decide in 15 to 18 ms, `d3` and `kev` in 27 to 61 ms. `clef-flash` and `clef` take 0.17 and 0.47 s with only 10 of 33 and 4 of 65 layers on the GPU: Ollama started them with a micro-batch of their whole 16,384-token context, and llama.cpp's compute buffer for it left little room for weights. The two US models, `d1` and `d1-omni` of Liquid AI, are among the three fastest. The host did not page.
<!-- decision-models-windows-2026-12-05-bullet:end -->
<!-- offload-large-models-windows-2026-12-05-bullet:start -->
- **Model offloading of three large models on Windows, 2026-12-05** ([tables and notes](#model-offloading-of-three-large-models-on-windows-2026-12-05)). gpt-oss-120b in its native MXFP4 and Qwen3.5 122B A10B and GLM-4.5 Air at IQ3_XXS, files of 47 to 59 GiB, ran with 11 to 18 layers requested on the GPU, on Ollama 0.40.21, LM Studio 0.4.29+2 and KoboldCpp 1.125.1. Qwen3.5 passes 27 of 27 checks on LM Studio at category medians of about 16 output tokens per second. gpt-oss-120b passes 21 of 27 on Ollama and LM Studio at category medians of 21 to 27 output tokens per second; its six failures on each are two right answers in a form the checks reject. GLM-4.5 Air passes 6 to 9 of 27, failing mostly with long answers where the checks want a bare value. LM Studio's backend reached 48.1 to 53.2 GiB and left as little as 0.4 GiB of the 63.4 GiB host available.
<!-- offload-large-models-windows-2026-12-05-bullet:end -->
<!-- offload-new-models-windows-2026-12-04-bullet:start -->
- **Model offloading of four new models on Windows, 2026-12-04** ([tables and notes](#model-offloading-of-four-new-models-on-windows-2026-12-04)). MedGemma 2 26B A4B, Inkling 2 Mini and Muse Glimmer 30B at Q8_0 and Qwen4 35B A3B at Q4_K_M ran with 17 to 20 layers requested on the GPU, on Ollama 0.40.21, LM Studio 0.4.29+2 and KoboldCpp 1.125.1. MedGemma 2 passes 21 of 27 checks on every harness and decodes fastest, at 33 to 40 output tokens per second on Ollama and LM Studio. Inkling 2 Mini passes 27 of 27 on Ollama and LM Studio at about 8 tokens per second; where the logs show the placement, its 17 requested layers put only the output matrix on the GPU. On Ollama and LM Studio, Muse Glimmer 30B, a dense model, passes 24 of 27 at 3 to 4 tokens per second, and Qwen4 passes 18 and 12 of 27 at 26 to 32. KoboldCpp 1.125.1 cannot load Qwen4, and it returns one and the same 2,048-token output for the four Inkling 2 Mini prompts of more than 32 tokens.
<!-- offload-new-models-windows-2026-12-04-bullet:end -->
<!-- hardware-fit-windows-2026-12-04-bullet:start -->
- **Hardware fit of gpt-oss-20b and MedGemma 2 E4B on Windows, 2026-12-04** ([tables and notes](#hardware-fit-of-gpt-oss-20b-and-medgemma-2-e4b-on-windows-2026-12-04)). The first published hardware-fit runs on native Windows. gpt-oss-20b at MXFP4 stays inside VRAM on Ollama 0.40.21, KoboldCpp 1.125.1 and LM Studio 0.4.29+2 (sampled peaks of 12,776 to 13,356 of 24,463 MiB) and passes 24 of 27 checks on Ollama and LM Studio at 169 to 186 output tokens per second; on KoboldCpp, which builds its own chat prompt, it answers without reasoning and passes 15. MedGemma 2 E4B at Q8_0 has every layer on the GPU, but llama.cpp keeps its two embedding tables, 3,536 MiB of the 7,633 MiB of weights, in host memory. The rise check therefore cannot confirm a fit, and its three jobs are recorded as failed with the verdict `not_assessed`. It passes 18 of 27 on Ollama and LM Studio and 6 of 27 on KoboldCpp.
<!-- hardware-fit-windows-2026-12-04-bullet:end -->
<!-- transcription-extra-windows-2026-12-03-bullet:start -->
- **Transcription of three more models on Windows, 2026-12-03** ([table and notes](#transcription-of-three-more-models-on-windows-2026-12-03)). Whisper large-v3-turbo (WER 5.3 %), Gemma 4 E4B (6.6 %) and LFM3 Audio 2B (33.5 %) bring the experiment to five models on the same nine clips. LFM3 Audio's rate is mostly one 29 s clip that it did not transcribe. Gemma 4 E4B and LFM3 Audio ran through a local wrapper with reasoning off and temperature 0, so they are a separate cohort from Granite.
<!-- transcription-extra-windows-2026-12-03-bullet:end -->
<!-- visual-analysis-five-windows-2026-12-03-bullet:start -->
- **Visual analysis of two more models on Windows, 2026-12-03** ([table and notes](#visual-analysis-of-two-more-models-on-windows-2026-12-03)). `gemma3:12b` and `granite3.2-vision:2b` bring the experiment to five models. Gemma 3 12B passes all five tasks only with `format: json`; Granite Vision passes two.
<!-- visual-analysis-five-windows-2026-12-03-bullet:end -->
<!-- categorization-extra-windows-2026-12-03-bullet:start -->
- **Categorization of three more models on Windows, 2026-12-03** ([table and notes](#categorization-of-three-more-models-on-windows-2026-12-03)). Nemotron 3 33B, Nemotron 3.5 Lightning and Llama 3.1 8B bring the experiment to five models. The only misses are on the `unknown` task; Nemotron 3.5 Lightning gets everything right.
<!-- categorization-extra-windows-2026-12-03-bullet:end -->
<!-- summarization-extra-windows-2026-12-03-bullet:start -->
- **Summarization of three more models on Windows, 2026-12-03** ([table and notes](#summarization-of-three-more-models-on-windows-2026-12-03)). Nemotron 3 33B, Nemotron 3.5 Lightning and Llama 3.1 8B bring the experiment to five models. Each valid case passes one task of four; plain `llama3.1:8b` returns no valid summary, and does with `format: json`.
<!-- summarization-extra-windows-2026-12-03-bullet:end -->
<!-- visual-analysis-extra-windows-2026-12-03-bullet:start -->
- **Visual analysis of a third model on Windows, 2026-12-03** ([table and notes](#visual-analysis-of-a-third-model-on-windows-2026-12-03)). `nemotron3:33b` answers all five fixture tasks exactly, as the first two models did, with a median 0.34 s per request. Three models now; the suite is at ceiling.
<!-- visual-analysis-extra-windows-2026-12-03-bullet:end -->
<!-- transcription-windows-2026-12-02-bullet:start -->
- **Transcription on Windows of 2026-12-02** ([table and notes](#transcription-on-windows-of-2026-12-02)). First measurement of the experiment, on nine public English clips (97 s). Whisper large-v3 makes 10 word errors in 227 (WER 4.4 %) and Granite Speech 5.0 2B Q8_0 makes 13 (5.7 %); Granite has the lower character error rate, 2.2 % against 2.9 %. Median request time is 0.57 s for Granite, served by a resident model, and 11.2 s for Whisper, which reloads its checkpoint on every request, so the two times do not compare the models.
<!-- transcription-windows-2026-12-02-bullet:end -->
<!-- categorization-windows-2026-12-02-bullet:start -->
- **Categorization on Windows of 2026-12-02** ([table and notes](#categorization-on-windows-of-2026-12-02)). First measurement of the experiment, on its original fixture texts. Single-label: `gemma4:31b`, with and without `format: json`, and `muse-glimmer:30b` classify all 8 tasks correctly. Multi-label: both Gemma cases get all 6; Muse gets 4, because its requests on the other two reach the 128-token output cap and are scored invalid. The suite does not otherwise separate the models.
<!-- categorization-windows-2026-12-02-bullet:end -->
<!-- summarization-windows-2026-12-02-bullet:start -->
- **Summarization on Windows of 2026-12-02** ([table and notes](#summarization-on-windows-of-2026-12-02)). The [summarization experiment](../../experiments/summarization/README.md) was measured for the first time, on its four original fixture sources (a meeting, an incident timeline, a technical lesson and a corrected decision). `muse-glimmer-30b` returns valid, cited summaries for all four: 18 of 22 annotated key facts, ROUGE-L F1 0.61, and one task of four passes every proxy check. `gemma4-31b` returns none that the experiment accepts, because it wraps every answer in Markdown fences: all 16 requests are invalid, so the report is incomplete. With Ollama's `format=json` as a second controlled setting it returns valid summaries with 15 of 22 key facts and ROUGE-L F1 0.57, and no task passes every proxy check. Proxy scores are not factuality, and human review is pending for every task.
<!-- summarization-windows-2026-12-02-bullet:end -->
<!-- visual-analysis-windows-2026-12-02-bullet:start -->
- **Visual analysis on Windows of 2026-12-02** ([table and notes](#visual-analysis-on-windows-of-2026-12-02)). The [visual analysis experiment](../../experiments/visual-analysis/README.md) was measured for the first time, on its five original fixture tasks (counting, spatial relations, a bar chart, OCR and a three-frame sequence). `gemma4:31b` and `muse-glimmer:30b`, both at Q4_K_M and entirely on the GPU through Ollama 0.40.19, answer all five exactly: 5 of 5 tasks, 14 of 14 fields, valid format every time. Gemma 4 31B takes a median 0.80 s per request and Muse Glimmer 30B 3.64 s, because Muse's backend counts 102 to 206 completion tokens for answers that Gemma writes in 17 to 34. The fixtures are at ceiling for both models, so they do not rank them.
<!-- visual-analysis-windows-2026-12-02-bullet:end -->
<!-- rerun-2026-11-15-bullet:start -->
- **Rerun of 2026-11-15** ([table and notes](#rerun-of-2026-11-15)). All seventeen models of the matrix were measured again, the five slow ones on 2026-11-15 to 2026-11-16. 44 of 49 model and harness pairs with a succeeded run in both measurements pass the same number of checks; the others are `laguna-xs21` on LM Studio, `qwen35-35b-moe` on LM Studio, `deepseek-r1-32b` on LM Studio, `deepseek-r1-70b` on LM Studio, `nemotron-super-49b` on LM Studio. Median wall time per request differs by 2.2 % and median output rate by 1.8 %.
<!-- rerun-2026-11-15-bullet:end -->
- A 32B Q8_0 model is runnable with 20 GPU layers but slow: about 3.45 output tokens per second and 70 to 120 s per short answer on Ollama and KoboldCpp, with a 24 to 25 GiB resident backend and 35 to 37 GiB peak system RAM. No paging was observed on a 63.4 GiB host.
- Harness choice matters less than placement for that model, with one exception: LM Studio at its defaults delivered 2.60 tokens per second and used about 11 GiB more RAM than the other two.
- Qwen 3.8 27B Q8_0 with the same 20-layer split answers the smoke tasks in 7 to 26 s and passes 24 of 27 checks on every harness. Against DeepSeek-R1-32B it has the same or higher token rate, far fewer tokens per answer and about 2 GiB less GPU memory.
- **Best measured combination: Kimi Linear 48B A3B (Q6_K) on Ollama or LM Studio.** 24 of 27 checks in 0.1 to 0.3 s per answer without reasoning, with 13 of 28 layers on GPU. KoboldCpp gives the same 24 of 27 at 0.6 s. Nemotron 3 Nano 30B on Ollama, the best of the first batch, keeps 24 of 27 at 2 to 3 s per answer and about 30 output tokens per second with 20 of 53 layers on GPU; its mixture-of-experts design activates about 3B parameters per token.
- **Highest token rate: Qwen3.5 35B A3B (Q8_0) on LM Studio at 43 output tokens per second**, 24 of 27 checks with reasoning and 7 to 11 s per answer in the first measurement; the [rerun of 2026-11-15](#rerun-of-2026-11-15) gives 40.5 tokens per second and 21 of 27 on LM Studio, so the rankings above, which use the newest run, place it below its first-measurement position. Ollama serves the same model at 30 tokens per second and 21 of 27.
- **Active parameters, not file size, set the speed at this split.** The three mixture-of-experts models (Nemotron 3 Nano 30B, Qwen3.5 35B A3B, Kimi Linear 48B A3B) and Laguna XS 2.1 decode at 15 to 43 tokens per second on Ollama and LM Studio; every dense model of 24B or more decodes at 1.9 to 6.4, and the five 70B and 72B models at Q4_K_M (61 of 81 layers on CPU) at 1.9 to 2.7. Gemma 4 26B A4B, a fourth mixture of experts, was measured at bf16 with 11 of 31 layers requested on the GPU and decodes at 13.6 tokens per second on LM Studio.
- **Chat templates move scores more than weights do.** Llama 3.1 70B scores 0 of 27 on Ollama and LM Studio, which apply the GGUF template and get a sentence for every task, and 12 of 27 on KoboldCpp, which builds its own prompt; Llama 3 and 3.3 70B score 15 of 27 on all three. Phi-4-reasoning-plus reasons inline past the 2,048 cap on every Ollama request with its template system prompt and answers coding and math in a median of 2 tokens without it. Outputs are not saved in these runs, so a right answer wrapped in prose cannot be told from a wrong one.
- **bf16 GGUFs do not pay off for dense models here.** Mistral Small 3.1 24B at bf16 (47.2 GB) fits only 16 layers in the placement budget, decodes at 2.3 to 2.9 tokens per second, passes 6 of 27 on every harness and takes LM Studio to 57 GiB of system RAM; Phi-4-reasoning-plus at bf16 decodes at 3.4 to 5.2 tokens per second. Gemma 4 26B A4B at bf16 (50.5 GB in two parts) passes 21 of 27 and decodes at 13.6 tokens per second on LM Studio, but takes it to 60.9 GiB of system RAM, and on Windows the harness could not import its two-part file into Ollama (a rerun in WSL2 on a changed launcher succeeded; see the [WSL2 section](#wsl2-measurement-of-2026-11-17-and-2026-11-18)).
- **Nemotron Super 49B (Q5_K_M) is too slow for the suite.** It reasons for 400 to 800 tokens per answer at 2.6 to 3.1 tokens per second, so a smoke answer takes about two to five minutes.
- **DeepSeek-R1 70B and Kimi-Dev 72B (Q4_K_M) are slow and score low on this suite.** DeepSeek-R1 70B reasons on every request, takes 202 to 614 tokens and 89 to 253 s per answer at 2.3 to 2.7 tokens per second, and passes 3 to 6 of 27. Kimi-Dev 72B answers every task in prose at 1.9 to 2.4 tokens per second and passes 0 of 27 on every harness; its longest answer, 1,542 tokens on LM Studio, takes 838 s.
- Gemma 4 31B Q8_0 reasons before answering on Ollama and LM Studio: 24 of 27 checks at 40 to 66 s per answer. Gemma 3 27B Q8_0 answers in 1 to 4 s on Ollama and KoboldCpp without reasoning (LM Studio takes 24 s on the reasoning tasks) and passes 18 of 27 on every harness. Gemma 4 26B A4B at bf16 passes 21 of 27 on the two harnesses that could load it: in 0.6 s per answer on KoboldCpp without reasoning, and in 8 to 29 s on LM Studio with it.
- **The harness is not a neutral wrapper.** KoboldCpp builds its own chat prompt: Gemma 4 31B then skips reasoning (about one second per answer, 21 of 27) and Nemotron 3 Nano 30B drops to 3 of 27. LM Studio accepted the offload ratio for Nemotron 3 Nano 30B but used only 2,048 MiB of GPU memory and ran at half the Ollama token rate. Ollama gave the expected behavior for all five models of the first batch; among the twelve added since, it scores Llama 3.1 70B at 0 of 27 and runs every Phi-4-reasoning-plus request to the cap, where KoboldCpp's own prompt scores 12 and 15 of 27, and KoboldCpp drops Laguna XS 2.1 to 3 of 27.
- LM Studio always holds roughly the whole model file in RAM (29 to 49 GiB resident) where Ollama and KoboldCpp hold 15 to 37 GiB; with the 50.5 GB Gemma 4 26B A4B file it reached 60.9 GiB of the 63.4 GiB host, with the 47.4 GB Kimi-Dev 72B file 60.1 GiB and with the 47.2 GB Mistral Small 3.1 file 57.1 GiB. It was faster than the other two only for Qwen 3.8 27B and Qwen3.5 35B A3B, and faster than KoboldCpp, the only other harness measured, for Gemma 4 26B A4B.
- GPU power peaked at 34 to 63 W in every run but one (84 W for Mistral Small 3.1 on KoboldCpp) against a 95 W default limit, so decode is bound by the CPU and host-memory side of the split, not by the GPU. More GPU layers or a smaller quantization is the obvious lever; a `gpu_layers` sweep is the next experiment.
- Both routing candidates cost tens of milliseconds and are perfectly accurate on the smoke set.
- The two 2,048-cap Ollama runs of DeepSeek-R1-32B agree within 1 % on every latency and throughput figure. Read the quality column as zero-information for DeepSeek-R1 on the smoke suites until a check tolerant of trailing prose, or a system prompt forcing terse output, is in place.
- Three harnesses and nineteen of the twenty offload candidates of the catalog have published results; `laguna-xs2` has not been measured. Five of the twelve conditional offload entries have results too: MedGemma 2 26B A4B and Qwen4 35B A3B ([2026-12-04](#model-offloading-of-four-new-models-on-windows-2026-12-04)), and gpt-oss-120b, Qwen3.5 122B A10B and GLM-4.5 Air ([2026-12-05](#model-offloading-of-three-large-models-on-windows-2026-12-05)). Qwen4, Qwen3.5 and GLM-4.5 Air ran at a smaller quantization than the catalog's target. Two of the last three campaigns of the matrix are recorded as incomplete: Kimi-Dev 72B because one LM Studio warm-up request timed out (all 27 measured requests completed), and Gemma 4 26B A4B because the harness could not import its two-part GGUF into Ollama. A rerun of that Ollama job in WSL2 on a changed launcher succeeded; see the [WSL2 section](#wsl2-measurement-of-2026-11-17-and-2026-11-18). The LM Studio job of Kimi-Dev 72B completed every warm-up and measured request in WSL2; see the [LM Studio section](#wsl2-lm-studio-measurement-of-2026-11-22).

#### `raider-wsl`

The laptop of `raider-windows` (MSI Raider 18 HX AI A2XWJG, Intel Core Ultra 9 285HX, NVIDIA RTX 5090 Laptop, 63.4 GiB RAM, Windows 11 Pro 10.0.26300, AC power, MSI Center "Best Performance", MUX in MSHybrid mode), measured inside WSL2 with Ubuntu 26.04 (WSL 2.7.12.0, kernel 6.18.33.2-microsoft-standard-WSL2, NVIDIA driver 610.74 as read in the guest). Model files and the Ollama and KoboldCpp runtimes live on the ext4 virtual disk of the guest, on the same NVMe volume; LM Studio runs from the vendor AppImage installed in the guest. The guest memory limit differs between two groups of Ollama and KoboldCpp jobs and is stated in the [WSL2 table](#wsl2-measurement-of-2026-11-17-and-2026-11-18); every LM Studio job ran with the 52 GB limit ([LM Studio section](#wsl2-lm-studio-measurement-of-2026-11-22)). Exceptions: in the hardware-fit jobs of `qwen38-27b`, the model file stayed on the Windows volume and was read through `/mnt/c`: on KoboldCpp and LM Studio on 2026-11-23 ([KoboldCpp](#hardware-fit-in-wsl2-of-2026-11-23), [LM Studio](#hardware-fit-on-ollama-and-lm-studio-in-wsl2-of-2026-11-23)) and on KoboldCpp on 2026-11-24 ([section](#hardware-fit-of-muse-glimmer-30b-and-inkling-2-mini-in-wsl2-of-2026-11-24)). The campaigns of 2026-11-24 ran with a soft memory limit of 32 GiB inside the guest, except the first of the two decision-models campaigns.

<!-- hardware-fit-wsl-2026-11-24-bullet:start -->
- **Hardware fit of Muse Glimmer 30B and Inkling 2 Mini in WSL2 of 2026-11-24** ([tables and notes](#hardware-fit-of-muse-glimmer-30b-and-inkling-2-mini-in-wsl2-of-2026-11-24)). The two US models that the candidate review added to the catalog stay inside VRAM at 4 bits on every harness that loads them: sampled peaks of 19,894 to 20,020 MiB for Inkling 2 Mini at IQ4_NL and of 17,532 to 17,745 MiB for Muse Glimmer 30B at KQuant Q4_K_M, of 24,463 MiB. Inkling 2 Mini passes 27 of 27 checks on LM Studio 0.4.28+2 (53 to 55 output tokens per second) and on KoboldCpp 1.125.1 (13), the first hardware-fit jobs to pass every check; Ollama 0.40.17 cannot load it. Muse Glimmer 30B passes 24 of 27 on Ollama and LM Studio (35 to 37 output tokens per second) and 18 of 27 on KoboldCpp. The results index now recommends Inkling 2 Mini on LM Studio for this experiment on `raider-wsl`.
<!-- hardware-fit-wsl-2026-11-24-bullet:end -->
<!-- decision-models-wsl-2026-11-24-bullet:start -->
- **Decision models in WSL2 of 2026-11-24** ([table and notes](#decision-models-in-wsl2-of-2026-11-24)). All ten case templates of the experiment, nine decision models of the Ollama library with `tev1` at two sizes, choose the right category in six of six decisions (two prompts, three times each), on Ollama 0.40.16. The fastest, `d1`, decides in 12 ms; the slowest, `clef`, takes 0.3 to 0.5 s, because Ollama placed it only partly on the GPU. The two US models, `d1` and `d1-omni` of Liquid AI, are among the three fastest. A first campaign pushed the Windows host into paging; the ranked one ran with the guest's memory bounded.
<!-- decision-models-wsl-2026-11-24-bullet:end -->
<!-- hardware-fit-wsl-ollama-lmstudio-2026-11-23-bullet:start -->
- **Hardware fit on Ollama and LM Studio in WSL2 of 2026-11-23** ([tables and notes](#hardware-fit-on-ollama-and-lm-studio-in-wsl2-of-2026-11-23)). The `qwen38-27b` UD-Q4_K_XL artifact of the KoboldCpp job below also stayed inside VRAM on Ollama 0.40.16 and LM Studio 0.4.28+2, and all three harnesses pass the same 24 of 27 checks. LM Studio is the fastest of the three: category medians of 0.75 to 0.97 s per request and 62 to 69 output tokens per second, against 1.4 to 2.0 s and about 33 on Ollama and 2.6 to 3.1 s and about 27 on KoboldCpp. The results index now recommends LM Studio for this experiment on `raider-wsl`.
<!-- hardware-fit-wsl-ollama-lmstudio-2026-11-23-bullet:end -->
<!-- wsl-gemma4-ollama-2026-11-23-bullet:start -->
- **WSL2 rerun of `gemma4-26b-moe` on Ollama of 2026-11-23** ([table and notes](#wsl2-rerun-of-gemma4-26b-moe-on-ollama-of-2026-11-23)). This was the one pair of the WSL2 matrix whose only succeeded job came from a second checkout in the guest, at the commit that changed the launcher. It now has a succeeded job from the main guest checkout on `main` at `2695cba`: 24 of 27 checks, as on 2026-11-18, with a median of 12.55 s per request and 15.94 output tokens per second (12.60 s and 15.87 then).
<!-- wsl-gemma4-ollama-2026-11-23-bullet:end -->
<!-- hardware-fit-wsl-2026-11-23-bullet:start -->
- **Hardware fit in WSL2 of 2026-11-23** ([tables and notes](#hardware-fit-in-wsl2-of-2026-11-23)). `qwen38-27b` at UD-Q4_K_XL (16.35 GiB of weights) ran on KoboldCpp 1.124.2 with every layer requested on the GPU and stayed inside VRAM: 66 of 66 layers offloaded, no cache on the CPU, a sampled peak of 19,071 of 24,463 MiB. It passes 24 of 27 checks, with category medians of 2.6 to 3.1 s per request and about 27 output tokens per second. The projection calls 183 of the 430 candidate artifacts fitting under the shipped case. With the GPU baseline and the disk as found on that day none fits: 162 pass the VRAM limit, and the 18.7 GiB of free disk space is less than the policy asks for any artifact of the set.
<!-- hardware-fit-wsl-2026-11-23-bullet:end -->
<!-- wsl-lmstudio-2026-11-22-bullet:start -->
- **WSL2 LM Studio measurement of 2026-11-22** ([table and notes](#wsl2-lm-studio-measurement-of-2026-11-22)). LM Studio 0.4.28+2 ran all seventeen models of the matrix in WSL2 without a failed job, which completes the WSL2 matrix on three harnesses. 14 of 17 models pass the same number of checks as on Windows. Median wall time per request differs by 7.4 % and median output rate by 5.2 % from the Windows LM Studio runs.
<!-- wsl-lmstudio-2026-11-22-bullet:end -->
<!-- wsl-2026-11-18-bullet:start -->
- **WSL2 measurement of 2026-11-17 and 2026-11-18** ([table and notes](#wsl2-measurement-of-2026-11-17-and-2026-11-18)). All seventeen models of the matrix were run in WSL2 on Ollama and KoboldCpp (`gemma4-26b-moe` on Ollama only after a change of the launcher, which has no Windows comparison). 32 of 33 model and harness pairs with a succeeded run on both platforms pass the same number of checks. Median wall time per request differs by 6.1 % and median output rate by 3.8 % from the Windows rerun.
<!-- wsl-2026-11-18-bullet:end -->

#### `raider-ubuntu`

Synthetic fixture run only. No conclusions.

<!-- content-lmstudio-greedy-windows-2026-12-10:start -->

### Categorization, summarization and visual analysis on LM Studio with greedy sampling, Windows, 2026-12-10

On 2026-12-10 from 14:52 to 18:19 UTC the [categorization](../../experiments/categorization/README.md), [summarization](../../experiments/summarization/README.md) and [visual analysis](../../experiments/visual-analysis/README.md) experiments ran again on `raider-windows` through LM Studio 0.4.30+2 (engine `llama.cpp-win-x86_64-nvidia-cuda12-avx2@2.86.1`), on code revision `7b0e2ac`, one campaign per model and experiment. The models, files (the same SHA-256), tasks, output caps, contexts, seeds, warm-ups, repeats, thinking settings and case names are those of the [LM Studio runs of 2026-12-06](#categorization-summarization-and-visual-analysis-on-lm-studio-windows-2026-12-06), whose notes describe the files and the settings that differ from Ollama.

**One case setting changed**, besides the server version (0.4.29+2 with engine 2.86.0 on 2026-12-06). Every case sets `sampling: greedy` (see the [summarization README](../../experiments/summarization/README.md#run-a-local-model)), so each request also sends `repeat_penalty: 1.0`, `presence_penalty: 0` and `frequency_penalty: 0`. The runs of 2026-12-06 sent no penalty fields, so LM Studio applied its own defaults. LM Studio 0.4.30+2 applies a repeat penalty of 1.1 by default; whether 0.4.29+2 did the same was not checked. Ollama 0.40.21 applies none; the Ollama runs in brackets below used 0.40.19, whose default was not checked, but greedy LM Studio now gives their exact text on many tasks. These runs are therefore the LM Studio arm to compare with the Ollama runs; the bundles of 2026-12-06 stay as recorded. Because the server changed too, the differences from 2026-12-06 below are those of the penalties and the newer server together; on 0.4.30+2 alone, an unmeasured probe after these campaigns gave a different text for the same 87-token request with and without the penalty fields. The unmeasured thinking probe before each campaign (recorded in each case's placement notes) showed the behaviour of 2026-12-06 on the newer version: Gemma 4 31B and both Nemotron models reason by default and not with `reasoning_effort: "none"`, and Muse Glimmer 30B reasons either way (88 reasoning tokens with and without it), so its cases again send no switch.

The campaigns, one bundle per report:

- Categorization: [`gemma4-31b`](categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/README.md) ([multi-label](categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/README.md)), [`llama3.1-8b`](categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/README.md) ([multi-label](categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/README.md)), [`nemotron-3.5-lightning-latest`](categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/README.md) ([multi-label](categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/README.md)), [`nemotron3-33b`](categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/README.md) ([multi-label](categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/README.md)), [`muse-glimmer-30b`](categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-1/README.md) ([multi-label](categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-2/README.md)).
- Summarization: [`gemma4-31b`](summarization/campaign-20261210T154714Z-ddce9b39-summarization-summarization-1/README.md), [`llama3.1-8b`](summarization/campaign-20261210T154959Z-515e9d85-summarization-summarization-1/README.md), [`nemotron-3.5-lightning-latest`](summarization/campaign-20261210T155255Z-3d94135c-summarization-summarization-1/README.md), [`nemotron3-33b`](summarization/campaign-20261210T163417Z-51df458c-summarization-summarization-1/README.md), [`muse-glimmer-30b`](summarization/campaign-20261210T172230Z-98edbf19-summarization-summarization-1/README.md).
- Visual analysis: [`gemma3-12b`](visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/README.md), [`granite3.2-vision-2b`](visual-analysis/campaign-20261210T181335Z-61216fa3-visualanalysis-visual-analysis-1/README.md), [`gemma4-31b`](visual-analysis/campaign-20261210T181433Z-76f6865f-visualanalysis-visual-analysis-1/README.md), [`nemotron3-33b`](visual-analysis/campaign-20261210T181552Z-741584bb-visualanalysis-visual-analysis-1/README.md), [`muse-glimmer-30b`](visual-analysis/campaign-20261210T181730Z-1e49ad16-visualanalysis-visual-analysis-1/README.md).

Request times are medians of successful measured requests (client wall time), with repeated identical prompts. In brackets are the Ollama figures of the earlier notes. "Same text" compares the SHA-256 of each measured answer, task by task.

**Categorization** (8 single-label and 6 multi-label tasks, cap 128 tokens):

| Case | Single-label correct | Single request, s (median) | Multi-label correct | Multi request, s (median) | Completion tokens (measured) |
|---|---:|---:|---:|---:|---:|
| `gemma4-31b` | 8/8 (8/8) | 0.62 (0.61) | 5/6 (6/6) | 0.73 (0.70) | 13 to 37 |
| `gemma4-31b-json` | 8/8 (8/8) | 0.80 (0.58) | 6/6 (6/6) | 0.91 (0.71) | 18 to 37 |
| `llama3.1-8b` | 8/8 (8/8) | 0.13 (0.13) | 1/6 (5/6) | 0.13 (0.17) | 14 to 27 |
| `llama3.1-8b-json` | 8/8 (8/8) | 0.13 (0.13) | 6/6 (5/6) | 0.22 (0.18) | 14 to 27 |
| `nemotron-3.5-lightning-latest` | 8/8 (8/8) | 8.09 (0.15) | 6/6 (6/6) | 13.69 (0.18) | 14 to 23 |
| `nemotron-3.5-lightning-latest-json` | 8/8 (8/8) | 8.68 (0.17) | 6/6 (6/6) | 13.64 (0.21) | 14 to 23 |
| `nemotron3-33b` | 7/8 (7/8) | 12.32 (0.25) | 6/6 (6/6) | 14.73 (0.30) | 16 to 24 |
| `nemotron3-33b-json` | 7/8 (7/8) | 11.35 (0.23) | 6/6 (5/6) | 14.53 (0.26) | 16 to 24 |
| `muse-glimmer-30b` | 0/8 (8/8) | no valid request (2.52) | 0/6 (4/6) | no valid request (3.05) | 128 in every request |

- **The penalty did not change these short answers.** Every case gave the same text as on 2026-12-06 on every task (Muse Glimmer's answers are empty in both runs), except plain `llama3.1-8b` on one multi-label task, which it now also wraps in a Markdown fence: it fenced five of the six multi-label tasks (four on 2026-12-06). Plain `gemma4-31b` fenced all three answers to one multi-label task, as before. The contract rejects fenced answers, so both multi-label jobs are recorded as failed; the `-json` cases answered every task. Nemotron 3 33B abstains on the single-label `unknown` task in both cases, as before and as on Ollama.
- **Muse Glimmer's answers are still empty:** all 42 measured requests end at the 128-token cap with reasoning and no answer text, and both jobs are recorded as failed.

**Summarization** (4 sources, 22 key facts, cap 768 tokens):

| Case | Tasks with a valid summary | Proxy checks passed | Key facts covered | ROUGE-L F1 (macro) | Request, s (median) | Completion tokens per request |
|---|---:|---:|---:|---:|---:|---:|
| `gemma4-31b` | 0/4 (0/4) | 0/4 (0/4) | 0/22 (0/22) | 0.000 (0.000) | no valid request (none) | 105 to 135 |
| `gemma4-31b-json` | 4/4 (4/4) | 0/4 (0/4) | 15/22 (15/22) | 0.569 (0.569) | 4.12 (3.81) | 105 to 135 |
| `llama3.1-8b` | 0/4 (0/4) | 0/4 (0/4) | 0/22 (0/22) | 0.000 (0.000) | no valid request (none) | 90 to 135 |
| `llama3.1-8b-json` | 4/4 (4/4) | 1/4 (1/4) | 14/22 (11/22) | 0.502 (0.469) | 0.89 (0.64) | 70 to 136 |
| `nemotron-3.5-lightning-latest` | 4/4 (4/4) | 1/4 (1/4) | 16/22 (16/22) | 0.610 (0.594) | 76.14 (0.79) | 100 to 128 |
| `nemotron-3.5-lightning-latest-json` | 4/4 (4/4) | 1/4 (1/4) | 16/22 (16/22) | 0.610 (0.594) | 76.37 (0.81) | 100 to 128 |
| `nemotron3-33b` | 1/4 (4/4) | 0/4 (1/4) | 2/22 (17/22) | 0.094 (0.598) | 81.98, 3 valid (1.38) | 123 to 165 |
| `nemotron3-33b-json` | 4/4 (4/4) | 1/4 (1/4) | 17/22 (18/22) | 0.592 (0.616) | 82.14 (1.39) | 123 to 133 |
| `muse-glimmer-30b` | 2/4 (4/4) | 1/4 (1/4) | 11/22 (18/22) | 0.346 (0.614) | 18.91, 6 valid (9.21) | 645 to 768 |

- **Most summaries changed, and most moved toward Ollama's.** These answers run to 70 to 768 tokens: no case kept the text of 2026-12-06 on more than two of its four tasks. Both Gemma 4 31B cases now give Ollama's text on three tasks of four (one on 2026-12-06), both Llama 3.1 8B cases on two (none), both Nemotron 3.5 Lightning cases on one (none). Muse Glimmer, which returns its reasoning here and returned none on Ollama with `think: false`, matches on none and moved further from Ollama's scores. Against 2026-12-06: `llama3.1-8b-json` covers 14 key facts instead of 9 (11 on Ollama); plain `llama3.1-8b` has no valid summary, as on Ollama (two on 2026-12-06); `gemma4-31b-json` scores Ollama's ROUGE-L of 0.569 (0.545 before); `nemotron3-33b-json` covers 17 key facts instead of 16 (18 on Ollama); Muse Glimmer has two valid summaries instead of three.
- **Invalid summaries, from the local outputs.** Plain `gemma4-31b` fenced every answer, as before and as on Ollama. Plain `llama3.1-8b` left the JSON object unclosed (the answer ends after the bullet list) on all four tasks, as on Ollama (two tasks on 2026-12-06). Plain `nemotron3-33b` fenced two tasks and left the object unclosed on a third, as on 2026-12-06, so the default penalty does not explain those failures. Muse Glimmer stopped at the 768-token cap in the middle of the answer on two tasks, in every request (one task on 2026-12-06). Each of these jobs is recorded as failed.
- **Proxy scores are not factuality.** No case passes more than one task of four, and human review is pending.

**Visual analysis** (5 tasks, 14 fields, cap 256 tokens, 2 measured requests per task):

| Case | Exact tasks | Fields | Valid format | Request, s (median) | First output, s (median) | Completion tokens per answer |
|---|---:|---:|---:|---:|---:|---:|
| `gemma3-12b` | 0/5 (0/5) | 0/14 (0/14) | 0/5 (0/5) | 0.59 (0.54) | 0.13 | 22 to 49 |
| `gemma3-12b-json` | 5/5 (5/5) | 14/14 (14/14) | 5/5 (5/5) | 0.55 (0.40) | 0.16 | 22 to 49 |
| `granite3.2-vision-2b` | 2/5 (2/5) | 11/14 (11/14) | 4/5 (4/5) | 0.12 (0.14) | 0.02 | 22 to 40 |
| `gemma4-31b` | 5/5 (5/5) | 14/14 (14/14) | 5/5 (5/5) | 0.82 (0.80) | 0.18 | 17 to 34 |
| `nemotron3-33b` | 4/5 (5/5) | 12/14 (14/14) | 4/5 (5/5) | 1.89 (0.34) | 0.11 | 22 to 39 |
| `muse-glimmer-30b` | 3/5 (5/5) | 6/14 (14/14) | 3/5 (5/5) | 5.84 (3.64) | 0.35 | 104 to 256 |

- **The same scores as on 2026-12-06, except Muse Glimmer.** Both Gemma 3 12B cases and Gemma 4 31B gave the text of 2026-12-06 on all five tasks, Granite Vision and Nemotron 3 33B on four. Plain Gemma 3 12B fences every answer and Nemotron 3 33B fences both answers to the spatial task, as before. Granite Vision still makes three content errors, but its spatial error is now on the triangle-to-circle relation instead of circle-to-square: it now gives Ollama's text on all five tasks (four on 2026-12-06).
- **Two of Muse Glimmer's visual answers are cut off.** On the chart and the sequence task every request, warm-ups included, reached the 256-token cap in the middle of its JSON answer, after 942 and 1,001 characters of reasoning (940 and 850 on 2026-12-06, when those answers ended at 253 and 230 tokens), so both tasks and their 8 fields count as wrong. On 2026-12-06 it answered every task within the cap. The request time counts these four cut requests.
- **A suite at ceiling.** Five fixture tasks check the harness; they do not rank vision quality.

**Request times.**

- **The Nemotron requests took 14 to 18 times as long as on 2026-12-06, for answers of the same length.** Per case, the median decoding rate (completion tokens after the first, over the time after the first output) was 1.5 to 1.7 tokens per second, against 24.5 to 26.9 on 2026-12-06. Both files were loaded with every layer requested on the GPU at the contexts of 2026-12-06; nvidia-smi now read 23,820 to 23,921 MiB in use after the load, of the card's 24,463 MiB (on 2026-12-06 it gave impossible readings for these models). During the requests the GPU showed 100 % utilization at a steady 2,827 MHz and drew a median of about 61 W (68 to 74 W on 2026-12-06). The run did not observe where the model's allocations were, and the cause is not established. Neither the penalties nor the harness telemetry account for it: after the campaigns, unmeasured probes of `nemotron3-33b` on the same server version (kept in the operator's local log, not in the bundles) decoded 87-token answers at 13.9 to 20.5 tokens per second, with and without the penalty fields and with and without nvidia-smi queried every second. The visual analysis run of `nemotron3-33b`, at 18:15 UTC after those probes, decoded at a median of 15.7 tokens per second (23.1 on 2026-12-06), so its request time is 1.89 s against 1.30 s. Treat the Nemotron request times of the categorization and summarization runs as unrepresentative. The answers are not affected: the slow categorization requests returned the same text as on 2026-12-06.
- **The other models decoded 17 to 39 % faster than on 2026-12-06** (for example Gemma 4 31B's JSON summaries took 4.12 s against 5.23 s). Their GPU drew a median of 117 to 146 W during requests, against 88 to 95 W on 2026-12-06 (harness telemetry), which suggests a different power setting; the MSI Center profile was not observed in either run, and the host had been restarted at about 13:24 UTC.

**Placement and memory.** nvidia-smi showed 308 to 728 MiB in use before each load and, after it: Gemma 4 31B 20,843 MiB at 8,192 tokens, 21,198 MiB at 16,384 and 22,546 MiB with its projector; Llama 3.1 8B 6,569 and 7,308 MiB; Muse Glimmer 16,343, 16,339 and 17,804 MiB; Nemotron 3.5 Lightning 23,921 and 23,886 MiB; Nemotron 3 33B 23,888 and 23,820 MiB, and 23,876 MiB with its projector, although its files then total 24,895 MiB, more than the card's 24,463 MiB; Gemma 3 12B 9,626 MiB and Granite Vision 3,646 MiB with their projectors.

**Conditions.** Native Windows 11 Pro 10.0.26300, driver 610.74, AC power with the Balanced plan. LM Studio's server ran headless on 127.0.0.1:1234 as `lms daemon up` starts it; no LM Studio desktop app and no virtual machine were running. Each case's attestation lists the other programs, the same at the start of every campaign: the consumer Ollama tray app (idle, no model loaded), VMware tray and authorization service, LM Studio's service process, Edge, ProtonVPN client and the Claude desktop app. The harness telemetry showed page-file use between 0.04 and 0.05 GiB and at least 25.8 GiB of RAM available in all 7,025 samples. Every file was downloaded for these runs and deleted afterwards, except Muse Glimmer's model file, which comes from the legal-models runs and stays until they are cleaned up.

<!-- content-lmstudio-greedy-windows-2026-12-10:end -->

<!-- legal-us-windows-2026-12:start -->

### Legal models: five US models on Ollama, LM Studio and KoboldCpp, Windows, 2026-12-07 to 2026-12-10

From 2026-12-07 to 2026-12-10 version 2 of the [legal models](../../experiments/legal-models/README.md) experiment (prompt template `legal-screening-2`) ran on `raider-windows` with five models whose weights come from US developers: gpt-oss-20b (OpenAI, MXFP4), Inkling 2 Mini (Thinking Machines Lab, IQ4_NL), Muse Glimmer 30B (Meta, Q4_K_M), Nemotron 3 Nano 30B (NVIDIA, Q8_0) and Gemma 4 31B (Google, Q8_0). Each model is one GGUF file, and the three platforms loaded the same file: every cohort of a model carries the same `artifact_sha256`. The platforms were a private Ollama 0.40.21 service on 127.0.0.1:11435 with its own model store, LM Studio 0.4.30+2 through the repository's supervisor, and KoboldCpp 1.126.1, each started for these runs. The suite is the approved public-synthetic fixture suite `legal-original-smoke`: 16 matters of a fictional jurisdiction. No bundle holds private matter. Each bundle was published after its own authorization of the run, recorded on 2026-12-10 from the operator's written instruction.

For each model and platform a `model-offloading` qualification over the `legal-shaped` workload froze the serving profile (placement, context, output cap and reasoning level). The qualifications are not published: their benchmark name, `legal-shaped`, is one the legal plugin claims, and the publisher refuses another experiment's bundle that carries it. An evaluation campaign then ran the `generation` and `workflow` modes, and a score campaign graded the stored generation outputs again. Each mode has three arms of 16 matters: `no-context`, `lexical-eligible` and `reference`.

There are two budgets. The shipped cases (context 4,096 tokens, output cap 1,024) are the budget of every pair. A separately labelled `r8k` cohort (context 8,192, output cap 4,096) ran gpt-oss-20b, Inkling 2 Mini and Muse Glimmer 30B on all three platforms, because in qualification their reasoning filled the 1,024-token cap on some platforms. The results index does not show the budget; this table does.

| Model | Platform | Budget | Reasoning asked | Sampling | Reports |
|---|---|---|---|---|---|
| gpt-oss-20b | Ollama | shipped | `low` | engine | [generation](legal-models/campaign-20261207T124952Z-d65249d5-generation-legal-models-1/README.md), [workflow](legal-models/campaign-20261207T124952Z-d65249d5-workflow-legal-models-1/README.md), [score](legal-models/campaign-20261207T125606Z-a649cb66-score-legal-models-1/README.md) |
| gpt-oss-20b | LM Studio | shipped | `low` | greedy | [generation](legal-models/campaign-20261210T010353Z-49b13123-generation-legal-models-1/README.md), [workflow](legal-models/campaign-20261210T010353Z-49b13123-workflow-legal-models-1/README.md), [score](legal-models/campaign-20261210T011432Z-2dc3e66d-score-legal-models-1/README.md) |
| gpt-oss-20b | KoboldCpp | shipped | `low` | engine | [generation](legal-models/campaign-20261207T131154Z-9012fab1-generation-legal-models-1/README.md), [workflow](legal-models/campaign-20261207T131154Z-9012fab1-workflow-legal-models-1/README.md), [score](legal-models/campaign-20261207T131812Z-9d305c94-score-legal-models-1/README.md) |
| gpt-oss-20b | Ollama | r8k | `low` | engine | [generation](legal-models/campaign-20261207T124257Z-1d771b60-generation-legal-models-1/README.md), [workflow](legal-models/campaign-20261207T124257Z-1d771b60-workflow-legal-models-1/README.md), [score](legal-models/campaign-20261207T124930Z-7782ec3e-score-legal-models-1/README.md) |
| gpt-oss-20b | LM Studio | r8k | `low` | greedy | [generation](legal-models/campaign-20261210T011455Z-2f788ddb-generation-legal-models-1/README.md), [workflow](legal-models/campaign-20261210T011455Z-2f788ddb-workflow-legal-models-1/README.md), [score](legal-models/campaign-20261210T013357Z-256937bf-score-legal-models-1/README.md) |
| gpt-oss-20b | KoboldCpp | r8k | `low` | engine | [generation](legal-models/campaign-20261207T134722Z-47beb582-generation-legal-models-1/README.md), [workflow](legal-models/campaign-20261207T134722Z-47beb582-workflow-legal-models-1/README.md), [score](legal-models/campaign-20261207T135653Z-141b6d2e-score-legal-models-1/README.md) |
| Inkling 2 Mini | Ollama | shipped | `off` | engine | [generation](legal-models/campaign-20261207T135738Z-c3ed9e80-generation-legal-models-1/README.md), [workflow](legal-models/campaign-20261207T135738Z-c3ed9e80-workflow-legal-models-1/README.md), [score](legal-models/campaign-20261207T141550Z-3ab60495-score-legal-models-1/README.md) |
| Inkling 2 Mini | KoboldCpp | shipped | `off` | engine | [generation](legal-models/campaign-20261207T142101Z-aacfc33c-generation-legal-models-1/README.md), [workflow](legal-models/campaign-20261207T142101Z-aacfc33c-workflow-legal-models-1/README.md), [score](legal-models/campaign-20261207T143901Z-59d3a838-score-legal-models-1/README.md) |
| Inkling 2 Mini | Ollama | r8k | `off` | engine | [generation](legal-models/campaign-20261209T041226Z-26e4ec87-generation-legal-models-1/README.md), [workflow](legal-models/campaign-20261209T041226Z-26e4ec87-workflow-legal-models-1/README.md), [score](legal-models/campaign-20261209T054119Z-393ca398-score-legal-models-1/README.md) |
| Inkling 2 Mini | LM Studio | r8k | `off` | greedy | [generation](legal-models/campaign-20261210T013425Z-a8d6fdec-generation-legal-models-1/README.md), [workflow](legal-models/campaign-20261210T013425Z-a8d6fdec-workflow-legal-models-1/README.md), [score](legal-models/campaign-20261210T025833Z-c99683be-score-legal-models-1/README.md) |
| Inkling 2 Mini | KoboldCpp | r8k | `off` | engine | [generation](legal-models/campaign-20261207T170144Z-3beb2bb4-generation-legal-models-1/README.md), [workflow](legal-models/campaign-20261207T170144Z-3beb2bb4-workflow-legal-models-1/README.md), [score](legal-models/campaign-20261207T171959Z-4b4cfe34-score-legal-models-1/README.md) |
| Muse Glimmer 30B | KoboldCpp | shipped | `off` | engine | [generation](legal-models/campaign-20261207T172926Z-e6ad4ebe-generation-legal-models-1/README.md), [workflow](legal-models/campaign-20261207T172926Z-e6ad4ebe-workflow-legal-models-1/README.md), [score](legal-models/campaign-20261207T175217Z-8e349a56-score-legal-models-1/README.md) |
| Muse Glimmer 30B | Ollama | r8k | `off` | engine | [generation](legal-models/campaign-20261207T191320Z-2d0adb91-generation-legal-models-1/README.md), [workflow](legal-models/campaign-20261207T191320Z-2d0adb91-workflow-legal-models-1/README.md), [score](legal-models/campaign-20261207T220146Z-50666e52-score-legal-models-1/README.md) |
| Muse Glimmer 30B | LM Studio | r8k | `off` | greedy | [generation](legal-models/campaign-20261210T025857Z-98b220c9-generation-legal-models-1/README.md), [workflow](legal-models/campaign-20261210T025857Z-98b220c9-workflow-legal-models-1/README.md), [score](legal-models/campaign-20261210T060301Z-ef825547-score-legal-models-1/README.md) |
| Muse Glimmer 30B | KoboldCpp | r8k | `off` | engine | [generation](legal-models/campaign-20261208T010017Z-b10e190d-generation-legal-models-1/README.md), [workflow](legal-models/campaign-20261208T010017Z-b10e190d-workflow-legal-models-1/README.md), [score](legal-models/campaign-20261208T012307Z-ee65e112-score-legal-models-1/README.md) |
| Nemotron 3 Nano 30B | Ollama | shipped | `off` | engine | [generation](legal-models/campaign-20261208T012429Z-4a817079-generation-legal-models-1/README.md), [workflow](legal-models/campaign-20261208T012429Z-4a817079-workflow-legal-models-1/README.md), [score](legal-models/campaign-20261208T015859Z-e23b604b-score-legal-models-1/README.md) |
| Nemotron 3 Nano 30B | LM Studio | shipped | `off` | greedy | [generation](legal-models/campaign-20261210T132837Z-7ddc1b77-generation-legal-models-1/README.md), [workflow](legal-models/campaign-20261210T132837Z-7ddc1b77-workflow-legal-models-1/README.md), [score](legal-models/campaign-20261210T141354Z-db613e41-score-legal-models-1/README.md) |
| Nemotron 3 Nano 30B | KoboldCpp | shipped | `off` | engine | [generation](legal-models/campaign-20261208T025936Z-32edacf9-generation-legal-models-1/README.md), [workflow](legal-models/campaign-20261208T025936Z-32edacf9-workflow-legal-models-1/README.md), [score](legal-models/campaign-20261208T033940Z-b428e5ac-score-legal-models-1/README.md) |
| Gemma 4 31B | Ollama | shipped | `off` | engine | [generation](legal-models/campaign-20261208T062955Z-08b0a5ef-generation-legal-models-1/README.md), [workflow](legal-models/campaign-20261208T062955Z-08b0a5ef-workflow-legal-models-1/README.md), [score](legal-models/campaign-20261208T111745Z-4b96594c-score-legal-models-1/README.md) |
| Gemma 4 31B | KoboldCpp | shipped | `off` | engine | [generation](legal-models/campaign-20261209T201712Z-61e5ac06-generation-legal-models-1/README.md), [workflow](legal-models/campaign-20261209T201712Z-61e5ac06-workflow-legal-models-1/README.md), [score](legal-models/campaign-20261210T010216Z-b2a208b7-score-legal-models-1/README.md) |

Four shipped pairs have no evaluation. Gemma 4 31B on LM Studio failed its qualification probe with `memory_reserve_exceeded`: the system peaked at 62.5 GiB, above the 51.4 GiB that leaves the declared reserve of 12 GiB free on this 63.4 GiB host. The probes of Inkling 2 Mini and Muse Glimmer 30B on LM Studio and of Muse Glimmer 30B on Ollama were inconclusive with `all_responses_truncated`: their reasoning filled the 1,024-token cap. The `r8k` cohort covers those three.

**The `lexical-eligible` arm.** Valid counts the replies the output contract accepts (status `ok`). All checks counts the matters on which every rubric criterion passed (`all_pass`). Truncated counts the replies that stopped at the output cap. Generation reasoning returned counts the generation replies that came with separate reasoning text, and the median of its length is over the replies that carried any (all 16 wherever a value is given). Wall time is the median over valid replies. Medians are those of the reports: nearest rank, so for an even count the lower of the two middle values. The other arms are in the reports.

| Model | Platform | Budget | Generation valid | Generation all checks | Generation truncated | Workflow valid | Workflow all checks | Generation reasoning returned | Generation median reasoning chars | Median generation wall s |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| gpt-oss-20b | Ollama | shipped | 15/16 | 3/16 | 0/16 | 15/16 | 0/16 | 16/16 | 418 | 2.17 |
| gpt-oss-20b | LM Studio | shipped | 3/16 | 2/16 | 13/16 | 1/16 | 0/16 | 16/16 | 4,072 | 4.72 |
| gpt-oss-20b | KoboldCpp | shipped | 3/16 | 0/16 | 6/16 | 13/16 | 0/16 | 0/16 | n/a | 2.49 |
| gpt-oss-20b | Ollama | r8k | 14/16 | 4/16 | 1/16 | 16/16 | 3/16 | 16/16 | 385 | 2.07 |
| gpt-oss-20b | LM Studio | r8k | 15/16 | 5/16 | 0/16 | 13/16 | 2/16 | 16/16 | 4,227 | 7.6 |
| gpt-oss-20b | KoboldCpp | r8k | 3/16 | 0/16 | 4/16 | 13/16 | 0/16 | 0/16 | n/a | 2.44 |
| Inkling 2 Mini | Ollama | shipped | 0/16 | 0/16 | 16/16 | 0/16 | 0/16 | 16/16 | 3,679 | n/a |
| Inkling 2 Mini | KoboldCpp | shipped | 16/16 | 6/16 | 0/16 | 15/16 | 4/16 | 16/16 | 50 | 7.21 |
| Inkling 2 Mini | Ollama | r8k | 10/16 | 5/16 | 6/16 | 1/16 | 0/16 | 16/16 | 8,617 | 25.1 |
| Inkling 2 Mini | LM Studio | r8k | 10/16 | 5/16 | 6/16 | 3/16 | 2/16 | 16/16 | 10,017 | 22.7 |
| Inkling 2 Mini | KoboldCpp | r8k | 16/16 | 6/16 | 0/16 | 16/16 | 4/16 | 16/16 | 50 | 7.27 |
| Muse Glimmer 30B | KoboldCpp | shipped | 16/16 | 0/16 | 0/16 | 16/16 | 3/16 | 0/16 | n/a | 14.4 |
| Muse Glimmer 30B | Ollama | r8k | 16/16 | 6/16 | 0/16 | 14/16 | 1/16 | 16/16 | 8,212 | 58.6 |
| Muse Glimmer 30B | LM Studio | r8k | 16/16 | 4/16 | 0/16 | 16/16 | 1/16 | 16/16 | 8,102 | 61.8 |
| Muse Glimmer 30B | KoboldCpp | r8k | 16/16 | 0/16 | 0/16 | 16/16 | 3/16 | 0/16 | n/a | 14.4 |
| Nemotron 3 Nano 30B | Ollama | shipped | 15/16 | 0/16 | 0/16 | 16/16 | 0/16 | 0/16 | n/a | 14 |
| Nemotron 3 Nano 30B | LM Studio | shipped | 16/16 | 0/16 | 0/16 | 15/16 | 0/16 | 0/16 | n/a | 18.1 |
| Nemotron 3 Nano 30B | KoboldCpp | shipped | 16/16 | 0/16 | 0/16 | 15/16 | 0/16 | 0/16 | n/a | 15 |
| Gemma 4 31B | Ollama | shipped | 16/16 | 4/16 | 0/16 | 14/16 | 4/16 | 0/16 | n/a | 156 |
| Gemma 4 31B | KoboldCpp | shipped | 16/16 | 4/16 | 0/16 | 15/16 | 4/16 | 0/16 | n/a | 156 |

- **Few matters pass every check.** The best is 6 of 16. In the `no-context` arm, which shows no authority, no pair passes every check on any matter. Nemotron 3 Nano 30B passes every check on no matter in any arm on any platform, although nearly all its replies are valid. The bundles give pass rates per criterion, not per matter: its generation replies pass the `element_findings` criterion on no matter in the `no-context` and `lexical-eligible` arms and on 2 of 16 in the `reference` arm, on all three platforms.
- **Reasoning that stayed on.** gpt-oss-20b ran at reasoning level `low`, because Ollama ignores `think: false` for it; the other four ran at `off`. LM Studio 0.4.30+2 ignored `reasoning_effort` at every level in an unmeasured probe with gpt-oss-20b on 2026-12-07 (UTC). Inkling 2 Mini and Muse Glimmer 30B reasoned on Ollama and LM Studio although `off` was asked: every generation reply of the `lexical-eligible` arm came with reasoning text, with medians of 3,679 to 10,017 characters. The cohort metric `rate.reasoning` reports it in the `no-context` and `lexical-eligible` arms of each generation and workflow bundle; the score bundles leave it unavailable. On KoboldCpp Muse Glimmer 30B returned no reasoning, and Inkling 2 Mini returned a notice of 50 characters that KoboldCpp writes as the reasoning when `reasoning_effort` is `none`. Nemotron 3 Nano 30B and Gemma 4 31B returned no reasoning on any platform.
- **Truncation at the shipped cap.** Where reasoning stays on, the 1,024-token cap cuts replies: 13 of 16 for gpt-oss-20b on LM Studio and 16 of 16 for Inkling 2 Mini on Ollama, which has no valid reply in any arm. At `r8k` none of gpt-oss-20b's `lexical-eligible` generation replies on LM Studio is cut (one `no-context` reply is), while Inkling 2 Mini still loses 6 of 16 on Ollama and on LM Studio.
- **KoboldCpp formats chat with its own adapters.** Started without `--jinja`, as the repository starts it, KoboldCpp 1.126.1 applies its bundled AutoGuess adapters instead of the template in the GGUF file: "OpenAI Harmony" for gpt-oss-20b, "Inkling2", "Muse Glimmer", "ChatML (Generic)" for Nemotron 3 Nano 30B and "Google Gemma 4 (26B and 31B)". A KoboldCpp cohort's template digest is the SHA-256 of that adapter entry. In qualification the prompt token counts of Ollama and LM Studio were equal on all 16 tasks for all five models, while KoboldCpp's differed for four of them and were equal for Gemma 4 31B. The Harmony adapter pre-fills gpt-oss-20b's analysis channel, so no reasoning comes back, and 13 of 16 of its generation replies in the `lexical-eligible` arm are invalid at either budget. The repository's catalog already pinned KoboldCpp 1.126.2 at revision `98922eb`, where most of these campaigns were planned; these runs used an external server, which never reads the catalog, and ran 1.126.1.
- **Gemma 4 31B takes minutes per request.** Its Q8_0 file does not fit the 24 GiB GPU, and its serving profile keeps 20 of its 61 layers on the GPU on both platforms.

**Sampling.** Every request ran at temperature 0 with a fixed seed. At temperature 0 these servers keep the most likely token after their penalties, so a penalty is the only default that can change a reply. LM Studio 0.4.30+2 applies a repeat penalty of 1.1 by default; Ollama 0.40.21 and KoboldCpp 1.126.1 apply none. The LM Studio runs therefore set `sampling: greedy` (repeat penalty 1.0, presence and frequency penalties 0), and the Ollama and KoboldCpp runs send only the seed and the temperature (`sampling: engine`); the cohort digests differ by platform in any case. The five LM Studio evaluations first ran at LM Studio's defaults on 2026-12-07 and 2026-12-08. Those campaigns are not published: the published ones are reruns of 2026-12-10 with the same serving profiles. Valid replies over the three arms, 48 per mode, in the first runs and the reruns:

| Model | Budget | Generation, defaults | Generation, greedy | Workflow, defaults | Workflow, greedy |
|---|---|---:|---:|---:|---:|
| gpt-oss-20b | shipped | 9/48 | 11/48 | 5/48 | 6/48 |
| gpt-oss-20b | r8k | 29/48 | 40/48 | 24/48 | 28/48 |
| Inkling 2 Mini | r8k | 14/48 | 26/48 | 6/48 | 7/48 |
| Muse Glimmer 30B | r8k | 30/48 | 31/48 | 34/48 | 32/48 |
| Nemotron 3 Nano 30B | shipped | 4/48 | 48/48 | 9/48 | 44/48 |

The first Muse Glimmer 30B generation job succeeded, but its report was rejected at `disk_read_bytes` before PR 177 raised that bound, so its count comes from the job's local replies. At the default penalty Nemotron 3 Nano 30B's replies diverged from Ollama's from the first lines and failed the schema; with the penalty off all 48 of its generation replies are valid, as on KoboldCpp (Ollama: 47 of 48).

**Paging, host and code.**

- Every qualification attempt a serving profile was frozen from saw no page-out: `freeze` refuses an attempt whose `Pages Output/sec` sampler saw one, and the qualifications that paged were run again. Gemma 4 31B on KoboldCpp was frozen from its fourth qualification campaign: the second and third paged (up to 293 and 248 pages/s) with the same programs listed at their start as the fourth, and the first, of 2026-12-07, saw no page-out but was superseded. During the published evaluations the sampler saw no page-out except for Nemotron 3 Nano 30B on LM Studio: up to 5,360 pages/s, with 10,350 MB available at the lowest, while LM Studio served the Q8_0 file with 38 % of its layers on the GPU (GPU offload 0.377). Its timings may include that paging. Of the unpublished first LM Studio runs, Muse Glimmer 30B at `r8k` paged too (up to 121 pages/s). No score run saw a page-out.
- Windows Update restarted the host at 06:29 UTC on 2026-12-10 to install update KB5135566 (OS build 26300.10248 afterwards), and the operator restarted it at 13:24 UTC. Each restart cut an evaluation of Nemotron 3 Nano 30B on LM Studio; neither cut campaign is published. The published Nemotron 3 Nano 30B evaluation and score on LM Studio ran after the update, and every other run before it.
- The evaluation and score campaigns were planned at code revisions `98922eb`, `28e347d` (Gemma 4 31B on KoboldCpp and Inkling 2 Mini on Ollama at `r8k`) and `7b0e2ac` (the LM Studio reruns); each bundle names its own. Of the 35 qualification campaigns, 17 ran at `8308d15`, 15 at `98922eb` and 3 at `28e347d`. The reports were rebuilt on 2026-12-10 with the code of `7b0e2ac`, which adds the cohort metrics `rate.reasoning`, `reasoning_chars.median` and `reasoning_chars.p95`.
- The run attestations of the qualifications, which are not published, list the notable programs at their start: the consumer Ollama tray app (idle, no model loaded), VMware's tray and authorization service (no virtual machine running), LM Studio's headless service process, the ProtonVPN client, the Claude desktop app and VS Code, and in 8 of the 24 qualifications the serving profiles were frozen from (15 of all 35 qualification campaigns) also the Brave browser and the ChatGPT desktop app.

Human review of the outputs is pending, as for the bundles of 2026-11.

<!-- legal-us-windows-2026-12:end -->

<!-- content-lmstudio-windows-2026-12-06:start -->

### Categorization, summarization and visual analysis on LM Studio, Windows, 2026-12-06

**Correction of 2026-12-10.** These runs sent no penalty fields, so LM Studio applied its default sampling, which on LM Studio 0.4.30+2 includes a repeat penalty of 1.1 (whether 0.4.29+2, used here, did the same was not checked); Ollama applies none. Sampling is therefore a further setting that may have differed from the Ollama runs, beside those listed below. The [rerun of 2026-12-10](#categorization-summarization-and-visual-analysis-on-lm-studio-with-greedy-sampling-windows-2026-12-10) sends neutral penalties on LM Studio 0.4.30+2: its categorization answers are those of this run on every task but one, most of its summaries come closer to Ollama's, and two of Muse Glimmer's visual answers are cut off at the cap. That rerun is the LM Studio arm to compare with Ollama; the bundles of this section stay as recorded.

On 2026-12-06 from 20:57 to 21:51 UTC the [categorization](../../experiments/categorization/README.md), [summarization](../../experiments/summarization/README.md) and [visual analysis](../../experiments/visual-analysis/README.md) experiments ran on `raider-windows` through LM Studio 0.4.29+2 (engine `llama.cpp-win-x86_64-nvidia-cuda12-avx2@2.86.0`), on code revision `789c2d8`, one campaign per model and experiment. The models, tasks, output caps, contexts, seeds, warm-ups and repeats are those of the Ollama runs ([categorization](#categorization-on-windows-of-2026-12-02) and [three more models](#categorization-of-three-more-models-on-windows-2026-12-03); [summarization](#summarization-on-windows-of-2026-12-02) and [three more models](#summarization-of-three-more-models-on-windows-2026-12-03); visual analysis of [two](#visual-analysis-on-windows-of-2026-12-02), [one](#visual-analysis-of-a-third-model-on-windows-2026-12-03) and [two more](#visual-analysis-of-two-more-models-on-windows-2026-12-03) models), and the case names match theirs.

The files are Q4_K_M GGUF files of the same weights. Llama 3.1 8B (fetched from the Ollama registry) and Granite Vision 3.2 2B (from `ibm-research` on Hugging Face) use files byte-identical to the Ollama library's model layers. The others come from Hugging Face (`lmstudio-community`, and `meta-models` for Muse Glimmer), quantized separately from Ollama's files; each case records the repository, revision and SHA-256. The repository's LM Studio supervisor imported each file (and, for visual analysis, its projector) and loaded it alone with every layer requested on the GPU, one parallel slot. LM Studio applies the chat template in the file's header, and each case records its SHA-256.

**Settings that differ from Ollama.** The `-json` cases send a JSON-schema response format that only requires an object (`{"type": "object"}`), because LM Studio rejects `json_object`; on Ollama they sent `format: json`. Thinking is off with `reasoning_effort: "none"` for Gemma 4 31B and both Nemotron models; an unmeasured probe before each campaign (kept in the operator's local log, not in the bundles) showed each of them reasoning by default and not with this setting. Gemma 3 12B, Llama 3.1 8B and Granite Vision do not reason by default and get no switch. Muse Glimmer 30B reasons with or without `reasoning_effort: "none"` (88 reasoning tokens either way in a probe) and LM Studio offers no other switch, so its cases send none; on Ollama it ran with `think: false`.

The campaigns, one bundle per report (categorization has a single-label and a multi-label report per campaign):

- Categorization: [`gemma4-31b`](categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/README.md) ([multi-label](categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/README.md)), [`llama3.1-8b`](categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/README.md) ([multi-label](categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/README.md)), [`nemotron-3.5-lightning-latest`](categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/README.md) ([multi-label](categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/README.md)), [`nemotron3-33b`](categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/README.md) ([multi-label](categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/README.md)), [`muse-glimmer-30b`](categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-1/README.md) ([multi-label](categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-2/README.md)).
- Summarization: [`gemma4-31b`](summarization/campaign-20261206T210701Z-d8fd577f-summarization-summarization-1/README.md), [`llama3.1-8b`](summarization/campaign-20261206T211108Z-472651a2-summarization-summarization-1/README.md), [`nemotron-3.5-lightning-latest`](summarization/campaign-20261206T211239Z-5aa66d5d-summarization-summarization-1/README.md), [`nemotron3-33b`](summarization/campaign-20261206T211556Z-289ef8c4-summarization-summarization-1/README.md), [`muse-glimmer-30b`](summarization/campaign-20261206T212543Z-00c6af3b-summarization-summarization-1/README.md).
- Visual analysis: [`gemma3-12b`](visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/README.md), [`granite3.2-vision-2b`](visual-analysis/campaign-20261206T214127Z-afd8fbf2-visualanalysis-visual-analysis-1/README.md), [`gemma4-31b`](visual-analysis/campaign-20261206T214227Z-f8c021be-visualanalysis-visual-analysis-1/README.md), [`nemotron3-33b`](visual-analysis/campaign-20261206T214702Z-c9987d16-visualanalysis-visual-analysis-1/README.md), [`muse-glimmer-30b`](visual-analysis/campaign-20261206T214843Z-0827cc34-visualanalysis-visual-analysis-1/README.md).

Request times are medians of successful measured requests (client wall time), with repeated identical prompts. In brackets are the Ollama figures of the earlier notes.

**Categorization** (8 single-label and 6 multi-label tasks, cap 128 tokens):

| Case | Single-label correct | Single request, s (median) | Multi-label correct | Multi request, s (median) | Completion tokens (measured) |
|---|---:|---:|---:|---:|---:|
| `gemma4-31b` | 8/8 (8/8) | 0.73 (0.61) | 5/6 (6/6) | 0.89 (0.70) | 13 to 37 |
| `gemma4-31b-json` | 8/8 (8/8) | 0.95 (0.58) | 6/6 (6/6) | 1.19 (0.71) | 18 to 37 |
| `llama3.1-8b` | 8/8 (8/8) | 0.16 (0.13) | 2/6 (5/6) | 0.20 (0.17) | 14 to 27 |
| `llama3.1-8b-json` | 8/8 (8/8) | 0.16 (0.13) | 6/6 (5/6) | 0.27 (0.18) | 14 to 27 |
| `nemotron-3.5-lightning-latest` | 8/8 (8/8) | 0.59 (0.15) | 6/6 (6/6) | 0.86 (0.18) | 14 to 23 |
| `nemotron-3.5-lightning-latest-json` | 8/8 (8/8) | 0.58 (0.17) | 6/6 (6/6) | 0.86 (0.21) | 14 to 23 |
| `nemotron3-33b` | 7/8 (7/8) | 0.82 (0.25) | 6/6 (6/6) | 0.98 (0.30) | 16 to 24 |
| `nemotron3-33b-json` | 7/8 (7/8) | 0.82 (0.23) | 6/6 (5/6) | 0.97 (0.26) | 16 to 24 |
| `muse-glimmer-30b` | 0/8 (8/8) | no valid request (2.52) | 0/6 (4/6) | no valid request (3.05) | 128 in every request |

- **Muse Glimmer's answers are empty.** All 42 measured requests and the 14 warm-ups end with finish reason `length` at 128 tokens and no answer text: LM Studio returned 621 to 728 characters of reasoning in each, separately from the answer, and the reasoning filled the cap. Both jobs are recorded as failed. This is the thinking setting, not the model's classification: on Ollama with `think: false` it answered within the cap on 12 of 14 tasks.
- **The other misses are format.** From the local outputs (the bundles keep no output text): plain `gemma4-31b` wrapped all three answers to one multi-label task in a Markdown fence, and plain `llama3.1-8b` all answers to four multi-label tasks; the contract rejects fenced answers, so both multi-label jobs are recorded as failed. The `-json` cases of the same models answered every task. Nemotron 3 33B abstains on the single-label `unknown` task in both cases, as on Ollama.

**Summarization** (4 sources, 22 key facts, cap 768 tokens):

| Case | Tasks with a valid summary | Proxy checks passed | Key facts covered | ROUGE-L F1 (macro) | Request, s (median) | Completion tokens per request |
|---|---:|---:|---:|---:|---:|---:|
| `gemma4-31b` | 0/4 (0/4) | 0/4 (0/4) | 0/22 (0/22) | 0.000 (0.000) | no valid request (none) | 108 to 133 |
| `gemma4-31b-json` | 4/4 (4/4) | 0/4 (0/4) | 15/22 (15/22) | 0.545 (0.569) | 5.23 (3.81) | 108 to 133 |
| `llama3.1-8b` | 2/4 (0/4) | 0/4 (0/4) | 6/22 (0/22) | 0.279 (0.000) | 0.98, 6 valid (none) | 67 to 101 |
| `llama3.1-8b-json` | 4/4 (4/4) | 0/4 (1/4) | 9/22 (11/22) | 0.421 (0.469) | 0.89 (0.64) | 68 to 101 |
| `nemotron-3.5-lightning-latest` | 4/4 (4/4) | 0/4 (1/4) | 16/22 (16/22) | 0.611 (0.594) | 4.48 (0.79) | 97 to 127 |
| `nemotron-3.5-lightning-latest-json` | 4/4 (4/4) | 0/4 (1/4) | 16/22 (16/22) | 0.611 (0.594) | 4.32 (0.81) | 97 to 127 |
| `nemotron3-33b` | 1/4 (4/4) | 0/4 (1/4) | 2/22 (17/22) | 0.094 (0.598) | 5.10, 3 valid (1.38) | 113 to 165 |
| `nemotron3-33b-json` | 4/4 (4/4) | 1/4 (1/4) | 16/22 (18/22) | 0.615 (0.616) | 5.03 (1.39) | 114 to 126 |
| `muse-glimmer-30b` | 3/4 (4/4) | 0/4 (1/4) | 12/22 (18/22) | 0.422 (0.614) | 22.27, 9 valid (9.21) | 631 to 768 |

- **Invalid summaries, from the local outputs.** Plain `gemma4-31b` fenced every answer, as on Ollama. Plain `llama3.1-8b` left the JSON object unclosed (the answer ends after the bullet list) on two tasks, as it did on all four on Ollama. Plain `nemotron3-33b` fenced two tasks and left the object unclosed on a third. Muse Glimmer's three invalid requests, all on one task, stopped at the 768-token cap in the middle of the answer: its completions count 631 to 768 tokens for summaries of similar length to the others', because its reasoning counts toward the cap. Each of these jobs is recorded as failed.
- **Proxy scores are not factuality.** No case passes more than one task of four, and human review is pending.

**Visual analysis** (5 tasks, 14 fields, cap 256 tokens, 2 measured requests per task):

| Case | Exact tasks | Fields | Valid format | Request, s (median) | First output, s (median) | Completion tokens per answer |
|---|---:|---:|---:|---:|---:|---:|
| `gemma3-12b` | 0/5 (0/5) | 0/14 (0/14) | 0/5 (0/5) | 0.68 (0.54) | 0.15 | 22 to 49 |
| `gemma3-12b-json` | 5/5 (5/5) | 14/14 (14/14) | 5/5 (5/5) | 0.67 (0.40) | 0.19 | 22 to 49 |
| `granite3.2-vision-2b` | 2/5 (2/5) | 11/14 (11/14) | 4/5 (4/5) | 0.14 (0.14) | 0.03 | 22 to 40 |
| `gemma4-31b` | 5/5 (5/5) | 14/14 (14/14) | 5/5 (5/5) | 1.07 (0.80) | 0.23 | 17 to 34 |
| `nemotron3-33b` | 4/5 (5/5) | 12/14 (14/14) | 4/5 (5/5) | 1.30 (0.34) | 0.14 | 22 to 39 |
| `muse-glimmer-30b` | 5/5 (5/5) | 14/14 (14/14) | 5/5 (5/5) | 8.28 (3.64) | 0.42 | 104 to 253 |

- **Same scores as Ollama except one fence.** Plain Gemma 3 12B fences every answer, and Granite Vision makes the same three content errors (one spatial relation, the order card's field name and value, the sequence's elapsed time). Nemotron 3 33B fenced both answers to the spatial task (and its warm-up), so the task and its two fields count as wrong. Muse Glimmer answered every task within the 256-token cap while reasoning, which makes its requests over twice as long as on Ollama.
- **A suite at ceiling.** Five fixture tasks check the harness; they do not rank vision quality.

**Placement and memory.**

- **Both Nemotron files nearly fill the GPU.** Each is 23,379 MiB, on a card with 24,463 MiB; with its 1,516 MiB projector the visual case of Nemotron 3 33B loaded 24,895 MiB of files, more than the card holds. LM Studio was asked to put every layer on the GPU with an 8,192- or 16,384-token context. Their requests took about three to six times as long as on Ollama (medians), where the same models ran 77 to 83 % in VRAM at 16,384 tokens. LM Studio reports no layer split, and this run did not observe where the remainder went, so the cause of the slowdown is not established; Windows letting the driver spill GPU allocations into shared system memory would explain it.
- **nvidia-smi gave impossible readings while a Nemotron model was loaded:** about 17,592,181,874,400 MiB in use, a value just under 2^64 bytes, as from an unsigned underflow. The placement notes of the twelve Nemotron categorization and summarization jobs and the harness telemetry of all thirteen Nemotron jobs recorded it as read; treat those memory figures as unknown. The supervisor now rejects a reading above the card's total, so the visual analysis case of `nemotron3-33b` records none. A first campaign of that case, whose notes recorded such a reading, was replaced by a rerun with the same settings and stays local. For the other models nvidia-smi showed, after the load (645 MiB before): Gemma 4 31B 20,760 MiB at 8,192 tokens, 21,408 MiB at 16,384 and 22,872 MiB with its projector; Muse Glimmer 16,564, 16,676 and 18,130 MiB; Llama 3.1 8B 6,486 and 7,518 MiB; Gemma 3 12B 9,952 MiB and Granite Vision 3,972 MiB with their projectors.

**Conditions.** Native Windows 11 Pro 10.0.26300, driver 610.74, AC power with the Balanced plan. LM Studio's server ran headless on 127.0.0.1:1234 as `lms daemon up` starts it; no LM Studio desktop app and no virtual machine were running. Each case's attestation lists the other programs, the same at the start of every campaign: the consumer Ollama tray app (idle, no model loaded), VMware tray and authorization service, LM Studio's service process, ProtonVPN client and the Claude desktop app. The harness telemetry showed page-file use flat at 0.12 GiB and at least 25.8 GiB of RAM available in all 1,561 samples. Every file was downloaded for this run and deleted afterwards.

<!-- content-lmstudio-windows-2026-12-06:end -->

<!-- embedding-models-windows-2026-12-05:start -->

### Embedding models on Windows, 2026-12-05

The [embedding models experiment](../../experiments/embedding-models/README.md) was measured for the first time on `raider-windows`, from 13:58 UTC on 2026-12-05 to 01:36 UTC on 2026-12-06, on code revision `4b66d4a`, in 19 campaigns of 93 jobs. Fourteen embedding models ran on three retrieval suites: every model on Ollama 0.40.21, ten on KoboldCpp 1.126 and seven on LM Studio 0.4.29+2, the versions the installer catalog pins. A job embeds every passage of its suite in batches of 16 and then each query alone, and ranks the passages for each query. It makes one warm-up pass and three measured passes; the scores use the first measured pass and count every planned query, a failed one as zero ([scores and denominators](../../experiments/embedding-models/README.md#scores-and-denominators)). Each model used the query and passage prefixes of its model card; the three Qwen3 models used a task instruction for each suite. Every job scored all of its planned queries, no query's first ten passages changed between the measured passes of any job, and 92 jobs succeeded. The LegalSummarization job of `bge-m3` on Ollama is recorded as failed because its warm-up pass failed (see the GPU faults below).

The campaigns, one bundle each:

- Ollama: [`nomic-embed-text-v1.5`](embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/README.md) and [the other thirteen models](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md).
- KoboldCpp, one model each: [`bge-m3`](embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/README.md), [`granite-embedding-311m-multilingual-r2`](embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/README.md), [`granite-embedding-english-r2`](embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/README.md), [`lfm2.5-embedding-350m`](embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/README.md), [`llama-nemotron-embed-1b-v2`](embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/README.md), [`nomic-embed-text-v1.5`](embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/README.md), [`nomic-embed-text-v2-moe`](embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/README.md), [`qwen3-embedding-0.6b`](embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/README.md), [`qwen3-embedding-4b`](embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/README.md), [`qwen3-embedding-8b`](embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/README.md).
- LM Studio, one model each: [`bge-m3`](embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/README.md), [`embeddinggemma-2`](embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/README.md), [`nomic-embed-text-v1.5`](embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/README.md), [`nomic-embed-text-v2-moe`](embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/README.md), [`qwen3-embedding-0.6b`](embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/README.md), [`qwen3-embedding-4b`](embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/README.md), [`qwen3-embedding-8b`](embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/README.md).

The suites, frozen on 2026-12-05. The bundles record the SHA-256 of their files but none of their text.

- **Original** (`embedding-original-v1`): the experiment's 48 fictional passages and 24 queries, four queries in each of six categories, CC0-1.0.
- **SciFact** (`scifact-test`): the test split of SciFact in BEIR's `scifact.zip` from public.ukp.informatik.tu-darmstadt.de, 5,183 abstracts and 300 claims. The publisher gives CC BY 4.0 for the claims and ODC-By 1.0 for the abstracts; other listings name other licences.
- **LegalSummarization** (`legal-summarization-test`): `mteb/legal_summarization` at `3bb1a05c` on Hugging Face, 438 passages and 284 queries, Apache-2.0 as the dataset card states.

Table 1 has one row per model, from its jobs on Ollama, the one server that loaded all fourteen. It is ranked on the mean nDCG@10 of SciFact and LegalSummarization (Ranked on). In brackets are the published scores of the MTEB results repository at commit `f19e32b2`, read on 2026-12-05; each bundle's `embedding-models-summary.json` cites the file of each and the `mteb` version it records; the file of the SciFact score of `nomic-embed-text-v1.5` records none. Developer and US model follow `catalog/model-origins.json`. Speeds are client wall time: SciFact passages indexed per second over the three measured passes, in batches of 16, and the median time of a request that embeds one query.

| Model | Developer | US model | File | Context, character cap | Ranked on: mean nDCG@10 | SciFact nDCG@10 (published) | LegalSummarization nDCG@10 (published) | Original nDCG@10 | SciFact passages/s | SciFact query ms, median |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|
| `qwen3-embedding-8b` | Alibaba (Qwen) | no | 7,674 MiB, Q8_0 | 8,192, none | 0.7453 | 0.7855 (0.7846) | 0.7052 (0.7074) | 0.9598 | 12.3 | 41.3 |
| `embeddinggemma-2` | Google | yes | 296 MiB, Q8_0 | 8,192, none | 0.7437 | 0.8660 | 0.6214 | 0.9776 | 65.6 | 34.1 |
| `llama-nemotron-embed-1b-v2` | NVIDIA on Meta base | yes | 1,260 MiB, Q8_0 | 8,192, none | 0.7434 | 0.7763 | 0.7106 | 0.9794 | 64.1 | 75.8 |
| `embeddinggemma-300m` | Google | yes | 322 MiB, Q8_0 (quantization-aware trained) | 2,048, none | 0.7359 | 0.7865 (0.7867) | 0.6853 (0.6850) | 0.9720 | 71.3 | 31.0 |
| `voyage-4-nano` | MongoDB (Voyage AI) on Alibaba (Qwen) base | no | 357 MiB, Q8_0 | 8,192, none | 0.7355 | 0.7497 | 0.7212 | 0.9717 | 98.8 | 33.6 |
| `qwen3-embedding-4b` | Alibaba (Qwen) | no | 4,081 MiB, Q8_0 | 8,192, none | 0.7235 | 0.7848 (0.7833) | 0.6622 (0.6639) | 0.9616 | 20.8 | 32.8 |
| `granite-embedding-english-r2` | IBM | yes | 153 MiB, Q8_0 | 8,192, none | 0.6918 | 0.7592 (0.7580) | 0.6244 (0.6238) | 0.9232 | 98.4 | 30.1 |
| `snowflake-arctic-embed2` | Snowflake on BAAI, Meta base | no | 1,107 MiB, F16 | 8,192, none | 0.6852 | 0.7091 (0.7090) | 0.6614 (0.6615) | 0.9704 | 67.9 | 52.3 |
| `granite-embedding-311m-multilingual-r2` | IBM | yes | 331 MiB, Q8_0 | 8,192, none | 0.6637 | 0.7092 (0.7079) | 0.6183 (0.6167) | 0.9378 | 94.6 | 28.7 |
| `nomic-embed-text-v2-moe` | Nomic AI on Meta base | yes | 488 MiB, Q8_0 | 512, 732 (SciFact), 1,536 (legal) | 0.6626 | 0.6735 | 0.6517 (0.6488) | 0.9768 | 142.8 | 34.7 |
| `nomic-embed-text-v1.5` | Nomic AI | yes | 139 MiB, Q8_0 | 2,048, none | 0.6598 | 0.7049 (0.7027) | 0.6147 (0.6058) | 0.9271 | 130.0 | 28.7 |
| `qwen3-embedding-0.6b` | Alibaba (Qwen) | no | 610 MiB, Q8_0 | 8,192, none | 0.6589 | 0.6974 (0.6972) | 0.6205 (0.6230) | 0.9553 | 64.7 | 49.8 |
| `lfm2.5-embedding-350m` | Liquid AI | yes | 362 MiB, Q8_0 | 512, 1,118 (SciFact), 1,536 (legal) | 0.6567 | 0.7015 | 0.6118 | 0.9539 | 110.5 | 37.4 |
| `bge-m3` | BAAI on Meta base | no | 1,104 MiB, F16 | 8,192, none | 0.6374 | 0.6435 (0.6437) | 0.6313 (0.6325) | 0.9798 | 68.0 | 52.7 |

The files. Each had the same SHA-256 on every server that loaded it; the first twelve characters are shown, and each job's `resolved-config.json` holds the full hash and source.

| Model | Source | SHA-256, first 12 | Servers |
|---|---|---|---|
| `qwen3-embedding-8b` | `huggingface.co/Qwen/Qwen3-Embedding-8B-GGUF` at `69d0e58a`, `Qwen3-Embedding-8B-Q8_0.gguf` | `d20ddc71e8a5` | Ollama, KoboldCpp, LM Studio |
| `embeddinggemma-2` | `huggingface.co/ggml-org/embeddinggemma-2-GGUF` at `6ea3e3a3`, `embeddinggemma-2-Q8_0.gguf` | `2188ac1deca4` | Ollama, LM Studio |
| `llama-nemotron-embed-1b-v2` | `huggingface.co/mykor/llama-nemotron-embed-1b-v2-GGUF` at `bf7c9832`, `llama-nemotron-embed-1B-v2-Q8_0.gguf` | `c152563d01ae` | Ollama, KoboldCpp |
| `embeddinggemma-300m` | `ollama.com/library/embeddinggemma:300m-qat-q8_0`, manifest `sha256:e84a7acc2394` | `ed705a9a986a` | Ollama |
| `voyage-4-nano` | `huggingface.co/MongoDB/voyage-4-nano-GGUF` at `03547551`, `voyage-4-nano-Q8_0.gguf` | `c6ed6cc898d5` | Ollama |
| `qwen3-embedding-4b` | `huggingface.co/Qwen/Qwen3-Embedding-4B-GGUF` at `f4602530`, `Qwen3-Embedding-4B-Q8_0.gguf` | `b60ae5ce2dd6` | Ollama, KoboldCpp, LM Studio |
| `granite-embedding-english-r2` | `huggingface.co/mradermacher/granite-embedding-english-r2-GGUF` at `0b0294d7`, `granite-embedding-english-r2.Q8_0.gguf` | `373ac6269efc` | Ollama, KoboldCpp |
| `snowflake-arctic-embed2` | `ollama.com/library/snowflake-arctic-embed2:latest`, manifest `sha256:5de93a84837d` | `8c625c9569c3` | Ollama |
| `granite-embedding-311m-multilingual-r2` | `huggingface.co/mykor/granite-embedding-311m-multilingual-r2-GGUF` at `4413a1d4`, `granite-embedding-311M-multilingual-r2-Q8_0.gguf` | `960116d274ff` | Ollama, KoboldCpp |
| `nomic-embed-text-v2-moe` | `huggingface.co/nomic-ai/nomic-embed-text-v2-moe-GGUF` at `ffbcf4c9`, `nomic-embed-text-v2-moe.Q8_0.gguf` | `06e7a7e594a2` | Ollama, KoboldCpp, LM Studio |
| `nomic-embed-text-v1.5` | `huggingface.co/nomic-ai/nomic-embed-text-v1.5-GGUF` at `0188c9bf`, `nomic-embed-text-v1.5.Q8_0.gguf` | `3e24342164b3` | Ollama, KoboldCpp, LM Studio |
| `qwen3-embedding-0.6b` | `huggingface.co/Qwen/Qwen3-Embedding-0.6B-GGUF` at `370f27d7`, `Qwen3-Embedding-0.6B-Q8_0.gguf` | `06507c7b4268` | Ollama, KoboldCpp, LM Studio |
| `lfm2.5-embedding-350m` | `huggingface.co/LiquidAI/LFM2.5-Embedding-350M-GGUF` at `a80de9c5`, `LFM2.5-Embedding-350M-Q8_0.gguf` | `6ec5f8e8750d` | Ollama, KoboldCpp |
| `bge-m3` | `ollama.com/library/bge-m3:latest`, manifest `sha256:790764642607` | `daec91ffb5dd` | Ollama, KoboldCpp, LM Studio |

Table 2 compares the servers on each model that more than one server loaded: nDCG@10, then passages indexed per second.

| Model | Suite | Ollama | KoboldCpp | LM Studio |
|---|---|---:|---:|---:|
| `qwen3-embedding-8b` | SciFact | 0.7855; 12.3 | 0.7855; 4.4 | 0.7855; 12.1 |
| `qwen3-embedding-8b` | LegalSummarization | 0.7052; 25.1 | 0.7052; 5.4 | 0.7052; 24.7 |
| `qwen3-embedding-8b` | Original | 0.9598; 38.1 | 0.9598; 5.8 | 0.9598; 37.4 |
| `embeddinggemma-2` | SciFact | 0.8660; 65.6 | not run | 0.8660; 69.1 |
| `embeddinggemma-2` | LegalSummarization | 0.6214; 75.8 | not run | 0.6214; 83.5 |
| `embeddinggemma-2` | Original | 0.9776; 85.4 | not run | 0.9776; 86.7 |
| `llama-nemotron-embed-1b-v2` | SciFact | 0.7763; 64.1 | 0.7763; 18.0 | not run |
| `llama-nemotron-embed-1b-v2` | LegalSummarization | 0.7106; 95.2 | 0.7106; 19.8 | not run |
| `llama-nemotron-embed-1b-v2` | Original | 0.9794; 116.4 | 0.9794; 20.1 | not run |
| `qwen3-embedding-4b` | SciFact | 0.7848; 20.8 | 0.7869; 5.0 | 0.7848; 20.4 |
| `qwen3-embedding-4b` | LegalSummarization | 0.6622; 39.3 | 0.6629; 5.7 | 0.6622; 38.5 |
| `qwen3-embedding-4b` | Original | 0.9616; 57.9 | 0.9462; 6.0 | 0.9616; 55.1 |
| `granite-embedding-english-r2` | SciFact | 0.7592; 98.4 | 0.7592; 84.6 | not run |
| `granite-embedding-english-r2` | LegalSummarization | 0.6244; 115.9 | 0.6244; 98.4 | not run |
| `granite-embedding-english-r2` | Original | 0.9232; 142.3 | 0.9232; 102.5 | not run |
| `granite-embedding-311m-multilingual-r2` | SciFact | 0.7092; 94.6 | 0.7092; 82.0 | not run |
| `granite-embedding-311m-multilingual-r2` | LegalSummarization | 0.6183; 115.2 | 0.6183; 97.8 | not run |
| `granite-embedding-311m-multilingual-r2` | Original | 0.9378; 128.8 | 0.9378; 98.1 | not run |
| `nomic-embed-text-v2-moe` | SciFact | 0.6735; 142.8 | 0.6689; 113.2 | 0.6735; 162.8 |
| `nomic-embed-text-v2-moe` | LegalSummarization | 0.6517; 146.9 | 0.6528; 114.2 | 0.6517; 175.6 |
| `nomic-embed-text-v2-moe` | Original | 0.9768; 160.8 | 0.9713; 128.9 | 0.9768; 192.5 |
| `nomic-embed-text-v1.5` | SciFact | 0.7049; 130.0 | 0.7049; 106.7 | 0.7049; 150.2 |
| `nomic-embed-text-v1.5` | LegalSummarization | 0.6147; 147.1 | 0.6147; 121.2 | 0.6147; 171.4 |
| `nomic-embed-text-v1.5` | Original | 0.9271; 178.2 | 0.9271; 126.0 | 0.9271; 200.5 |
| `qwen3-embedding-0.6b` | SciFact | 0.6974; 64.7 | 0.6974; 5.4 | 0.6974; 59.6 |
| `qwen3-embedding-0.6b` | LegalSummarization | 0.6205; 83.5 | 0.6205; 5.9 | 0.6205; 80.3 |
| `qwen3-embedding-0.6b` | Original | 0.9553; 92.9 | 0.9553; 5.8 | 0.9553; 88.2 |
| `lfm2.5-embedding-350m` | SciFact | 0.7015; 110.5 | 0.7034; 42.1 | not run |
| `lfm2.5-embedding-350m` | LegalSummarization | 0.6118; 119.4 | 0.6115; 49.7 | not run |
| `lfm2.5-embedding-350m` | Original | 0.9539; 142.8 | 0.9539; 52.2 | not run |
| `bge-m3` | SciFact | 0.6435; 68.0 | 0.6427; 33.0 | 0.6435; 72.2 |
| `bge-m3` | LegalSummarization | 0.6313; 58.4 | 0.6360; 46.1 | 0.6313; 91.6 |
| `bge-m3` | Original | 0.9798; 94.1 | 0.9798; 52.1 | 0.9798; 102.2 |

Not measured, with the reason each server gave:

- **KoboldCpp 1.126.** `embeddinggemma-2` and `voyage-4-nano` loaded, but returned vectors of 512 and 1,024 values where their model cards give 768 and 2,048, so they were not measured. `snowflake-arctic-embed2` and `embeddinggemma-300m`, the model blobs of their Ollama library tags, did not start (KoboldCpp exited with code 1); a probe of the same files before the campaigns logged `error loading model vocabulary: invalid gguf type for tokenizer.ggml.precompiled_charsmap` and `done_getting_tensors: wrong number of tensors; expected 316, got 314`.
- **LM Studio 0.4.29+2.** It loaded `granite-embedding-311m-multilingual-r2`, `granite-embedding-english-r2`, `lfm2.5-embedding-350m`, `llama-nemotron-embed-1b-v2` and `voyage-4-nano` as text-generation models (`type: llm` in `lms ps`), not as embedding models, so they were not measured. In the same probe it refused `snowflake-arctic-embed2` and `embeddinggemma-300m` with the same two errors as KoboldCpp.

What to keep in mind:

- **Three models lead, within 0.002 of each other.** Qwen3-Embedding-8B (0.7453), EmbeddingGemma 2 (0.7437) and Llama Nemotron Embed 1B v2 (0.7434) have the best mean of the two public suites. The two US models among them index SciFact at 65.6 and 64.1 passages per second, about five times the 12.3 of Qwen3-Embedding-8B, from files of 296 and 1,260 MiB against 7,674 MiB. EmbeddingGemma 2 has the best SciFact score by 0.08 (0.8660, against 0.7865 for EmbeddingGemma 300m) but only the tenth best LegalSummarization score of the fourteen; `voyage-4-nano` has the best LegalSummarization score (0.7212). The experiment has no published score to compare with for EmbeddingGemma 2, Llama Nemotron Embed 1B v2, `voyage-4-nano` and LFM2.5-Embedding-350M, nor for nomic-embed-text v2 MoE on SciFact.
- **The original suite does not separate the models.** All fourteen score 0.9232 to 0.9798 on its 24 queries.
- **Ollama and LM Studio agree; KoboldCpp does not always.** For the seven models that both ran, LM Studio gives Ollama's nDCG@10 to four decimals on every suite. KoboldCpp gives Ollama's scores for six of its ten models, including `nomic-embed-text-v1.5`, which scores 0.9271 on the original suite on all three servers. For `lfm2.5-embedding-350m`, `nomic-embed-text-v2-moe`, `bge-m3` and `qwen3-embedding-4b` it differs on some suites, by up to 0.0154, the most for Qwen3-Embedding-4B on the original suite (0.9462 against 0.9616). The servers read the same files with the same context lengths and caps; the bundles do not show the reason.
- **Published scores.** Nineteen of the Ollama scores have a published counterpart (Table 1, in brackets). They differ from it by −0.0025 to +0.0089, sixteen of them by 0.0023 or less. The largest difference is `nomic-embed-text-v1.5` on LegalSummarization, 0.6147 against 0.6058, a score computed with `mteb` 1.18.0; the next are `nomic-embed-text-v2-moe` on LegalSummarization (+0.0029), which ran with a character cap, and `qwen3-embedding-0.6b` on LegalSummarization (−0.0025). Differences of this size are expected: the files are Q8_0 or F16 GGUF conversions run by llama.cpp builds rather than the original weights in the reference library, one of the compared jobs (`nomic-embed-text-v2-moe` on LegalSummarization) ran with a character cap, and the published scores were computed by eleven versions of `mteb`, from 1.18.0 to 2.27.1, while this experiment scores with its own code. The SciFact score of `nomic-embed-text-v1.5` is a figure imported from its authors, with no recorded dataset revision.
- **Character caps cut the passages of two models.** LFM2.5-Embedding-350M and nomic-embed-text v2 MoE ran with a context of 512 tokens, and Ollama refuses an input that does not fit. They therefore ran with character caps at which Ollama accepted every input: 1,118 and 732 characters for SciFact, 1,536 for LegalSummarization. The caps cut 3,910 and 4,959 of the 5,183 SciFact abstracts and 34 of the 438 LegalSummarization passages; no query was cut. Their SciFact scores therefore rank the beginnings of most abstracts. The other twelve models read every input whole.
- **Every LM Studio score is checked for truncation.** LM Studio cuts an input that does not fit without an error. Each of its 21 jobs ran a file, context length and cap with which Ollama, which refuses such an input, scored every query, and each gives Ollama's nDCG@10 to four decimals. No LM Studio score is marked as unchecked.
- **The input probe.** In every job, adding the text of another passage before or after the longest input changed its vector, or the server refused the longer input: Ollama and KoboldCpp did for `nomic-embed-text-v1.5` on SciFact, and Ollama for `embeddinggemma-300m` on SciFact, both with a context of 2,048 tokens. On LM Studio the probe is weaker: the longer input of `nomic-embed-text-v1.5` on SciFact, which the other two servers refused, changed in both directions there. The check against Ollama in the previous point is what covers LM Studio.
- **Speed.** On Ollama, SciFact indexing runs from 12.3 passages per second (`qwen3-embedding-8b`) to 142.8 (`nomic-embed-text-v2-moe`), and the median SciFact query takes 28.7 to 75.8 ms. LM Studio indexes its four models other than Qwen3 1.5 to 57 % faster than Ollama, and the three Qwen3 models 1.4 to 7.9 % slower. KoboldCpp indexes every model more slowly than Ollama: the three Qwen3 models at 4.4 to 6.0 passages per second, against 12.1 to 92.9 on the other two servers, Llama Nemotron Embed at 18.0 to 20.1 against 64.1 to 116.4, and LFM2.5 at 42.1 to 52.2 against 110.5 to 142.8. Its median query takes up to 226.9 ms in a job. The bundles do not show why.
- **GPU faults on Ollama.** Ollama's runner failed three times with a CUDA error, and each time the NVIDIA driver logged a reset of the GPU (events 14 and 153 of `nvlddmkm` in the System log, which has no such event from 2026-12-01 until the first). At 15:43:18 UTC, in the SciFact job of `snowflake-arctic-embed2`, Ollama's log shows `an internal operation failed` in a cuBLAS matrix product while the second measured pass embedded passages 5,153 to 5,168; the server answered with status 400, the runner (`llama-server.exe`) exited and was reloaded, and the 300 queries of that pass failed. At 15:56:35 UTC, in the LegalSummarization job of `bge-m3`, `an illegal memory access was encountered` failed the first measured pass at passages 321 to 336. A second attempt of both jobs from 01:25:45 UTC on 2026-12-06 completed `snowflake-arctic-embed2` without a failed request. `bge-m3` failed again with the same error at 01:34:57 UTC, at the first batch of its warm-up pass, and its three measured passes then completed: its scores come from those passes and equal LM Studio's to four decimals, but the job is recorded as failed. KoboldCpp and LM Studio embedded the same `bge-m3` file on all three suites without a fault. The job was not tried a third time, because each failure resets the GPU.
- **Sockets in `TIME_WAIT`.** While Ollama ran, the count of sockets in `TIME_WAIT`, sampled every 15 seconds, reached 25,872 in the campaign of thirteen models and 16,463 in that of `nomic-embed-text-v1.5`, above the roughly 16,400 ports that Windows hands out ([experiment notes](../../experiments/embedding-models/README.md)). No request failed with a connection error: the three failed passes are the GPU faults above. During the KoboldCpp and LM Studio campaigns the count stayed at or below 5,255. It was not sampled during the retry of 2026-12-06.
- **Memory and paging.** A sampler on the host (`typeperf`, every 2 seconds) ran from 14:28:15 UTC until after the last campaign; up to the end of the last campaign, at 01:36:03 UTC on 2026-12-06, it took 19,944 samples. One showed pages written to the page file, 466 per second at 22:25:02 UTC during the KoboldCpp campaign of `qwen3-embedding-8b`, with 49.8 GiB available; available memory never fell below 43.2 GiB. The first three campaigns and the first six minutes of the Ollama campaign of thirteen models ran before the sampler started.
- **Community conversions.** The GGUF files of the two Granite models and of Llama Nemotron Embed 1B v2 are conversions by community accounts on Hugging Face (`mykor` and `mradermacher`), not by IBM or NVIDIA, and this experiment did not compare their vectors with those of the original weights. The Granite scores are within 0.0017 of the published ones; the experiment has no published score for Llama Nemotron Embed. The EmbeddingGemma 2 file comes from `ggml-org`, the account of the llama.cpp project, and `bge-m3`, `snowflake-arctic-embed2` and `embeddinggemma-300m` from the Ollama library; the other files come from the developers' own accounts.
- **Conditions.** Each job's hardware attestation lists the programs running when it started: the consumer Ollama tray app (idle, with no model loaded), the VMware tray and authorization service with no virtual machine, LM Studio's service process, the ProtonVPN client and the Claude desktop app, which drove the runs. The MSI Center profile and the MUX mode were not observed. The Ollama of these runs, with its own port and store, stayed up during the KoboldCpp and LM Studio campaigns and kept each model for 5 minutes after its last request (its default keep-alive). It therefore still held a model, without serving requests, at the start of two KoboldCpp campaigns, although their attestation says it had none: `nomic-embed-text-v1.5` (about 0.4 GiB of GPU memory) until 14:10:23 UTC, during the original job and the first 3 minutes of the SciFact job of KoboldCpp's `nomic-embed-text-v1.5`, and `qwen3-embedding-8b` (about 10.6 GiB) until 17:21:46 UTC, during the original job and the first 4 minutes of the SciFact job of KoboldCpp's `granite-embedding-311m-multilingual-r2`. The GPU telemetry of those jobs shows the memory freed at those times. The same session also merged `main` into a results branch twice, with `index-results` and `verify-results` runs, from 14:49 to 14:51 and 15:29 to 15:32 UTC during the Ollama campaign; ran two web research tasks, which fetched pages and wrote downloaded papers and dataset files to disk, from 16:09 and about 18:30 UTC; and ran CPU-only unit tests of other experiments from 00:49 to 01:01 UTC, during the LM Studio campaign of `qwen3-embedding-8b`.
- **Model files.** The model files were deleted after the run.
- **Not run.** A CPU arm, WSL2 and native Ubuntu.

<!-- embedding-models-windows-2026-12-05:end -->

<!-- decision-models-windows-2026-12-05:start -->

### Decision models on Windows, 2026-12-05

All fourteen case templates of the [decision models experiment](../../experiments/decision-models/README.md) ran on `raider-windows` on 2026-12-05 (UTC), in [one campaign](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) on Ollama 0.40.21, the version the installer catalog pins, and code revision `b05e213`. Ten are the templates of the [WSL2 run of 2026-11-24](#decision-models-in-wsl2-of-2026-11-24). Four are new, for the `q8_0` tags of `d3` (vLLM Semantic Router) and `kev` (Jared Palmer) at 4B and 9B, two decision models of the library that the [candidate review](../MODEL_CANDIDATES.md#decision-models) recorded on 2026-12-05. On Windows only `nimble` and `tev1` had been measured before, on Ollama 0.40.15 on 2026-11-08 and 2026-11-15. The other sizes of `d3` and `kev`, the 2B sizes of `d1` and `d1-omni`, the multilingual `laya` and the three decision models that Ollama publishes for its MLX runner only have no template and were not run ([case templates](../../experiments/decision-models/README.md#decision-models-and-case-templates)).

Each router chooses one of three categories (coding, math or general) in six labelled decisions: the workload `original-routing-smoke` has one coding and one math prompt, and each is decided three times after one warm-up. Each model is a locked alias in the harness's private Ollama store, pulled from the library on the day of the run, and is identified by the digest the store reports. The ten models of the WSL2 run have the same digests as then, and `nimble` and `tev1` the same as in the earlier Windows runs. The service that held the store ran on its own port, beside the consumer Ollama tray app.

The table is ordered, as the WSL2 one, by the median of the two category medians of wall time per request, which are over three decisions each (Ranked on). The other latencies are the time of the SystemOne call as the router measures it; the wall time of a request exceeds it by less than 0.6 ms.

| Model | Developer | US model | File in the store | Correct | Coding, router ms | Math, router ms | Ranked on: wall ms | All six, router ms: median / p95 | Brier (median) | WSL2 of 2026-11-24, router ms: coding, math |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `d1-omni` | Liquid AI on Google, NVIDIA base | yes | 0.79 GiB, Q8_0 | 6/6 | 15.4 | 14.5 | 15.0 | 15.0 / 30.8 | 0.0929 | 17.1, 12.1 |
| `laya` | not recorded | not recorded | 0.79 GiB, BF16 | 6/6 | 17.3 | 14.6 | 16.0 | 15.9 / 37.1 | 0.0841 | 18.8, 8.4 |
| `d1` | Liquid AI on Google base | yes | 3.47 GiB, Q8_0 | 6/6 | 15.5 | 19.6 | 17.6 | 18.0 / 30.6 | 0.0029 | 12.1, 11.7 |
| `tev1:0.8b` | Together AI on Alibaba (Qwen) base | no | 0.78 GiB, Q8_0 | 6/6 | 27.0 | 15.4 | 21.2 | 21.2 / 30.4 | 0.0179 | 17.3, 16.7 |
| `kev:4b-q8_0` | Jared Palmer on Alibaba (Qwen) base | no | 4.18 GiB, Q8_0 | 6/6 | 26.3 | 27.1 | 26.7 | 26.7 / 41.2 | 0.0698 | not run |
| `d3:4b-q8_0` | vLLM Semantic Router on Alibaba (Qwen) base | no | 5.43 GiB, Q8_0 | 6/6 | 35.6 | 33.1 | 34.4 | 33.9 / 48.1 | <0.0001 | not run |
| `kev:9b-q8_0` | Jared Palmer on Alibaba (Qwen) base | no | 8.88 GiB, Q8_0 | 6/6 | 45.2 | 28.6 | 36.9 | 33.1 / 47.3 | 0.0181 | not run |
| `tev1` | Together AI on Alibaba (Qwen) base | no | 4.29 GiB, Q8_0 | 6/6 | 46.5 | 43.3 | 44.9 | 44.8 / 46.7 | 0.0009 | 30.8, 31.5 |
| `nimble` | Bespoke Labs on Alibaba (Qwen) base | no | 8.87 GiB, Q8_0 | 6/6 | 52.9 | 50.8 | 51.9 | 52.3 / 68.8 | <0.0001 | 52.3, 50.4 |
| `nimble-v3` | Bespoke Labs on Alibaba (Qwen) base | no | 8.87 GiB, Q8_0 | 6/6 | 64.1 | 51.3 | 57.7 | 62.3 / 65.5 | <0.0001 | 43.2, 44.6 |
| `d3:9b-q8_0` | vLLM Semantic Router on Alibaba (Qwen) base | no | 9.73 GiB, Q8_0 | 6/6 | 60.1 | 61.2 | 60.7 | 60.6 / 64.4 | <0.0001 | not run |
| `pplx-decider` | Perplexity on Alibaba (Qwen) base | no | 16.27 GiB, Q4_K_M | 6/6 | 109.9 | 133.5 | 122.0 | 112.5 / 133.6 | <0.0001 | 94.0, 104.4 |
| `clef-flash` | Cloudflare on Alibaba (Qwen) base | no | 9.85 GiB, Q8_0 | 6/6 | 165.8 | 177.1 | 171.5 | 173.8 / 180.0 | 0.0004 | 42.0, 45.4 |
| `clef` | Cloudflare on Alibaba (Qwen) base | no | 18.78 GiB, Q4_K_M | 6/6 | 477.0 | 470.7 | 473.9 | 473.8 / 494.0 | <0.0001 | 483.1, 314.4 |

What to keep in mind:

- **Every router gets all six decisions right.** Accuracy and macro F1 are 1.0 for all fourteen, so the smoke set does not separate them, and every repetition of a prompt returned the same probabilities. Six labelled decisions on two prompts show that a model answers through the SystemOne API with the right label on easy prompts. They do not establish routing quality on real traffic.
- **`d3` and `kev` decide in 27 to 61 ms.** At 4B, `kev` takes 27 ms and `d3` 34 ms, both less than the 4B `tev1` (45 ms). At 9B, `kev` takes 37 ms, less than `nimble` and `nimble-v3` (52 and 58 ms), which have the same Qwen3.5 9B architecture (`kev` builds on Qwen3.5-9B-Base, they on Qwen3.5-9B), and `d3` 61 ms. By the token counts in the responses, `kev` reads the two prompts as 54 and 58 input tokens, the fewest of the fourteen, where `d3` reads 129 and 134 and `nimble` 213 and 218. `d3` puts almost all probability on its choices (median Brier score below 0.0001 at both sizes); `kev:4b-q8_0`, at 0.0698, is among the least sure of the fourteen.
- **`clef` and `clef-flash` ran mostly outside the GPU.** Ollama 0.40.21 on Windows runs each model in a llama.cpp `llama-server` process. Its service log, which the bundle does not carry, shows that it started that server for `clef`, `clef-flash` and `d1-omni` with a batch and a micro-batch of 16,384 tokens, their whole context; for the two `d3` models with 4,096, also their context; and for the other nine with 512. The library sets only the context of those three models, as it does for `pplx-decider`, which ran with 512. With the large micro-batch, llama.cpp reserved compute buffers of 18,645 MiB on the GPU for `clef` and 18,072 MiB for `clef-flash`; the other twelve reserved 25 to 2,144 MiB (`d1-omni` the most). Its automatic fit to free memory then found room for only 4 of the 65 layers of `clef` and 10 of the 33 of `clef-flash`, and kept 16,528 MiB and 6,173 MiB of their weights in host memory, where the other models keep 68 to 1,031 MiB. Every other model had all of its layers on the GPU.
- **`clef-flash` is four times slower than in WSL2, `clef` about as slow.** `clef-flash` decides in 166 and 177 ms (category medians of the router call time), against 42 and 45 ms in WSL2, where every layer was on the GPU. `clef` takes 477 and 471 ms, against 483 and 314 ms in WSL2 with 58 of its 65 layers on the GPU, and `pplx-decider`, on the same Qwen3.8-27B base with every layer on the GPU in both runs, 110 and 133 ms. The bundles do not show where `clef` spends its time in either run.
- **Every model of the WSL2 run is slower here, by 1 % (`nimble`) to four times (`clef-flash`).** By the ranked figure, the four smallest models are 0.4 to 5.7 ms slower (`d1-omni` 15.0 against 14.6 ms, `d1` 17.6 against 11.9), `tev1` 44 %, `nimble-v3` 31 %, `pplx-decider` 23 % and `clef` 19 %. The two runs differ in operating system and in Ollama version (0.40.16 in WSL2), so the differences cannot be attributed to either. The probabilities differ slightly too: the median Brier score of `tev1:0.8b` is 0.0179 here and 0.0216 in WSL2.
- **Against the earlier Windows runs.** With the same digests, `nimble` takes 52.9 ms for coding and 50.8 ms for math (49.4 and 49.6 on 2026-11-08, 61.0 and 59.4 on 2026-11-15, on Ollama 0.40.15), and `tev1` 46.5 and 43.3 ms (27.4 and 29.0, then 28.7 and 44.6). Each figure is the median router call time of three decisions; single decisions of `tev1` range from 30 to 47 ms in this run.
- **Calibration differs by orders of magnitude.** All choices are right, but the median Brier score runs from below 0.0001 (both sizes of `d3`, `nimble`, `nimble-v3`, `pplx-decider`, `clef`) to 0.08 (`laya`) and 0.09 (`d1-omni`).
- **Sampled GPU memory is not a per-model figure.** The sampler reads the device-wide VRAM use during each job, and Ollama keeps the model of the previous job loaded until the next one loads. `d1`, a 3.47 GiB file, reads 23,466 MiB at its first sample, what `clef-flash` left behind, and 5,086 MiB at its last. The highest reading of the campaign, 23,466 of 24,463 MiB, is that of `clef-flash` itself.
- **The host did not page.** A sampler on the host (`typeperf`, pages written out per second, every 2 s) took 64 samples covering 12:16:08 to 12:18:17 UTC, from before the first model load to after the last job ended, and every one is 0. By the harness's telemetry, available host memory stayed at or above 31.46 GiB during the `clef` and `clef-flash` jobs and at or above 41.9 GiB in the others, and page-file use stayed at 0.19 GiB. The fourteen jobs finished between 12:16:12 and 12:18:16 UTC. The sampler's file and the service log are not part of the bundle.
- **Conditions.** Decision cases carry no hardware attestation. During the campaign the consumer Ollama tray app ran with its own store, as did LM Studio's service process (`LM Studio.exe --run-as-service`), the ProtonVPN client and the Claude desktop app, which drove the run; no virtual machine was running. The first sample of the first job read 884 MiB of GPU memory in use.
- **Model files.** The fourteen models, 100.99 GiB in the store, were pulled from the Ollama library on 2026-12-05 and deleted after the run.
- **Not run.** WSL2 and native Ubuntu on Ollama 0.40.21.

<!-- decision-models-windows-2026-12-05:end -->

<!-- offload-large-models-windows-2026-12-05:start -->

### Model offloading of three large models on Windows, 2026-12-05

Three of the catalog's conditional offload entries, all larger than the host's free memory at their target quantization, ran in the model-offloading experiment on 2026-12-05 (UTC) on `raider-windows`, on code revision `67b4a1b`, in one campaign per model with a job on each of Ollama 0.40.21, LM Studio 0.4.29+2 and KoboldCpp 1.125.1, the versions the installer catalog of that revision pins ([gpt-oss-120b](model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/README.md), [Qwen3.5 122B A10B](model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/README.md), [GLM-4.5 Air](model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/README.md)):

- `gpt-oss-120b` (OpenAI), a mixture of experts with 5.1B active parameters, in its native MXFP4, the catalog's target: one SHA256-locked GGUF of 63,387,346,208 bytes (59.03 GiB) from `ggml-org/gpt-oss-120b-GGUF`.
- `qwen35-122b-moe` (Qwen), a mixture of experts with 10B active parameters, at IQ3_XXS: two SHA256-locked parts of 54,482,508,096 bytes in all (50.74 GiB) from `bartowski/Qwen_Qwen3.5-122B-A10B-GGUF`.
- `glm45-air` (Z.ai), a mixture of experts with 12B active parameters, at IQ3_XXS: two SHA256-locked parts of 50,343,066,304 bytes in all (46.89 GiB) from `bartowski/zai-org_GLM-4.5-Air-GGUF`.

The catalog's target for Qwen3.5 and GLM-4.5 Air is Q4_K_M, but the Q4_K_M files of the same repositories are 77.6 GB (72.29 GiB) and 73.5 GB (68.45 GiB), more than the 63.4 GiB of host memory, and LM Studio's resident memory has grown to the size of the file and more wherever the host had room. IQ3_XXS was measured instead. For Qwen3.5 it is the largest quantization of the repository under the 52 GiB of host memory the experiment allows a job. For GLM-4.5 Air the same IQ3_XXS was taken, although four larger files of its repository are also under that limit: IQ3_XS, Q3_K_S, IQ3_M and Q3_K_M, of 47.35 to 51.67 GiB. These are not runs of the catalog's target files, and a 3-bit file can answer worse than a 4-bit one; these runs cannot separate the quantization from the model.

The protocol is that of the [runs of 2026-12-04](#model-offloading-of-four-new-models-on-windows-2026-12-04): the placement policy requests min(20, floor(18 GiB / weight per layer)) layers on the GPU with 16 CPU threads (LM Studio gets the same share as a GPU ratio, and keeps its default thread count), context 4,096, the three smoke categories with one warm-up and three measured repetitions per task, temperature 0 and a 2,048-token output cap. The files of Qwen3.5 and GLM-4.5 Air carry a multi-token-prediction layer besides their 48 and 46 transformer layers; the engines count it as a block, and so does the policy, so the output layer makes 50 and 48. Ollama and KoboldCpp skip that layer's tensors when they load, 2.50 GiB of the Qwen3.5 file and 1.90 GiB of the GLM-4.5 Air file by their logs, so the model buffers below add up to the file less that layer; since llama.cpp puts the last layers on the GPU, one of the 17 and 18 layers counted there is most likely that empty layer. All nine jobs succeeded; the campaigns took 18.9, 78.2 and 83.9 minutes.

| Model | Harness | Layers requested on the GPU | Layers on the GPU, as the engine counts them | GPU buffers in MiB: model, cache, compute | Model buffer on the host, MiB | Sampled GPU peak, of 24,463 MiB | Backend resident memory, peak GiB | Lowest available host memory, GiB |
|---|---|---|---|---|---:|---:|---:|---:|
| gpt-oss-120b | Ollama 0.40.21 | 11 of 37 | 11 of 37 | 17,049; 48; 621 | 43,389 | 18,956 | 43.5 | 8.6 |
| gpt-oss-120b | LM Studio 0.4.29+2 | 11 of 37, as ratio 0.297 | not reported | not reported | – | 18,903 | 52.4 | 0.7 |
| gpt-oss-120b | KoboldCpp 1.125.1 | 11 of 37 | 11 of 37 | 17,049; 51; 636 | 43,389 | 19,253 | 43.1 | 8.8 |
| Qwen3.5 122B A10B | Ollama 0.40.21 | 17 of 50 | 17 of 50 | 15,924; 78; 566 | 33,467 | 17,797 | 36.7 | 16.0 |
| Qwen3.5 122B A10B | LM Studio 0.4.29+2 | 17 of 50, as ratio 0.340 | not reported | not reported | – | 20,566 | 53.2 | 0.4 |
| Qwen3.5 122B A10B | KoboldCpp 1.125.1 | 17 of 50 | 17 of 50 | 15,924; 80; 611 | 33,467 | 18,121 | 34.5 | 18.2 |
| GLM-4.5 Air | Ollama 0.40.21 | 18 of 48 | 18 of 48 | 16,512; 256; 522 | 29,548 | 18,524 | 32.0 | 21.1 |
| GLM-4.5 Air | LM Studio 0.4.29+2 | 18 of 48, as ratio 0.375 | not reported | not reported | – | 18,512 | 48.1 | 5.3 |
| GLM-4.5 Air | KoboldCpp 1.125.1 | 18 of 48 | 18 of 48 | 16,512; 272; 514 | 29,548 | 18,780 | 30.1 | 23.0 |

The layer counts and buffers come from the backend logs, which the bundles do not carry; LM Studio's managed launch keeps no placement lines. The cache is the KV cache and, for Qwen3.5, also the recurrent state. VRAM in use before each launch was 872 to 940 MiB; the GPU peak, the backend's resident memory and the available memory of the 63.4 GiB host are sampled once a second over each job's three category runs, warm-ups included. In the next table, checks are those passed out of the nine measured requests of each category; the other figures are medians over those requests. Ranges of output tokens per second in the notes below are ranges of these category medians; single requests spread wider, from 14.0 to 17.2 for Qwen3.5 on LM Studio.

| Model | Harness | Category | Checks | Median wall s | Median output tok/s | Median first output s | Median completion tokens |
|---|---|---|---:|---:|---:|---:|---:|
| gpt-oss-120b | Ollama | coding | 9/9 | 3.65 | 27.0 | 0.25 | 100 |
| gpt-oss-120b | Ollama | math | 9/9 | 1.83 | 26.7 | 0.24 | 49 |
| gpt-oss-120b | Ollama | reasoning | 3/9 | 3.24 | 26.9 | 0.26 | 87 |
| gpt-oss-120b | LM Studio | coding | 9/9 | 5.63 | 21.7 | 0.31 | 122 |
| gpt-oss-120b | LM Studio | math | 9/9 | 2.15 | 20.9 | 0.31 | 45 |
| gpt-oss-120b | LM Studio | reasoning | 3/9 | 4.36 | 21.3 | 0.30 | 93 |
| gpt-oss-120b | KoboldCpp | coding | 6/9 | 0.58 | 3.5 | 0.58 | 2 |
| gpt-oss-120b | KoboldCpp | math | 6/9 | 0.59 | 3.5 | 0.59 | 2 |
| gpt-oss-120b | KoboldCpp | reasoning | 3/9 | 0.58 | 5.3 | 0.57 | 3 |
| Qwen3.5 122B A10B | Ollama | coding | 6/9 | 27.34 | 14.5 | 0.22 | 397 |
| Qwen3.5 122B A10B | Ollama | math | 6/9 | 23.23 | 14.3 | 0.23 | 331 |
| Qwen3.5 122B A10B | Ollama | reasoning | 6/9 | 29.31 | 14.7 | 0.23 | 431 |
| Qwen3.5 122B A10B | LM Studio | coding | 9/9 | 26.90 | 15.9 | 0.30 | 428 |
| Qwen3.5 122B A10B | LM Studio | math | 9/9 | 23.08 | 16.6 | 0.29 | 384 |
| Qwen3.5 122B A10B | LM Studio | reasoning | 9/9 | 23.71 | 16.7 | 0.30 | 386 |
| Qwen3.5 122B A10B | KoboldCpp | coding | 6/9 | 34.35 | 11.5 | 0.58 | 403 |
| Qwen3.5 122B A10B | KoboldCpp | math | 9/9 | 1.31 | 5.3 | 0.99 | 6 |
| Qwen3.5 122B A10B | KoboldCpp | reasoning | 6/9 | 1.23 | 5.5 | 0.83 | 6 |
| GLM-4.5 Air | Ollama | coding | 3/9 | 10.33 | 14.3 | 0.23 | 149 |
| GLM-4.5 Air | Ollama | math | 0/9 | 44.54 | 13.4 | 0.26 | 599 |
| GLM-4.5 Air | Ollama | reasoning | 3/9 | 42.12 | 13.6 | 0.25 | 573 |
| GLM-4.5 Air | LM Studio | coding | 3/9 | 35.22 | 11.8 | 0.27 | 416 |
| GLM-4.5 Air | LM Studio | math | 3/9 | 23.40 | 11.9 | 0.27 | 281 |
| GLM-4.5 Air | LM Studio | reasoning | 3/9 | 70.67 | 11.4 | 0.28 | 809 |
| GLM-4.5 Air | KoboldCpp | coding | 3/9 | 10.95 | 13.3 | 0.58 | 147 |
| GLM-4.5 Air | KoboldCpp | math | 3/9 | 38.21 | 13.2 | 0.58 | 503 |
| GLM-4.5 Air | KoboldCpp | reasoning | 3/9 | 37.04 | 13.3 | 0.58 | 491 |

What to keep in mind:

- **How the checks fail.** The `exact` checks compare the whole stripped answer with the expected text, case and punctuation included, and the `json_equal` checks parse the whole answer as JSON, so a Markdown fence fails them. The bundles keep no output text, only its length and SHA-256; the short answers named below were found by hashing candidate texts against those digests.
- **gpt-oss-120b's failures on Ollama and LM Studio are right answers in the wrong form.** It passes 21 of 27 on both, at 26.7 to 27.0 output tokens per second on Ollama and 20.9 to 21.7 on LM Studio, after short reasoning (category medians of 45 to 122 completion tokens and of 1.8 to 5.6 s per request). Both fail only `reasoning-logic`, answering `No.` where the check wants `no`, and `reasoning-navigation`, answering `[2, 2]` inside a fence. With 17,049 MiB of its weights on the GPU and 43,389 MiB on the host, which add up to the file, Ollama and KoboldCpp load the MXFP4 weights without expanding them, and their resident memory, 43.5 and 43.1 GiB, is 0.8 to 1.1 GiB above the 42.4 GiB host share: no duplicate host copy. The catalog's condition asks for both, and for the Harmony template.
- **On KoboldCpp, gpt-oss-120b answers at once.** Its answers have 2 to 11 tokens and no reasoning text, with category medians of 0.58 to 0.59 s per request; its prompts have 33 to 57 tokens, against 79 to 103 on Ollama and LM Studio, because KoboldCpp builds its own chat prompt (its log reads `Chat completion heuristic: OpenAI Harmony`). It passes 15 of 27: besides the same two answers in the wrong form, it answers `x = 8` to `math-algebra` (right value, wrong form) and `12` to `coding-trace`, which is wrong (the sum of the whole list, not of `x[1:]`).
- **Qwen3.5 122B A10B passes every check on LM Studio.** 27 of 27, at 15.9 to 16.7 output tokens per second, with category medians of 23.1 to 26.9 s per request and of 384 to 428 completion tokens, its longest answer 1,706 tokens. On Ollama it passes 18 of 27 at 14.3 to 14.7: `coding-json-read` and `math-algebra` reach the 2,048-token cap while still reasoning, so no answer comes, and `reasoning-logic` answers `No`, which the case-sensitive check rejects. On KoboldCpp it reasons only on two coding tasks: `coding-trace` passes after about 400 tokens and `coding-json-read` reaches the cap. It answers the other seven at once in 6 to 11 tokens and passes six of them, failing `reasoning-logic` with `No` again. That makes 21 of 27.
- **GLM-4.5 Air at IQ3_XXS fails most checks, mostly with long answers.** It passes 6 of 27 on Ollama and 9 of 27 on LM Studio and KoboldCpp, at 13.4 to 14.3, 11.4 to 11.9 and 13.2 to 13.3 output tokens per second. Every harness passes `coding-trace` and `reasoning-order`, LM Studio also `math-arithmetic` and KoboldCpp `math-algebra`. Most failing answers are long, 146 to 701 characters where a letter, an integer, a word or a JSON value is asked for, which fits an answer with its explanation; whether the value inside is right is not known. The short failing answers are a fenced `{"a":5}` on Ollama and KoboldCpp, `x = 8` on LM Studio and `37 * 19 = 703` on KoboldCpp: right values in a form the checks reject. On Ollama, `math-arithmetic` reaches the 2,048-token cap while reasoning.
- **LM Studio uses nearly all the host memory.** Its backend reached 53.2 GiB with Qwen3.5 and 48.1 GiB with GLM-4.5 Air, 1.2 to 2.5 GiB more than each file, as with the models of 2026-12-04. The 59.03 GiB gpt-oss-120b file is larger than the 52.3 GiB the host had available when that job started, and LM Studio's resident memory stopped at 52.4 GiB. Available host memory fell to 0.4 GiB with Qwen3.5, 0.7 GiB with gpt-oss-120b and 5.3 GiB with GLM-4.5 Air. Qwen3.5's 53.2 GiB on LM Studio is more than the 52 GiB of host memory a job may use, a limit the catalog's entry for this model repeats as its condition; on Ollama and KoboldCpp, whose resident memory follows the 32.7 GiB of weights left on the host, its peak was 36.7 and 34.5 GiB, 4.0 and 1.8 GiB above that share; on Ollama it grew from run to run, from 34.8 to 36.7 GiB. LM Studio's GPU peak with Qwen3.5, 20,566 MiB, is also 2.4 to 2.7 GiB above those of the other two harnesses; its log has no placement lines to show why.
- **The paging flag cannot see paging on Windows.** The memory assessment of every run reports no paging, but it compares psutil's swap-in and swap-out counters, which psutil sets to zero on Windows. The telemetry also samples page-file use each second (psutil's `swap_memory().used`, which is real on Windows), and it shows little paging: about 0.05 GiB was added to the page file as Ollama loaded gpt-oss-120b, about 0.06 GiB between that model's KoboldCpp and LM Studio jobs, when LM Studio loaded it, and 7 MiB during one measured request of Qwen3.5 on LM Studio; in every other category run it moved by less than 3 MiB. The system-wide disk counters show at most 0.27 GiB written and 0.09 GiB read in any category run of the three LM Studio jobs.
- **Programs running.** The attestations, taken from the process list at the start of each campaign, list the consumer Ollama tray app, idle with no model loaded, the VMware tray and authorization service, the ProtonVPN client and the Claude desktop app. Those of Qwen3.5 and GLM-4.5 Air also list an LM Studio desktop app. That is LM Studio's service process (`LM Studio.exe --run-as-service`), which served all three LM Studio jobs: the harness started it during the gpt-oss-120b campaign, a minute before that campaign's first LM Studio run, and it stayed up between campaigns. The attestation of gpt-oss-120b, taken before it started, lists no LM Studio app.
- **Not a rerun.** These models have no earlier offload runs, so the comparisons above with the runs of 2026-12-04 are across models, files and placements, not repeated measurements.

<!-- offload-large-models-windows-2026-12-05:end -->

<!-- offload-new-models-windows-2026-12-04:start -->

### Model offloading of four new models on Windows, 2026-12-04

Four models that the catalog gained after the matrix was measured ran in the model-offloading experiment on 2026-12-04 (UTC) on `raider-windows`, on code revision `67b4a1b`, in one campaign per model with a job on each of Ollama 0.40.21, LM Studio 0.4.29+2 and KoboldCpp 1.125.1, the versions the installer catalog pins ([MedGemma 2 26B A4B](model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/README.md), [Inkling 2 Mini](model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/README.md), [Muse Glimmer 30B](model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/README.md), [Qwen4 35B A3B](model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/README.md)):

- `medgemma2-26b-moe` (Google), Gemma 4 26B A4B post-trained on medical data, at Q8_0: one SHA256-locked GGUF of 26,859,860,928 bytes (25.02 GiB) from `ggml-org/medgemma-2-26B-A4B-it-GGUF`. No experiment has medical tasks, so the smoke suite measures only its general ability.
- `inkling2-mini-26b` (Thinking Machines Lab), a looped mixture of experts, at Q8_0: 27,820,099,648 bytes (25.91 GiB) from `bartowski/thinkingmachines_Inkling-2-Mini-GGUF`.
- `muse-glimmer-30b` (Meta), a dense model, at Q8_0: 29,612,957,984 bytes (27.58 GiB) from `unsloth/Muse-Glimmer-30B-GGUF`.
- `qwen4-35b-moe` (Qwen), a mixture of experts with linear and sparse attention, at Q4_K_M: 37,308,182,816 bytes (34.75 GiB) from `bartowski/Qwen4-35B-A3B-GGUF`. The catalog's target is Q8_0, but besides the 35B parameters of the language model, which the catalog's planning weight of 34.63 GiB counts, the weight files carry, by the catalog's account, a 20B n-gram embedding table and a 2B multi-token-prediction layer: 56.8B parameters in the publisher's files. The Q8_0 file is 59.4 GB (55.3 GiB), more than the 52 GiB of host memory the experiment allows a job, and LM Studio holds the whole file in memory, so Q4_K_M was measured instead.

The harnesses are newer than those of the matrix and its rerun (Ollama 0.40.15, KoboldCpp 1.124.2, LM Studio 0.4.28+2), and the protocol is the same: the placement policy requests min(20, floor(18 GiB / weight per layer)) layers on the GPU with 16 CPU threads (LM Studio gets the same share as a GPU ratio, and keeps its default thread count), context 4,096, the three smoke categories with one warm-up and three measured repetitions per task, temperature 0 and a 2,048-token output cap. The campaigns took 12.8, 113.0, 57.4 and 8.4 minutes.

Eleven of the twelve jobs succeeded. The twelfth failed because KoboldCpp 1.125.1 cannot load Qwen4, so that campaign is recorded as incomplete.

| Model | Harness | Layers requested on the GPU | Layers on the GPU, as the engine counts them | GPU buffers in MiB: model, cache, compute | Model buffer on the host, MiB | Sampled GPU peak, of 24,463 MiB | Backend resident memory, peak GiB | Lowest available host memory, GiB |
|---|---|---|---|---|---:|---:|---:|---:|
| MedGemma 2 26B A4B | Ollama 0.40.21 | 20 of 31 | 20 of 31 | 16,500; 244; 581 | 9,848 | 18,648 | 11.2 | 40.4 |
| MedGemma 2 26B A4B | LM Studio 0.4.29+2 | 20 of 31, as ratio 0.645 | not reported | not reported | – | 18,580 | 27.0 | 24.9 |
| MedGemma 2 26B A4B | KoboldCpp 1.125.1 | 20 of 31 | 20 of 31 | 16,500; 263; 581 | 9,848 | 18,844 | 10.4 | 41.1 |
| Inkling 2 Mini | Ollama 0.40.21 | 17 of 25 | 17 of 49 | 469; 127; 13,650 | 26,051 | 15,536 | 27.1 | 24.8 |
| Inkling 2 Mini | LM Studio 0.4.29+2 | 17 of 25, as ratio 0.680 | not reported | not reported | – | 14,961 | 27.6 | 24.5 |
| Inkling 2 Mini | KoboldCpp 1.125.1 | 17 of 25 | 17 of 49 | 469; 137; 13,463 | 26,051 | 15,662 | 26.4 | 24.6 |
| Muse Glimmer 30B | Ollama 0.40.21 | 20 of 53 | 20 of 53 | 10,681; 55; 265 | 17,547 | 12,248 | 18.1 | 33.5 |
| Muse Glimmer 30B | LM Studio 0.4.29+2 | 20 of 53, as ratio 0.377 | not reported | not reported | – | 12,250 | 28.8 | 23.1 |
| Muse Glimmer 30B | KoboldCpp 1.125.1 | 20 of 53 | 20 of 53 | 10,681; 58; 447 | 17,547 | 12,388 | 17.8 | 33.8 |
| Qwen4 35B A3B | Ollama 0.40.21 | 20 of 42 | 20 of 42 | 9,603; 77; 397 | 25,502 | 11,328 | 14.6 | 37.0 |
| Qwen4 35B A3B | LM Studio 0.4.29+2 | 20 of 42, as ratio 0.476 | not reported | not reported | – | 11,328 | 37.3 | 14.9 |
| Qwen4 35B A3B | KoboldCpp 1.125.1 | 20 of 42 | model not loaded | – | – | – | – | – |

The layer counts and buffers come from the backend logs, which the bundles do not carry; LM Studio's managed launch keeps no placement lines. The cache is the KV cache and, for Inkling 2 Mini and Qwen4, the recurrent state. Qwen4's host buffer on Ollama is 12,074 MiB loaded and 13,428 MiB mapped from the file. VRAM in use before each launch was 941 to 952 MiB; the GPU peak, the backend's resident memory and the available memory of the 63.4 GiB host are sampled once a second over each job's three category runs, warm-ups included. In the next table, checks are those passed out of the nine measured requests of each category; the other figures are medians over those requests.

| Model | Harness | Category | Checks | Median wall s | Median output tok/s | Median first output s | Median completion tokens |
|---|---|---|---:|---:|---:|---:|---:|
| MedGemma 2 26B A4B | Ollama | coding | 9/9 | 4.72 | 39.4 | 0.19 | 187 |
| MedGemma 2 26B A4B | Ollama | math | 9/9 | 5.06 | 39.7 | 0.19 | 201 |
| MedGemma 2 26B A4B | Ollama | reasoning | 3/9 | 4.53 | 39.8 | 0.19 | 181 |
| MedGemma 2 26B A4B | LM Studio | coding | 9/9 | 6.70 | 32.8 | 0.22 | 221 |
| MedGemma 2 26B A4B | LM Studio | math | 9/9 | 5.50 | 32.9 | 0.21 | 181 |
| MedGemma 2 26B A4B | LM Studio | reasoning | 3/9 | 5.27 | 32.8 | 0.20 | 173 |
| MedGemma 2 26B A4B | KoboldCpp | coding | 9/9 | 0.58 | 5.2 | 0.58 | 3 |
| MedGemma 2 26B A4B | KoboldCpp | math | 9/9 | 0.58 | 3.5 | 0.58 | 2 |
| MedGemma 2 26B A4B | KoboldCpp | reasoning | 3/9 | 0.58 | 3.5 | 0.58 | 2 |
| Inkling 2 Mini | Ollama | coding | 9/9 | 10.87 | 8.2 | 0.55 | 89 |
| Inkling 2 Mini | Ollama | math | 9/9 | 7.06 | 8.4 | 0.49 | 59 |
| Inkling 2 Mini | Ollama | reasoning | 9/9 | 18.14 | 8.4 | 0.50 | 154 |
| Inkling 2 Mini | LM Studio | coding | 9/9 | 12.33 | 7.7 | 0.54 | 94 |
| Inkling 2 Mini | LM Studio | math | 9/9 | 10.34 | 7.5 | 0.56 | 78 |
| Inkling 2 Mini | LM Studio | reasoning | 9/9 | 12.48 | 7.7 | 0.54 | 97 |
| Inkling 2 Mini | KoboldCpp | coding | 0/9 | 319.90 | 6.4 | 0.85 | 2048 |
| Inkling 2 Mini | KoboldCpp | math | 9/9 | 9.17 | 6.7 | 1.10 | 60 |
| Inkling 2 Mini | KoboldCpp | reasoning | 6/9 | 27.01 | 6.7 | 1.17 | 189 |
| Muse Glimmer 30B | Ollama | coding | 9/9 | 31.54 | 4.1 | 1.34 | 128 |
| Muse Glimmer 30B | Ollama | math | 9/9 | 23.09 | 4.0 | 1.34 | 93 |
| Muse Glimmer 30B | Ollama | reasoning | 6/9 | 47.87 | 4.1 | 1.34 | 197 |
| Muse Glimmer 30B | LM Studio | coding | 9/9 | 45.67 | 2.9 | 1.73 | 134 |
| Muse Glimmer 30B | LM Studio | math | 9/9 | 37.52 | 2.9 | 1.74 | 110 |
| Muse Glimmer 30B | LM Studio | reasoning | 6/9 | 68.27 | 2.9 | 1.74 | 201 |
| Muse Glimmer 30B | KoboldCpp | coding | 9/9 | 0.73 | 3.0 | 0.58 | 2 |
| Muse Glimmer 30B | KoboldCpp | math | 6/9 | 0.74 | 2.9 | 0.58 | 2 |
| Muse Glimmer 30B | KoboldCpp | reasoning | 3/9 | 0.74 | 3.0 | 0.58 | 2 |
| Qwen4 35B A3B | Ollama | coding | 6/9 | 1.67 | 30.6 | 0.10 | 51 |
| Qwen4 35B A3B | Ollama | math | 9/9 | 0.99 | 30.1 | 0.09 | 30 |
| Qwen4 35B A3B | Ollama | reasoning | 3/9 | 3.97 | 31.6 | 0.11 | 126 |
| Qwen4 35B A3B | LM Studio | coding | 3/9 | 2.22 | 26.6 | 0.09 | 59 |
| Qwen4 35B A3B | LM Studio | math | 9/9 | 1.29 | 26.0 | 0.10 | 34 |
| Qwen4 35B A3B | LM Studio | reasoning | 0/9 | 5.41 | 27.0 | 0.10 | 146 |

What to keep in mind:

- **MedGemma 2 26B A4B decodes fastest and passes 21 of 27 on every harness.** `reasoning-logic` and `reasoning-navigation` fail on every repetition, and every coding and math check passes. With 20 of 31 layers and 16,500 MiB of its weights on the GPU, it decodes at 39.4 to 39.8 output tokens per second on Ollama and 32.8 to 32.9 on LM Studio, reasoning before it answers (category medians of 173 to 221 completion tokens). On KoboldCpp, which builds its own chat prompt, it answers with no reasoning text: its category medians are 2 or 3 tokens, its longest answers, to `reasoning-navigation`, have 12, and every measured request takes 0.56 to 0.59 s, the floor of that harness for very short answers ([known tooling issues](#known-tooling-issues-observed)). Gemma 4 26B A4B at bf16, the model it is post-trained from, behaves the same way on KoboldCpp: 21 of 27 in 0.6 s, failing the same two tasks.
- **Inkling 2 Mini passes every check on Ollama and LM Studio; where the logs show the placement, its blocks stay in host memory.** 27 of 27 on both, the first offload jobs on `raider-windows` to pass all 27 (on `raider-wsl`, Qwen3.5 35B A3B did so on LM Studio on 2026-11-22), at 7.5 to 8.4 output tokens per second, with category medians of 7 to 18 s per request. The policy requested 17 of 25 layers: 24 blocks and the output layer. The engine counts 49, because blocks 6 to 17 run three times per token (48 layer applications and the output layer), and Ollama and KoboldCpp both report 17 of 49 offloaded; but their GPU model buffer is 469 MiB, the size of the output matrix at Q8_0 (201,024 × 2,304 values), and the other 26,051 MiB, the token embedding and all 24 blocks, stay in host memory. The GPU holds a compute buffer of 13,463 to 13,650 MiB instead. The backend log of the LM Studio job has no placement lines; its GPU peak, 14,961 MiB, is close to those of the other two harnesses, 15,536 and 15,662 MiB. Ollama 0.40.21 loads the model on Windows; Ollama 0.40.17 could not load it in WSL2 ([hardware fit of 2026-11-24](#hardware-fit-of-muse-glimmer-30b-and-inkling-2-mini-in-wsl2-of-2026-11-24)).
- **On KoboldCpp, Inkling 2 Mini gives one output to four different prompts.** It passes 15 of 27: every math check and no coding check. For `coding-boundary`, `coding-json-read`, `coding-trace` and `reasoning-navigation`, every warm-up and repetition reaches the 2,048-token cap and returns the same text: 6,144 characters with one SHA-256. Those 16 requests take 314 to 327 s each, 85 of the campaign's 113 minutes. Outputs are not saved, so the text cannot be shown, but one text cannot answer four different questions. The catalog records a known issue of this model on KoboldCpp on CUDA with partial offload and large prompts: output can be corrupted (llama.cpp issues 32710 and 32778), and the release notes name `--no-op-offload` as the mitigation. These jobs ran without it, as every job of the experiment does. The prompt sizes fit that issue: on KoboldCpp the four failing tasks have prompts of 33 to 44 tokens and the five passing ones 15 to 28, and llama.cpp's CUDA backend moves the work on host-resident weights to the GPU (the op offload that the flag turns off) only for batches of 32 tokens or more. Ollama and LM Studio, with the same file, the same layer request and prompts of 27 to 56 tokens, answer all nine tasks correctly, those four in 58 to 211 tokens. The file is bartowski's; the KoboldCpp release notes name the ggml-org files for this model. KoboldCpp 1.126, released at 16:14 UTC, after this job had ended, lists merged upstream fixes and speed improvements for Inkling 2 Mini; these runs do not show whether they change the result.
- **Muse Glimmer 30B, the one dense model, decodes slowest.** 24 of 27 on Ollama and LM Studio, failing `reasoning-logic` as in the [hardware fit of 2026-11-24](#hardware-fit-of-muse-glimmer-30b-and-inkling-2-mini-in-wsl2-of-2026-11-24), at 4.0 to 4.1 output tokens per second on Ollama (category medians of 23 to 48 s per request) and 2.9 on LM Studio (38 to 68 s). With 20 of its 53 layers on the GPU, it is in the range of the dense models of 24B or more in the matrix (1.9 to 6.4); entirely on the GPU at Q4_K_M in WSL2, it decoded at 35 to 37. On KoboldCpp it answers with no reasoning text: its median is 2 tokens in every category, and its longest answers, to `reasoning-navigation`, have 21. It passes 18 of 27 there, failing `math-algebra`, `reasoning-logic` and `reasoning-navigation`, as it did in the hardware fit.
- **Qwen4 35B A3B answers quickly and passes fewer checks; KoboldCpp 1.125.1 cannot load it.** 18 of 27 on Ollama at 30.1 to 31.6 output tokens per second and 12 of 27 on LM Studio at 26.0 to 27.0, with category medians of 1.0 to 5.4 s per request and short outputs (category medians of 30 to 146 completion tokens). Both fail `coding-boundary`, `reasoning-logic` and `reasoning-navigation`; LM Studio also fails `coding-json-read` and `reasoning-order`. The KoboldCpp job ended at the load, and the backend log gives the cause: `error loading model vocabulary: unknown pre-tokenizer type: 'qwen4'`. KoboldCpp 1.126, released at 16:14 UTC on the day of the runs, before this campaign, names Qwen4 35B A3B among the models it adds; the installer catalog of these runs, at revision `67b4a1b`, pins 1.125.1.
- **Qwen4's n-gram table and disk reads.** The catalog asks for the disk traffic of the n-gram table, which llama.cpp reads from the file. Ollama loads the model without memory mapping except for that table, `per_layer_token_embd.weight`, which it keeps mapped and prefetches: the 13,428 MiB `CPU_Mapped` buffer. The backend's resident memory peaked at 14.6 GiB, against 11.8 GiB of weights loaded into host memory (12,074 MiB), so at most about 2.8 GiB of the 13.1 GiB table was resident at any sample. The disk counters are system-wide and do not see reads that the operating system's file cache serves. The first category run, which includes the load, read 20.8 GiB, about the 21.2 GiB that the engine loads into its own buffers (9,603 + 12,074 MiB); the coding and math runs after it read 0.012 and 0.005 GiB, within the 0.003 to 0.028 GiB of the Ollama runs of the other three models after their loads. The file was downloaded and hashed right before the campaign, and the Ollama job loads a copy of it that it wrote into its own model store about a minute before the load. How much of the table the operating system's file cache held is not known, so these runs do not show what the table costs in disk reads when the file is not cached.
- **LM Studio holds each file in memory; the other two hold what stays on the host.** LM Studio's backend reached 27.0 to 37.3 GiB, 1.2 to 2.6 GiB more than each file, whatever the split, as in the matrix. On Ollama and KoboldCpp, resident memory follows the weights left on the host: 10.4 to 11.2 GiB for MedGemma 2, 17.8 to 18.1 GiB for Muse Glimmer, 26.4 to 27.1 GiB for Inkling 2 Mini, all of whose blocks stay there, and 14.6 GiB for Qwen4 on Ollama, which loads 11.8 GiB of its host weights and maps the other 13.1 GiB, the n-gram table, from the file. The lowest available host memory was 14.9 GiB, with Qwen4 on LM Studio. The memory assessment of every run reports no paging.
- **Programs running.** The attestations, taken from the process list at the start of each campaign, list the consumer Ollama tray app, idle with no model loaded, the VMware tray and authorization service, an LM Studio desktop app, the ProtonVPN client and the Claude desktop app. The LM Studio process is most likely LM Studio's service process (`LM Studio.exe --run-as-service`), which the harness's LM Studio jobs start with `lms daemon up` when it is not running: the attestation of an earlier campaign of that day, the hardware fit of gpt-oss-20b, lists no LM Studio app, and those of every later campaign do.
- **Not a rerun.** These models have no earlier offload runs, and the harnesses are newer than those of the matrix, so the comparisons above with the matrix and with the hardware fit of 2026-11-24 are across harness versions, files and placements, not repeated measurements.

<!-- offload-new-models-windows-2026-12-04:end -->
<!-- hardware-fit-windows-2026-12-04:start -->

### Hardware fit of gpt-oss-20b and MedGemma 2 E4B on Windows, 2026-12-04

Two catalogued models whose weights fit in VRAM ran the [hardware-fit experiment](../../experiments/hardware-fit/README.md) on `raider-windows` on 2026-12-04 (UTC), code revision `67b4a1b`, in one campaign per model with a job on each of Ollama 0.40.21, KoboldCpp 1.125.1 and LM Studio 0.4.29+2 ([gpt-oss-20b](hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md), [MedGemma 2 E4B](hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/README.md)). They are the first published hardware-fit runs on native Windows: the earlier published ones ran in WSL2, and the two native Windows validation runs of 2026-11-22 are recorded in [docs/VALIDATION.md](../VALIDATION.md#hardware-fit) but not published.

- `gpt-oss-20b` (OpenAI), the catalog's in-VRAM control, at MXFP4: one SHA256-locked GGUF of 12,109,566,624 bytes (11.28 GiB) from `ggml-org/gpt-oss-20b-GGUF` at revision `41e8a94d`.
- `medgemma2-e4b` (Google), the instruction-tuned MedGemma 2 E4B, at Q8_0: one SHA256-locked GGUF of 8,003,717,408 bytes (7.45 GiB) from `ggml-org/medgemma-2-E4B-it-GGUF` at revision `d0468cf6`.

Every layer was requested on the GPU (999 layers on Ollama and KoboldCpp, `max` on LM Studio), with a context of 4,096 tokens (8,192 in the WSL2 runs), the three smoke categories with one warm-up and three measured repetitions per task, temperature 0 and a 2,048-token output cap.

| Model | Harness | Layers on the GPU | GPU buffers in MiB: model, cache, compute | Model buffer on the host, MiB | VRAM before the launch, MiB | Sampled peak, of 24,463 MiB | Rise as recorded | Verdict |
|---|---|---|---|---:|---:|---:|---|---|
| gpt-oss-20b | Ollama 0.40.21 | 25 of 25 | 10,949; 114; 95 | 587 | 1,315 | 12,776 | 11,461 MiB, 99 % of the 11,549 MiB of weights | `in_vram` |
| gpt-oss-20b | LM Studio 0.4.29+2 | not reported | not reported | – | 1,315 | 12,787 | 11,472 MiB, 99 % of the weights | `in_vram` |
| gpt-oss-20b | KoboldCpp 1.125.1 | 25 of 25 | 10,949; 123; 420 | 587 | 1,315 | 13,356 | 12,041 MiB, 104 % of the weights | `in_vram` |
| MedGemma 2 E4B | Ollama 0.40.21 | 43 of 43 | 4,762; 104; 113 | 3,536 | 1,326 | 6,613 | 5,287 MiB, 69 % of the 7,633 MiB of weights | `not_assessed` |
| MedGemma 2 E4B | LM Studio 0.4.29+2 | not reported | not reported | – | 1,326 | 6,611 | 5,285 MiB, 69 % of the weights | `not_assessed` |
| MedGemma 2 E4B | KoboldCpp 1.125.1 | 43 of 43 | 4,762; 113; 564 | 3,536 | 1,326 | 7,319 | 5,993 MiB, 79 % of the weights | `not_assessed` |

The capacity rule allows a sampled peak of 22,415 MiB, which keeps the 2,048 MiB reserve free; every job is below it. In the next table, checks are those passed out of the nine measured requests of each category; the other figures are medians over those requests.

| Model | Harness | Category | Checks | Median wall s | Median output tok/s | Median first output s | Median completion tokens |
|---|---|---|---:|---:|---:|---:|---:|
| gpt-oss-20b | Ollama | coding | 9/9 | 0.42 | 183.7 | 0.06 | 75 |
| gpt-oss-20b | Ollama | math | 9/9 | 0.27 | 171.7 | 0.06 | 49 |
| gpt-oss-20b | Ollama | reasoning | 6/9 | 0.83 | 186.4 | 0.06 | 155 |
| gpt-oss-20b | LM Studio | coding | 9/9 | 0.48 | 169.5 | 0.06 | 81 |
| gpt-oss-20b | LM Studio | math | 9/9 | 0.44 | 168.6 | 0.05 | 74 |
| gpt-oss-20b | LM Studio | reasoning | 6/9 | 1.09 | 175.5 | 0.06 | 190 |
| gpt-oss-20b | KoboldCpp | coding | 6/9 | 0.57 | 3.6 | 0.57 | 2 |
| gpt-oss-20b | KoboldCpp | math | 6/9 | 0.58 | 3.5 | 0.58 | 2 |
| gpt-oss-20b | KoboldCpp | reasoning | 3/9 | 0.57 | 5.3 | 0.57 | 3 |
| MedGemma 2 E4B | Ollama | coding | 6/9 | 1.88 | 111.4 | 0.08 | 209 |
| MedGemma 2 E4B | Ollama | math | 9/9 | 2.02 | 111.1 | 0.09 | 223 |
| MedGemma 2 E4B | Ollama | reasoning | 3/9 | 1.65 | 110.5 | 0.08 | 182 |
| MedGemma 2 E4B | LM Studio | coding | 6/9 | 1.83 | 107.1 | 0.07 | 196 |
| MedGemma 2 E4B | LM Studio | math | 9/9 | 2.13 | 106.8 | 0.08 | 227 |
| MedGemma 2 E4B | LM Studio | reasoning | 3/9 | 1.96 | 107.0 | 0.07 | 210 |
| MedGemma 2 E4B | KoboldCpp | coding | 3/9 | 0.58 | 18.8 | 0.58 | 11 |
| MedGemma 2 E4B | KoboldCpp | math | 0/9 | 1.56 | 80.6 | 0.59 | 126 |
| MedGemma 2 E4B | KoboldCpp | reasoning | 3/9 | 1.21 | 77.1 | 0.58 | 93 |

What to keep in mind:

- **gpt-oss-20b stays inside VRAM on all three harnesses.** Where the engine reports placement, every layer is on the GPU (25 of 25 on Ollama and KoboldCpp). The rise is 99 to 104 % of the weights, and the peaks stay 9,059 to 9,639 MiB below the limit of the capacity rule. The 587 MiB model buffer in host memory matches the token embedding table to the hundredth of a MiB: by the backend log, which the bundle does not carry, the model has 201,088 tokens of 2,880 values, 586.82 MiB at Q8_0's 8.5 bits each. llama.cpp keeps that table in host memory; every earlier job of this experiment with placement lines has such a buffer (469 to 721 MiB in WSL2).
- **On Ollama and LM Studio, gpt-oss-20b passes 24 of 27 and is the fastest hardware-fit model so far.** It reasons before each answer (category medians of 49 to 190 completion tokens for answers of one to seven characters) at 169 to 186 output tokens per second, with the first output after about 0.06 s, so category medians are 0.27 to 1.09 s per request. It fails only `reasoning-logic`, as Muse Glimmer 30B and Qwen 3.8 27B do. It activates 3.6B of its 21B parameters per token; the best earlier hardware-fit rates were 62 to 69 output tokens per second (Qwen 3.8 27B on LM Studio in WSL2).
- **KoboldCpp builds its own chat prompt, and gpt-oss-20b then answers at once.** Medians of 2 or 3 completion tokens and no reasoning text; it fails `coding-trace`, `math-algebra`, `reasoning-logic` and `reasoning-navigation` on all three repetitions, so 15 of 27. Its 0.57 to 0.58 s per request is KoboldCpp's first-output floor on Windows ([known tooling issues](#known-tooling-issues-observed)), not a decode speed. The [catalog](../MODELS.md) notes that gpt-oss requires its Harmony format.
- **MedGemma 2 E4B has every layer on the GPU, but not every weight.** Ollama and KoboldCpp report 43 of 43 layers offloaded, with a model buffer of 4,762 MiB on the GPU and 3,536 MiB in host memory. The host part is the size of the model's two embedding tables. By the backend log, which the bundle does not carry, the model has 262,144 tokens, a width of 2,560 and 42 layers, and an extra input embedding of 256 values per layer (`embedding_length_per_layer_input`). At Q8_0's 8.5 bits per value the token embeddings (262,144 × 2,560) come to 680 MiB and the per-layer embeddings (262,144 × 256 for each of the 42 layers) to 2,856 MiB: 3,536 MiB together, the host buffer exactly. Both are lookup tables, which llama.cpp keeps in host memory. The [transcription run of 2026-12-03](#transcription-of-three-more-models-on-windows-2026-12-03) shows the same kind of split for Gemma 4 E4B at Q4_K_M (2,730 MiB on the host beside 3,019 MiB on the GPU).
- **So the rise check cannot confirm the fit.** The GPU rise is 69 to 79 % of the weights, below the 80 % the rule requires, and the experiment does not claim a fit it cannot confirm: the evidence records have the verdict `not_assessed` with the reason `gpu_use_below_weights`, and the three jobs are recorded as failed. The capacity check passes on all three, with peaks of 6,611 to 7,319 MiB. LM Studio reports no placement; its rise of 5,285 MiB is within 2 MiB of Ollama's, which fits the same split.
- **MedGemma 2 E4B reasons at length and passes 18 of 27 on Ollama and LM Studio.** Category medians of 182 to 227 completion tokens at 107 to 111 output tokens per second, 1.65 to 2.13 s per request. It fails `coding-boundary`, `reasoning-logic` and `reasoning-navigation` on every repetition; its `coding-boundary` answers are 36 characters long on LM Studio and 377 on Ollama, where gpt-oss-20b answers with one.
- **On KoboldCpp, MedGemma 2 E4B passes 6 of 27.** With KoboldCpp's own prompt it writes no reasoning text, and on seven of the nine tasks its answers are 19 to 547 characters long and fail the check; it passes `coding-trace` and `reasoning-order`. Outputs are not saved in these runs, so the answers cannot be shown.
- **Programs and host memory.** Both attestations list the consumer Ollama tray app (idle, no model loaded), the VMware tray and authorization service, the Brave browser, the ProtonVPN client and the Claude desktop app; the MedGemma campaign's also lists an LM Studio desktop app. That is most likely LM Studio's service process (`LM Studio.exe --run-as-service`), which the harness's LM Studio job starts with `lms daemon up` when it is not running: the gpt-oss campaign ran first, with an LM Studio job, and its attestation lists no LM Studio app. The gpt-oss attestation states that no virtual machine was running; the MedGemma attestation names none. Available host memory stayed at or above 34.0 GiB in every job.
- **Model files.** Both GGUFs were downloaded for these runs at the revisions above and locked by SHA256. Ollama imported a copy into the harness's private store, and LM Studio a hard link. The files, the Ollama copies and the links were deleted after the runs.
- **Not run.** WSL2, native Ubuntu and contexts longer than 4,096 tokens.

<!-- hardware-fit-windows-2026-12-04:end -->

<!-- transcription-extra-windows-2026-12-03:start -->

### Transcription of three more models on Windows, 2026-12-03

On 2026-12-03 (UTC) three more speech models ran the [transcription experiment](../../experiments/transcription/README.md) on `raider-windows`, code revision `2e83eb4`, with the same nine clips and suite as [the first run](#transcription-on-windows-of-2026-12-02): one warm-up and three measured requests per clip ([report](transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/README.md)). With Whisper large-v3 and Granite Speech 5.0 2B that makes five models. All 81 measured requests succeeded, and the measured repeats of a clip returned the same text. Error rates use the first measured request of each clip; times use all 27 of a model.

| Model | Developer | Run as | Word errors / 227 | of which "Mr." | WER | CER | Request, s: median (range) | Real-time factor |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Whisper large-v3-turbo, float16 | OpenAI | `openai-whisper` 20250625 on CUDA, one process per request | 12 | 6 | 5.3 % | 3.4 % | 6.80 (6.70 to 7.08) | 0.632 |
| Gemma 4 E4B, Q4_K_M | Google | Ollama 0.40.19 chat API, resident server | 15 | 6 | 6.6 % | 3.4 % | 0.39 (0.34 to 0.70) | 0.040 |
| LFM3 Audio 2B, Q4_K_M | Liquid AI | Ollama 0.40.19 chat API, resident server | 76 | 3 | 33.5 % | 30.3 % | 0.36 (0.31 to 0.44) | 0.033 |

What to keep in mind:

- **LFM3 Audio's rate is mostly one clip.** For the longest clip (29.4 s, 71 reference words) it returned only "The speech is in English.", a restatement of the instruction's first sentence: 69 of its 76 errors. It has 7 on the other eight clips together, and it put `Speech:` before one transcript. Why that clip fails was not investigated.
- **"Mr." counts as an error.** The LibriSpeech references spell "MISTER" (six times) and the fixed normalization does not equate the two; those substitutions are the "of which" column. The first run has them too: 6 of Whisper large-v3's 10 errors and 4 of Granite's 13.
- **The close results do not rank.** Whisper large-v3 (4.4 %), large-v3-turbo (5.3 %), Granite (5.7 %) and Gemma 4 E4B (6.6 %) lie within five words of each other on nine clips from two speakers.
- **Gemma 4 E4B and LFM3 Audio are a separate cohort from Granite.** They ran through a local wrapper on the harness's `command` adapter (not in the repository; its SHA256 is in the [resolved configuration](transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/resolved-config.json)). It sends the prepared 16 kHz WAV to Ollama's `/api/chat` with `think: false`, temperature 0, seed 7, at most 1,024 tokens and the instruction text of the maintained `ollama` adapter. That adapter, which Granite used, calls `ollama run`, which printed these two models' reasoning into the transcript, and a case cannot switch that off. It also sets no sampling options, so a package's defaults apply there (for Gemma 4 E4B temperature 1, top-k 64, top-p 0.95): for Gemma the wrapper changes sampling as well as reasoning.
- **A superseded run is not published.** Made through the maintained adapter the same day, it had reasoning text at the start of 21 of LFM3 Audio's 27 measured outputs and of 19 of the 21 that Gemma 4 E4B returned, and six failed measured Gemma requests. Its WERs were 1,078.9 % for LFM3 Audio (all nine clips) and 515.5 % for Gemma 4 E4B (the seven clips whose first request succeeded). It is kept locally.
- **Request times measure different things.** The Whisper wrapper loads its checkpoint (1,617,941,637 bytes) on every request: median 3.2 s of load and 0.63 s of inference by its receipt, within 6.8 s. The two Ollama models stay loaded in a separately started server, whose prompt cache served every measured request: the audio was encoded for the warm-up only, so their times and real-time factors leave that step out (over the eight later clips the warm-ups took a median 0.46 s for Gemma 4 E4B and 0.40 s for LFM3 Audio, the measured requests 0.40 s and 0.36 s). One uncached Gemma warm-up differed by a word from its measured repeats ("Frederic" for "Frederick"), so identical repeats do not show a stable transcript.
- **Nor do they compare with Granite's 0.57 s.** The maintained adapter starts `ollama show`, `ollama --version` and `ollama run` for every request. In the superseded run, measured requests that printed no reasoning took 0.55 to 0.63 s through it, against 0.31 to 0.40 s for the same clips and repetitions through the wrapper.
- **Gemma 4 E4B ran with speculative decoding** from its package's draft model (`draft-mtp`, up to 3 draft tokens), so its request time and real-time factor include it; the [methodology](../METHODOLOGY.md) asks to disable speculation for a first controlled comparison, and the bundle does not record it. The draft model adds 79 MiB on the GPU and 68 MiB in host memory to the buffers below. LFM3 Audio had none.
- **Placement and memory.** The server log, not part of the bundle, shows every layer of both Ollama models (43 of 43 and 25 of 25) and their audio encoders on the GPU, with part of the model buffers still in host memory: 2,730 MiB beside 3,019 MiB on the GPU for Gemma 4 E4B, 205 MiB beside 1,041 MiB for LFM3 Audio. Sampled device-wide GPU memory peaked at 7,103 MiB (1,564 MiB at the start) and at least 43.0 GiB of RAM stayed available. A `typeperf` sampler (`Pages Output/sec`, every 2 s) read 0 in all 146 samples.
- **Conditions.** AC power with the Balanced plan; MSI Center profile and MUX mode were not recorded. The user's VMware virtual machine was suspended. The idle tray Ollama app, Teams, a browser, a VPN client and desktop apps were open. The two Ollama models, the Whisper checkpoint and the clips were downloaded for this run; the models went into the user's model store through the measurement server, so the attestation's "sharing the user's model store read-only" is not accurate. The first run's bundle carries the same sentence.
- **Origin records.** OpenAI, IBM, Google and Liquid AI are now recorded in [model-origins.json](../../catalog/model-origins.json) for all five models; the first run's two had no entries until now. All five count as US models. IBM's card lists NVIDIA Granary data among Granite's training sets, and the Granary paper says Qwen 2.5 added its punctuation and EuroLLM its translations; the record notes this and, as for the Nemotron entries, does not count them as base models.
- **Not run.** Cohere Transcribe (gated on Hugging Face), CPU inference, WSL2 and native Ubuntu.

<!-- transcription-extra-windows-2026-12-03:end -->

<!-- visual-analysis-five-windows-2026-12-03:start -->

### Visual analysis of two more models on Windows, 2026-12-03

On 2026-12-03 (UTC) `gemma3:12b` and `granite3.2-vision:2b` ran the [visual analysis experiment](../../experiments/visual-analysis/README.md) on `raider-windows` with the same five tasks, caps and server settings as [the first two models](#visual-analysis-on-windows-of-2026-12-02), in a [first report](visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/README.md) with both models and a [second](visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/README.md) with `gemma3:12b` under `format: json`. That makes five models.

| Case | Exact tasks | Fields | Valid format | Request, s (median) |
|---|---:|---:|---:|---:|
| `gemma3-12b` | 0/5 | 0/14 | 0/5 | 0.54 |
| `gemma3-12b-json` | 5/5 | 14/14 | 5/5 | 0.40 |
| `granite3.2-vision-2b` | 2/5 | 11/14 | 4/5 | 0.14 |

- **Plain `gemma3:12b` fails on the fence, not on the images.** In the outputs kept locally all 15 answers are a JSON object with the expected values inside a Markdown fence, which the contract rejects; the bundle holds no output text. `format: json` is a separate cohort.
- **Granite Vision 3.2 2B is the only one of the five that gets content wrong.** From the local outputs: counting and chart are exact, one spatial relation is wrong, the OCR answer gives `order_number: "ORDER 4821"` where `order: "4821"` was asked (wrong name and value), and the sequence's elapsed time is wrong.
- **Five fixture tasks are a harness check**, not a measure of vision quality, and request times from other days and revisions are not a controlled comparison.
- **Request times are for repeated prompts.** Each measured request repeats the warm-up's prompt, images included. On the single-image tasks whose warm-ups did not also load the model (spatial, chart and OCR), first output in the measured requests came after 0.13 to 0.16 s (Gemma 3 12B, both cases) and 0.02 to 0.06 s (Granite Vision), against 0.32 to 0.36 s and 0.15 s in the warm-ups. On those tasks, prompt-evaluation time (`prompt_tokens` over `backend_prefill_tps`) was 87 to 111 ms against 257 to 286 ms for Gemma 3 and 3 to 4 ms against 87 to 91 ms for Granite. The three-image sequence task differs in the same direction. That points to reuse of the warm-up's work, nearly complete for Granite and partial for Gemma 3 (this run's server log was not kept), so the request times understate what a new image would take.
- **Placement.** Preloads at 8,192 tokens put every layer on the GPU; Ollama reported 7.8 GiB (Gemma 3 12B) and 2.2 GiB (Granite Vision) resident, all of it in VRAM. The server log also listed CUDA host buffers of 788 MiB and 79 MiB.
- **Conditions.** As on 2026-12-02: native Windows 11, AC power, a separate Ollama 0.40.19 server on port 11435; each case's attestation lists the other programs. The two models were downloaded from ollama.com for this run, into the user's model store through this server, so the attestation's "sharing the user's model store read-only" is not accurate. A `typeperf` page-output sampler (not in the bundle) read 0 in all samples.

<!-- visual-analysis-five-windows-2026-12-03:end -->

<!-- categorization-extra-windows-2026-12-03:start -->

### Categorization of three more models on Windows, 2026-12-03

On 2026-12-03 (UTC) three more local models ran the [categorization experiment](../../experiments/categorization/README.md) on `raider-windows`, code revision `dabf6d5`, each with and without `format: json`, with the same tasks, caps and server settings as [the first run](#categorization-on-windows-of-2026-12-02): one report for [single-label](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md) (8 tasks) and one for [multi-label](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) (6 tasks). With Gemma 4 31B and Muse Glimmer 30B that makes five models.

| Case | Single-label correct | Single request, s (median) | Multi-label correct | Multi request, s (median) |
|---|---:|---:|---:|---:|
| `nemotron3-33b` | 7/8 | 0.25 | 6/6 | 0.30 |
| `nemotron3-33b-json` | 7/8 | 0.23 | 5/6 | 0.26 |
| `nemotron-3.5-lightning-latest` | 8/8 | 0.15 | 6/6 | 0.18 |
| `nemotron-3.5-lightning-latest-json` | 8/8 | 0.17 | 6/6 | 0.21 |
| `llama3.1-8b` | 8/8 | 0.13 | 5/6 | 0.17 |
| `llama3.1-8b-json` | 8/8 | 0.13 | 5/6 | 0.18 |

- **Every miss is on the `unknown` task.** Nemotron 3 33B abstains with no label where the gold label is `unknown` (single-label, both cases; multi-label, the JSON case). Llama 3.1 8B returns no label and no abstention on the multi-label one, which the contract rejects (read from the local output).
- **Fourteen short fixtures cannot rank models.** Request times are medians over successful measured requests, with repeated identical prompts.
- **Conditions.** As on 2026-12-02: native Windows 11, AC power with the Balanced plan, a separate Ollama 0.40.19 server on port 11435 (one request, one loaded model, no cloud, no pruning) sharing the user's own model store, so nothing was downloaded. No virtual machine was running. Each case's attestation lists the other programs that were open. A host sampler (`typeperf`, `Pages Output/sec`, every 2 s, not part of the bundle) read 0 in all its samples. `think: false` is a controlled setting of every case.
- **Origin records.** NVIDIA and Meta are recorded as developers in [model-origins.json](../../catalog/model-origins.json). Both Nemotron cards name third-party models, some of them Chinese, as helping to improve or teach the model; the records note this and, like the earlier Nemotron entries, do not count them as base models.

<!-- categorization-extra-windows-2026-12-03:end -->

<!-- summarization-extra-windows-2026-12-03:start -->

### Summarization of three more models on Windows, 2026-12-03

On 2026-12-03 (UTC) three more local models ran the [summarization experiment](../../experiments/summarization/README.md) on `raider-windows`, code revision `dabf6d5`, each with and without `format: json`, with the same four sources, caps and server settings as [the first run](#summarization-on-windows-of-2026-12-02) ([report](summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md)). With Gemma 4 31B and Muse Glimmer 30B that makes five models.

| Case | Tasks with a valid summary | Proxy checks passed | Key facts covered | ROUGE-L F1 (macro) | Request, s (median) | Completion tokens per request |
|---|---:|---:|---:|---:|---:|---:|
| `nemotron3-33b` | 4/4 | 1/4 | 17/22 | 0.598 | 1.38 | 126 to 150 |
| `nemotron3-33b-json` | 4/4 | 1/4 | 18/22 | 0.616 | 1.39 | 112 to 148 |
| `nemotron-3.5-lightning-latest` | 4/4 | 1/4 | 16/22 | 0.594 | 0.79 | 100 to 147 |
| `nemotron-3.5-lightning-latest-json` | 4/4 | 1/4 | 16/22 | 0.594 | 0.81 | 100 to 147 |
| `llama3.1-8b` | 0/4 | 0/4 | 0/22 | 0.000 | no valid request | 54 to 119 |
| `llama3.1-8b-json` | 4/4 | 1/4 | 11/22 | 0.469 | 0.64 | 55 to 120 |

- **Plain `llama3.1:8b` fails on JSON syntax.** All 12 measured requests are `InvalidSummary` with finish reason `stop`. In the outputs kept locally the answers end without the closing brace of the object; the bundle holds no output text. The report is incomplete because of this job. `format: json` is a separate cohort.
- **Proxy scores are not factuality.** No case passes more than one task of four, and human review is pending.
- **Placement.** Preloads at 16,384 tokens: Nemotron 3 33B 77 % of 24.4 GiB in VRAM, Nemotron 3.5 Lightning 83 % of 23.9 GiB, Llama 3.1 8B all of 6.6 GiB. Request times are therefore not comparable with fully resident models as a measure of model speed.
- **Conditions.** As on 2026-12-02: native Windows 11, AC power with the Balanced plan, a separate Ollama 0.40.19 server on port 11435 (one request, one loaded model, no cloud, no pruning) sharing the user's own model store, so nothing was downloaded. No virtual machine was running. Each case's attestation lists the other programs that were open. A host sampler (`typeperf`, `Pages Output/sec`, every 2 s, not part of the bundle) read 0 in all its samples. `think: false` is a controlled setting of every case.
- **Origin records.** NVIDIA and Meta are recorded as developers in [model-origins.json](../../catalog/model-origins.json). Both Nemotron cards name third-party models, some of them Chinese, as helping to improve or teach the model; the records note this and, like the earlier Nemotron entries, do not count them as base models.

<!-- summarization-extra-windows-2026-12-03:end -->

<!-- visual-analysis-extra-windows-2026-12-03:start -->

### Visual analysis of a third model on Windows, 2026-12-03

On 2026-12-03 (UTC) `nemotron3:33b` ran the [visual analysis experiment](../../experiments/visual-analysis/README.md) on `raider-windows`, code revision `dabf6d5`, with the same five tasks, caps and server settings as [the first two models](#visual-analysis-on-windows-of-2026-12-02) ([report](visual-analysis/campaign-20261203T035704Z-e2784aeb-visualanalysis-visual-analysis-1/README.md)).

| Model | Exact tasks | Fields | Valid format | Request, s (median) | First output, s (median) | Completion tokens per answer |
|---|---:|---:|---:|---:|---:|---:|
| `nemotron3-33b` | 5/5 | 14/14 | 5/5 | 0.34 | 0.11 | 22 to 39 |

- **The suite is at ceiling for all three models**, so it does not rank their vision quality.
- **Latency is not a controlled comparison** with the 2026-12-02 figures: another day and code revision.
- **Placement.** A preload at 8,192 tokens put 53 of 53 layers on the GPU, but Ollama reported 24.3 GiB resident with 18.7 GiB (77 %) in VRAM.
- **Still three models, not five.** No other vision-capable model for this experiment was installed.
- **Conditions.** As on 2026-12-02: native Windows 11, AC power with the Balanced plan, a separate Ollama 0.40.19 server on port 11435 (one request, one loaded model, no cloud, no pruning) sharing the user's own model store, so nothing was downloaded. No virtual machine was running. Each case's attestation lists the other programs that were open. A host sampler (`typeperf`, `Pages Output/sec`, every 2 s, not part of the bundle) read 0 in all its samples. `think: false` is a controlled setting of every case.
- **Origin records.** NVIDIA is recorded as developer in [model-origins.json](../../catalog/model-origins.json). The Nemotron 3 Nano Omni card says the model was improved using Qwen and gpt-oss models; the record notes this and does not count them as base models.

<!-- visual-analysis-extra-windows-2026-12-03:end -->

<!-- transcription-windows-2026-12-02:start -->

### Transcription on Windows of 2026-12-02

On 2026-12-02 (UTC) the [transcription experiment](../../experiments/transcription/README.md) ran on `raider-windows` with real speech recognition for the first time, on code revision `fbe3c87` ([report](transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/README.md)). The nine clips (97 s in all) are the 11 s `jfk.flac` of the openai/whisper tests and eight LibriSpeech utterances (CC BY 4.0) of one speaker from `hf-internal-testing/librispeech_asr_dummy`, with their published transcripts; the references were not re-reviewed by listening. Each clip has one warm-up and three measured requests. Error rates use the first measured request of each clip; times use all 27. The suite is not in the repository.

| Model | Developer | Run as | Word errors / 227 | WER | CER | Request, s: median (range) | Real-time factor |
|---|---|---|---:|---:|---:|---:|---:|
| Whisper large-v3, float16 | OpenAI | `openai-whisper` 20250625 on CUDA, one process per request | 10 | 4.4 % | 2.9 % | 11.23 (10.99 to 12.64) | 1.054 |
| Granite Speech 5.0 2B, Q8_0 | IBM | Ollama 0.40.19 audio command, resident server | 13 | 5.7 % | 2.2 % | 0.57 (0.50 to 0.87) | 0.055 |

What to keep in mind:

- **The accuracy difference is three words on nine clips.** It does not rank the models. Both transcribe the `jfk` clip without error.
- **The request times measure different things.** The Whisper wrapper starts a process and loads the checkpoint (3,087,371,615 bytes as downloaded) for every request (median 6.0 s of load and 1.1 s of inference by its receipt, within 11.2 s). Granite stays loaded in a separately started Ollama server.
- **Memory.** At least 40.7 GiB of RAM stayed available. The sampled device-wide GPU memory peaked at 11,220 MiB. Memory of the external Ollama server is not attributed to the Granite requests.
- **No page-outs.** A `typeperf` sampler (`Pages Output/sec`, every 2 s), not part of the bundle, read 0 in every sample. The bundle's swap counters are always 0 on Windows.
- **An earlier attempt failed.** In the first campaign all 36 Whisper requests failed because FFmpeg, which Whisper calls by name, was not on the process PATH; Granite succeeded. This campaign reruns both, and the first stays local.
- **Conditions.** `raider-windows`, AC power, the user's VMware virtual machine suspended; the tray Ollama app, Teams, a browser and desktop apps were open. The Granite model, the Whisper checkpoint and the clips were downloaded for this run.
- **Not run.** Cohere Transcribe (gated on Hugging Face), Granite BF16, CPU Whisper, WSL2 and native Ubuntu.

<!-- transcription-windows-2026-12-02:end -->

<!-- categorization-windows-2026-12-02:start -->

### Categorization on Windows of 2026-12-02

On 2026-12-02 (UTC) the [categorization experiment](../../experiments/categorization/README.md) ran on `raider-windows` with real models for the first time, on code revision `fbe3c87`: one report for [single-label](categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/README.md) (8 tasks) and one for [multi-label](categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/README.md) (6 tasks), six classes. Each task has one warm-up and three measured requests, with a context of 8,192 tokens and at most 128 output tokens. Quality counts the first measured request of each task; medians cover successful measured requests, with linear interpolation. The models are the user's own Ollama installs, both US models by the [model origins](../MODELS.md#model-origins).

| Mode | Case | Tasks correct | Macro-F1 | Request, s (median) | Completion tokens (measured requests) |
|---|---|---:|---:|---:|---:|
| single-label | `gemma4-31b` | 8/8 | 1.000 | 0.61 | 13 to 15 |
| single-label | `gemma4-31b-json` | 8/8 | 1.000 | 0.58 | 13 to 15 |
| single-label | `muse-glimmer-30b` | 8/8 | 1.000 | 2.52 | 75 to 101 |
| multi-label | `gemma4-31b` | 6/6 | 1.000 | 0.70 | 13 to 18 |
| multi-label | `gemma4-31b-json` | 6/6 | 1.000 | 0.71 | 13 to 18 |
| multi-label | `muse-glimmer-30b` | 4/6 | 0.689 | 3.05 (12 successful) | 104 to 128 |

What to keep in mind:

- **Muse's two misses come with the output cap.** Six of its 18 measured multi-label requests end with finish reason `length` at 128 tokens and are scored invalid; every valid answer is correct. On one of the two tasks it returned no text; on the other some text arrived before the cap, which the bundle does not keep, so whether its labels were right is unknown. Muse generates far more completion tokens than Gemma for the same kind of answer with `think: false`, as in the other content experiments of this date, so a 128-token cap is tight for it. A larger cap is a different case and was not run.
- **The suite is at ceiling for Gemma.** Fourteen short original texts cannot rank models.
- **`format: json` changes nothing in the measured requests.** The default Gemma case wrapped one answer, an unmeasured multi-label warm-up, in a Markdown fence (read from the local output; the bundle records only an invalid answer). The contract rejects it, so that case is marked failed although all its measured answers are correct, and the `format: json` case passed the same warm-up. The multi-label report is incomplete because of this and of the failed Muse job. In the summarization campaign the same model fenced every answer.
- **Thinking is off by request** (`think: false`) in every case.
- **No page-outs.** A host sampler (`typeperf`, `Pages Output/sec`, every 2 s) ran beside the campaign and read 0 in every sample. This sampler is not part of the bundles. The bundles' swap counters are always 0 on Windows and are not evidence. At least 45.1 GiB of RAM stayed available.
- **Conditions.** As recorded in each case: Windows 11 Pro 10.0.26300, driver 610.74, AC power, a separate Ollama server on port 11435 (one request, one loaded model, no cloud, no pruning). The user's VMware virtual machine was suspended and no virtual machine was running. Running at the start, by the attestation: consumer Ollama tray app (idle, no model loaded), Microsoft Teams, VMware tray, VMware authorization service, ProtonVPN client, ChatGPT desktop app, Brave browser, Claude desktop app.
- **Not run.** The examples' LM Studio and Inkling 2 Mini slots, WSL2 and native Ubuntu.

<!-- categorization-windows-2026-12-02:end -->

<!-- summarization-windows-2026-12-02:start -->

### Summarization on Windows of 2026-12-02

On 2026-12-02 (UTC) the [summarization experiment](../../experiments/summarization/README.md) ran on `raider-windows` with real models for the first time, on code revision `329dc12`. One [report](summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/README.md) holds three jobs and is incomplete, because the job of `gemma4-31b` failed: every one of its requests was invalid. The workload has four original English sources with editorial references (`meeting-actions`, `incident-timeline`, `technical-lesson` and `corrected-decision`, 44 to 80 source words each, 22 annotated key facts in all). Each task has one warm-up and three measured requests, with a context of 16,384 tokens, at most 768 output tokens, seed 7 and temperature 0. Both models are models of the user's own Ollama library, so nothing was downloaded. The [model origins](../MODELS.md#model-origins) list both as US models. Medians use linear interpolation, as the report does.

| Case | Developer | US model | Tasks with a valid summary | Proxy checks passed | Key facts covered | ROUGE-L F1 (macro) | Citation coverage | Word budget met | Request, s: median (range) | First output, s: median (range) | Backend decode, tokens/s (median) | Completion tokens per request |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `gemma4-31b` | Google | yes | 0/4 | 0/4 | 0/22 | 0.000 | 0.000 | 0/4 | no valid request | no valid request | no valid request | 105 to 135 |
| `gemma4-31b-json` | Google | yes | 4/4 | 0/4 | 15/22 | 0.569 | 1.000 | 4/4 | 3.81 (3.22 to 4.17) | 0.21 (0.19 to 0.22) | 33.0 | 100 to 130 |
| `muse-glimmer-30b` | Meta | yes | 4/4 | 1/4 | 18/22 | 0.614 | 1.000 | 4/4 | 9.21 (7.17 to 9.75) | 5.49 (4.60 to 6.31) | 38.9 | 276 to 376 |

Quality counts the first measured request of each task; timing counts every successful measured request (12 per job), so the first case has none. The four tasks have 5, 6, 6 and 5 annotated key facts (`corrected-decision`, `incident-timeline`, `meeting-actions`, `technical-lesson`). Muse covers 4, 5, 6 and 3 of them and passes `meeting-actions`; Gemma with JSON covers 3, 5, 5 and 2.

What to keep in mind:

- **The strict output contract decides the Gemma result.** `gemma4:31b` answers every task with the JSON object inside a Markdown fence, which the output contract rejects, so none of its requests counts. In the outputs kept locally the JSON inside the fence is well formed and cites sources; the bundle holds no output text and records only `InvalidSummary`. The visual analysis campaign of the same day, where answers are bare JSON, saw no fences from either model.
- **`format=json` is a second controlled setting, not the default.** The case `gemma4-31b-json` sends `format: "json"` (Ollama structured output, which constrains decoding to valid JSON) and the fences disappear: valid, cited summaries within the word budget on all four tasks. Treat it as a separate cohort. Constrained decoding can change content, and Muse ran without it.
- **Neither model passes the proxy checks on most tasks, and four tasks cannot rank them.** A pass needs every annotated key fact matched as a phrase inside one bullet, every bullet cited with known identifiers, and the word budget met. Citations and budgets are met by both valid cases on every task, so the passes are decided by phrase coverage. A paraphrase that is correct but uses other words counts as a miss; the experiment cannot tell it from an omission. Human review is pending for all twelve tasks.
- **Muse Glimmer 30B generates about three times as many tokens as Gemma for summaries of similar length.** Its backend counts 276 to 376 completion tokens for summaries of 45 to 81 words, against 100 to 130 for Gemma's summaries of 41 to 80 words. At the backend's decode rate, Gemma's 100 to 130 tokens all come after its first output (0.21 s), while only 100 to 148 of Muse's fit between its first output and the end of the request, so 176 to 242 tokens were generated before the answer began: the first output arrives at 5.5 s of a 9.2 s median request. That is consistent with a hidden phase that `think: false` does not switch off for this model, as in the [visual analysis](../../experiments/visual-analysis/README.md) of the same day. The cause was not checked, the output text is not in the bundle (`reasoning_chars` is 0 but counts only a separate thinking stream), and the first-output time of Muse is not a time to first token. Muse's decode rate (38.9 tokens/s) is higher than Gemma's (33.0), so the request-time gap, 9.21 against 3.81 s, is the extra tokens.
- **Loads and placement.** The first warm-up loads the model where it is not yet resident: 9.7 s for Gemma 4 31B (6.1 s of load) and 14.3 s for Muse Glimmer 30B (6.9 s); the job of `gemma4-31b-json` found the model resident. Both files were in the page cache from the preload (the system disk read counter rose by at most 0.01 GiB in each job). Warm-ups are excluded from every figure above. A preload at 16,384 tokens put all 61 (Gemma) and 53 (Muse) layers on the GPU, and Ollama reported 18.9 GiB and 15.6 GiB resident, all of it in VRAM; the server log also lists a 1,102 MiB (Gemma) and a 721 MiB (Muse) CUDA host buffer. The preload is not in the raw records, which see placement only through device-wide GPU memory. During the jobs at least 42.4 GiB of RAM stayed available and the page file use stayed flat at 0.70 GiB. The swap-in and swap-out counters read 0 in every sample, but psutil reports them as 0 on Windows, so they show nothing about paging. The sampled GPU memory peaked at 23,520 of 24,463 MiB during the Gemma jobs and at 19,319 MiB during the Muse job, on top of a baseline of 1,495 MiB (about 1.5 GiB) in use by other programs; the Muse job's first sample still saw the Gemma model, which Ollama evicts when the next one loads, so it is left out of that peak. The server process tree held at most 4.5 GiB of RAM. GPU power peaked at 140 to 143 W, above the 34 to 63 W of the CPU-split runs above, as every layer ran on the GPU here.
- **Provenance is declared, not attested.** The same two Ollama library models as in the visual analysis notes: `gemma4:31b` (manifest `sha256:6316f0629137…`, model layer SHA256 `280af6832eca23cb…`) and `muse-glimmer:30b` (manifest `sha256:de878ce33ad8…`, model layer SHA256 `71b5c9c9abbc2a9e…`). Ollama renders both with built-in renderers, so the recorded template hash covers only the `{{ .Prompt }}` string; the cases say so. `think: false` is a controlled setting of every case: with Ollama's default a probe of `gemma4:31b` on a text prompt spent all 128 output tokens on thinking and returned empty content, and Muse already uses 276 to 376 of the 768 allowed tokens with thinking off.
- **Conditions.** Windows 11 Pro 10.0.26300, BIOS E1824IMS.318, NVIDIA driver 610.74, 63.4 GiB of RAM, AC power with the Balanced plan (never sleeps on AC), 2 TB Phison NVMe. The MSI Center profile and the MUX mode were not observed in this session. The measurements ran on a separate Ollama 0.40.19 server on port 11435 (`OLLAMA_NUM_PARALLEL=1`, `OLLAMA_MAX_LOADED_MODELS=1`, `OLLAMA_NO_CLOUD=1`, `OLLAMA_NOPRUNE=1`). The user's VMware virtual machine was suspended and the Workstation window closed before the run. Teams and the consumer Ollama tray app (idle, no model loaded) were running, as were a Brave browser, Proton VPN, and the ChatGPT and Claude desktop apps; the Windows campaigns above had Teams closed, and the tray app too except on 2026-11-11.
- **Not run.** The LM Studio slot of the examples (no LM Studio model files were installed), Inkling 2 Mini (not installed, and Ollama 0.40.17 could not load it), WSL2 and native Ubuntu. A first run of this campaign, with two cases and no `gemma4-31b-json`, gave the same Gemma and Muse outcomes (16 of 16 invalid, 16 of 16 valid); it was superseded by this one and stays local.

<!-- summarization-windows-2026-12-02:end -->

<!-- visual-analysis-windows-2026-12-02:start -->

### Visual analysis on Windows of 2026-12-02

On 2026-12-02 (UTC) the [visual analysis experiment](../../experiments/visual-analysis/README.md) ran on `raider-windows` with real models for the first time, on code revision `329dc12`. One [report](visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/README.md) holds two jobs. The workload `original-visual-smoke-v1` has five tasks over seven frozen images: count red circles and blue squares, give two relative positions, read three bar values and the largest, read an order card, and follow a circle across a line in three timestamped frames. Each task has one warm-up and two measured requests, so each job has ten measured requests, with a context of 8,192 tokens and at most 256 output tokens. Both models are vision-capable models of the user's own Ollama library, so nothing was downloaded. The [model origins](../MODELS.md#model-origins) list both as US models. Medians and percentiles use linear interpolation, as the report does.

| Model | Developer | US model | File in the store | Layers on the GPU | Exact tasks | Fields | Valid format | Request, s: median / p95 | First output, s: median / p95 | Backend decode, tokens/s (median) | Completion tokens per answer |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `gemma4-31b` | Google | yes | 18.50 GiB, Q4_K_M | 61 of 61 | 5/5 | 14/14 | 5/5 | 0.80 / 1.31 | 0.18 / 0.30 | 34.6 | 17 to 34 |
| `muse-glimmer-30b` | Meta | yes | 15.61 GiB, Q4_K_M, plus a 1.30 GiB projector | 53 of 53 | 5/5 | 14/14 | 5/5 | 3.64 / 5.42 | 3.13 / 4.70 | 38.9 | 102 to 206 |

Median request time by task, in seconds, Gemma 4 31B against Muse Glimmer 30B: counting 0.65 against 3.46, spatial 0.80 against 4.78, chart 0.90 against 3.64, OCR 0.67 against 2.71, sequence 1.31 against 5.42. With two measured requests per task, a task's median is the mean of the two.

What to keep in mind:

- **Both models answer every task exactly, so this suite does not separate them.** Five tasks, two measured answers each, 14 of 14 fields in each job's first answers and 28 of 28 across all ten measured requests, and no failed request, invalid format or missing task. The images are original geometric scenes meant to check the harness. A held-out suite of real images is needed before the result says anything about vision quality.
- **The latency gap is generated tokens, not the images.** Prompts are of similar size (173 to 384 tokens for Gemma, 229 to 531 for Muse, images included), and decode time (completion tokens divided by the backend's decode rate) is 96 to 98 % of Muse's request time and 72 to 81 % of Gemma's. But Muse's backend counts 102 to 206 completion tokens for answers that Gemma writes in 17 to 34. At Muse's decode rate only 10 to 28 tokens fit between its first visible output and the end of the request, so the rest were generated before the answer began, which is why the first output arrives at 3.1 s of a 3.6 s request. All 30 requests are graded exact, but the output text is not in the bundle, and `reasoning_chars` (0 everywhere) counts only a separate thinking stream, so it shows nothing here. The pattern is consistent with a hidden phase that `think: false` does not switch off for this model; the cause was not checked. For Muse the first-output time is therefore not a time to first token.
- **Thinking is a controlled setting.** Both cases send `think: false` in `request_options`. With Ollama's default, a probe of `gemma4:31b` on a text classification prompt, which is not part of these measurements, spent all 128 output tokens on thinking and returned empty content. These cases cap the output at 256 tokens and Muse already uses 102 to 206 of them with thinking off, so thinking was switched off rather than the budget raised. A run with thinking on needs a larger budget and is a different case.
- **The first request of each job loads the model.** Its warm-up took 11.8 s for Gemma 4 31B (10.0 s of load) and 20.9 s for Muse Glimmer 30B (17.0 s). Warm-ups are excluded from every figure above. The two loads are not comparable: Gemma's file was still in the page cache from the preload, while the system's disk read counter rose by 17.2 GiB during the Muse job against 0.6 GiB during the Gemma job.
- **Placement and memory.** A preload at the job's context of 8,192 tokens put all 61 (Gemma) and 53 (Muse) layers on the GPU, and Ollama reported 18.9 GiB and 15.6 GiB resident, all of it in VRAM; the server log also lists a 1,102 MiB (Gemma) and a 721 MiB (Muse) CUDA host buffer. The preload is not in the raw records, which see placement only through device-wide GPU memory. During the jobs at least 41.8 GiB of RAM stayed available and the page file use stayed flat (0.70 to 0.72 GiB). The swap-in and swap-out counters read 0 in every sample, but psutil reports them as 0 on Windows, so they show nothing about paging. The sampled GPU memory peaked at 22,926 MiB during the Gemma job and 19,204 MiB during the Muse job, on top of a baseline of 1,479 MiB (about 1.4 GiB) in use by other programs; the Muse job's first sample (22,926 MiB) still saw the Gemma model, which Ollama evicts when the next one loads, so it is left out of that peak. The server process tree held at most 4.2 GiB of RAM (1.8 GiB in the Muse job). GPU power peaked at 130 and 140 W, above the 34 to 63 W of the CPU-split runs above, as every layer ran on the GPU here.
- **Provenance is declared, not attested.** `gemma4:31b` is the Ollama library manifest `sha256:6316f0629137…` with a model layer of 19,868,969,920 bytes (SHA256 `280af6832eca23cb…`) whose vision tower is inside the GGUF. `muse-glimmer:30b` is the manifest `sha256:de878ce33ad8…` with a model layer of 16,756,681,056 bytes (SHA256 `71b5c9c9abbc2a9e…`) and a separate projector layer of 1,400,328,928 bytes (SHA256 `f48b452316f9b213…`). The byte counts come from the manifests; the bundle records the digests. Ollama renders both with built-in renderers, so the recorded template hash covers only the `{{ .Prompt }}` string it reports, not the renderer's behavior; the cases say so. The files are the user's own installs, shared with a second Ollama server read-only.
- **Conditions.** Windows 11 Pro 10.0.26300, BIOS E1824IMS.318, NVIDIA driver 610.74, 63.4 GiB of RAM, AC power with the Balanced plan (never sleeps on AC), 2 TB Phison NVMe. The MSI Center profile and the MUX mode were not observed in this session. The measurements ran on a separate Ollama 0.40.19 server on port 11435 (`OLLAMA_NUM_PARALLEL=1`, `OLLAMA_MAX_LOADED_MODELS=1`, `OLLAMA_NO_CLOUD=1`, `OLLAMA_NOPRUNE=1`). The user's VMware virtual machine was suspended and the Workstation window closed before the run. Teams and the consumer Ollama tray app (idle, no model loaded) were running, as were a Brave browser, Proton VPN, and the ChatGPT and Claude desktop apps; the Windows campaigns above had Teams closed, and the tray app too except on 2026-11-11.
- **Not run.** The examples' LM Studio slot (no LM Studio model files were installed), Inkling 2 Mini (not installed, and Ollama 0.40.17 could not load it), WSL2 and native Ubuntu. Run the experiment on those to compare harnesses and operating systems.

<!-- visual-analysis-windows-2026-12-02:end -->

<!-- hardware-fit-wsl-2026-11-24:start -->

### Hardware fit of Muse Glimmer 30B and Inkling 2 Mini in WSL2 of 2026-11-24

The [candidate review](../MODEL_CANDIDATES.md) found two US models new to the catalog whose 4-bit files fit in VRAM. Both were measured on 2026-11-24 (UTC) in WSL2 (Ubuntu 26.04) on the host of `raider-windows`, on code revision `ce08c16`:

- `muse-glimmer-30b` (Meta) at the publisher's KQuant Q4_K_M: one SHA256-locked GGUF of 16,756,683,904 bytes (15.61 GiB) from `meta-models/Muse-Glimmer-30B-GGUF`.
- `inkling2-mini-26b` (Thinking Machines Lab) at IQ4_NL: one SHA256-locked GGUF of 17,627,940,768 bytes (16.42 GiB) from `ggml-org/Inkling-2-Mini-GGUF`, the repository the KoboldCpp release notes name for this model.

Each ran on KoboldCpp 1.125.1, Ollama 0.40.17 and LM Studio 0.4.28+2, in one campaign per harness ([KoboldCpp](hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/README.md), [Ollama](hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/README.md), [LM Studio](hardware-fit/campaign-20261124T232244Z-86c68e03-fit-hardware-fit-1/README.md)). KoboldCpp and Ollama are newer than in the runs of 2026-11-23 (1.124.2 and 0.40.16). To tell a change of harness version from a difference between models, the `qwen38-27b` UD-Q4_K_XL artifact of those runs was measured again on both. The settings are those of 2026-11-23: every layer requested on the GPU, context 8192, the three smoke categories with one warm-up and three measured repetitions per task, temperature 0 and a 2,048-token output cap.

Seven of the eight jobs succeeded with the verdict `in_vram`. The eighth failed: Ollama 0.40.17 cannot load Inkling 2 Mini, so the Ollama campaign is recorded as incomplete.

| Model | Harness | Layers on the GPU | GPU buffers in MiB: model, cache, compute | Model buffer on the host, MiB | VRAM before the launch, MiB | Sampled peak, of 24,463 MiB | Rise as recorded |
|---|---|---|---|---:|---:|---:|---|
| Muse Glimmer 30B | LM Studio 0.4.28+2 | not reported | not reported | – | 1,609 | 17,532 | 15,923 MiB, 100 % of the 15,980 MiB of weights |
| Muse Glimmer 30B | Ollama 0.40.17 | 53 of 53 | 15,246; 221; 360 | 721 | 1,620 | 17,745 | 16,125 MiB, 101 % of the 15,980 MiB of weights |
| Muse Glimmer 30B | KoboldCpp 1.125.1 | 53 of 53 | 15,246; 210; 458 | 721 | 1,413 | 17,620 | 16,207 MiB, 101 % of the 15,980 MiB of weights |
| Inkling 2 Mini | LM Studio 0.4.28+2 | not reported | not reported | – | 1,609 | 20,020 | 18,411 MiB, 110 % of the 16,811 MiB of weights |
| Inkling 2 Mini | Ollama 0.40.17 | model not loaded | – | – | 1,620 | 2,126 | 506 MiB |
| Inkling 2 Mini | KoboldCpp 1.125.1 | 49 of 49 | 16,331; 524; 1,005 | 469 | 1,413 | 19,894 | 18,481 MiB, 110 % of the 16,811 MiB of weights |
| Qwen 3.8 27B | Ollama 0.40.17 | 66 of 66 | 15,718; 512; 150 | 682 | 1,620 | 18,446 | 16,826 MiB, 100 % of the 16,746 MiB of weights |
| Qwen 3.8 27B | KoboldCpp 1.125.1 | 66 of 66 | 15,718; 528; 533 | 682 | 1,425 | 18,849 | 17,424 MiB, 104 % of the 16,746 MiB of weights |

The capacity rule allows a sampled peak of 22,415 MiB, which keeps the 2,048 MiB reserve free. In the next table, checks are those passed out of the nine measured requests of each category; the other figures are medians over those requests.

| Model | Harness | Category | Checks | Median wall s | Median output tok/s | Median first output s | Median completion tokens |
|---|---|---|---:|---:|---:|---:|---:|
| Muse Glimmer 30B | LM Studio | coding | 9/9 | 4.16 | 35.6 | 0.17 | 148 |
| Muse Glimmer 30B | LM Studio | math | 9/9 | 2.96 | 35.4 | 0.16 | 105 |
| Muse Glimmer 30B | LM Studio | reasoning | 6/9 | 6.84 | 35.7 | 0.17 | 245 |
| Muse Glimmer 30B | Ollama | coding | 9/9 | 4.07 | 37.1 | 0.17 | 151 |
| Muse Glimmer 30B | Ollama | math | 9/9 | 2.78 | 36.6 | 0.18 | 102 |
| Muse Glimmer 30B | Ollama | reasoning | 6/9 | 5.19 | 37.1 | 0.17 | 193 |
| Muse Glimmer 30B | KoboldCpp | coding | 9/9 | 0.52 | 3.8 | 0.52 | 2 |
| Muse Glimmer 30B | KoboldCpp | math | 6/9 | 0.52 | 3.8 | 0.52 | 2 |
| Muse Glimmer 30B | KoboldCpp | reasoning | 3/9 | 0.52 | 3.8 | 0.52 | 2 |
| Inkling 2 Mini | LM Studio | coding | 9/9 | 1.75 | 54.3 | 0.17 | 95 |
| Inkling 2 Mini | LM Studio | math | 9/9 | 1.46 | 53.5 | 0.17 | 78 |
| Inkling 2 Mini | LM Studio | reasoning | 9/9 | 2.04 | 55.3 | 0.17 | 113 |
| Inkling 2 Mini | Ollama | coding | 0/9 | – | – | – | – |
| Inkling 2 Mini | Ollama | math | 0/9 | – | – | – | – |
| Inkling 2 Mini | Ollama | reasoning | 0/9 | – | – | – | – |
| Inkling 2 Mini | KoboldCpp | coding | 9/9 | 6.66 | 12.8 | 0.52 | 86 |
| Inkling 2 Mini | KoboldCpp | math | 9/9 | 5.22 | 13.0 | 0.52 | 68 |
| Inkling 2 Mini | KoboldCpp | reasoning | 9/9 | 11.75 | 12.8 | 0.52 | 151 |
| Qwen 3.8 27B | Ollama | coding | 9/9 | 1.98 | 33.7 | 0.11 | 67 |
| Qwen 3.8 27B | Ollama | math | 9/9 | 1.97 | 33.7 | 0.11 | 66 |
| Qwen 3.8 27B | Ollama | reasoning | 6/9 | 1.41 | 33.1 | 0.10 | 47 |
| Qwen 3.8 27B | KoboldCpp | coding | 9/9 | 3.72 | 27.7 | 0.52 | 103 |
| Qwen 3.8 27B | KoboldCpp | math | 9/9 | 2.76 | 27.0 | 0.52 | 75 |
| Qwen 3.8 27B | KoboldCpp | reasoning | 6/9 | 3.04 | 27.0 | 0.52 | 83 |

What to keep in mind:

- **Inkling 2 Mini passes every check on both harnesses that load it.** 27 of 27 on LM Studio and on KoboldCpp. No hardware-fit job had passed the three repetitions of `reasoning-logic` before: Qwen 3.8 27B and Muse Glimmer 30B fail them on every harness. Inkling 2 Mini reasons before it answers, with category medians of 68 to 151 completion tokens for answers of one or two characters. The suite has nine tasks, so this says the model and its template work on these harnesses; it is not a quality ranking.
- **LM Studio decodes Inkling 2 Mini about four times as fast as KoboldCpp.** 53.5 to 55.3 against 12.8 to 13.0 output tokens per second, from the same file with every layer on the GPU. The bundles do not show why. LM Studio was also the faster of the two for Qwen 3.8 27B on 2026-11-23, by a factor of about 2.4 (62 to 69 against 27).
- **Ollama 0.40.17 cannot load Inkling 2 Mini.** The import into Ollama's store succeeded and the server started, but each of the 9 warm-up and 27 measured requests ended in a `RuntimeError`. The backend log in the guest, which the bundle does not carry, gives the cause: `llama_model_load: error loading model: unknown model architecture: 'inkling2_loop'`. Ollama's release notes say the same in other words: 0.40.17 supports this model on Apple silicon only, with PC support to follow. Ollama 0.40.18, released on 2026-11-24, is not the version the installer catalog pins and was not tried.
- **How that failed job reads in the bundle.** Its evidence record has the verdict `not_in_vram` with the reason `gpu_use_below_weights`. That is the rise check: VRAM use rose by 506 MiB, to a peak of 2,126 MiB, against 16,811 MiB of weights. It means that no model was on the GPU, not that a loaded model spilled over to the CPU. The results index does not rank the job.
- **Muse Glimmer 30B passes 24 of 27 on Ollama and LM Studio and 18 of 27 on KoboldCpp.** On Ollama and LM Studio it reasons first (category medians of 102 to 245 completion tokens), decodes at 35 to 37 output tokens per second and fails only `reasoning-logic`. KoboldCpp builds its own chat prompt: there the model answers at once, with a median of 2 completion tokens and no reasoning text, and also fails `math-algebra` and `reasoning-navigation` on all three repetitions. Its 0.52 s per request and 3.8 output tokens per second on KoboldCpp are the floor of that harness for very short answers ([known tooling issues](#known-tooling-issues-observed)), not a decode speed.
- **Both models leave room in VRAM, Inkling 2 Mini less.** The peaks of Muse Glimmer 30B stay 4,670 to 4,883 MiB below the limit of the capacity rule, those of Inkling 2 Mini 2,395 to 2,521 MiB. Inkling 2 Mini needs more beyond its weights: on KoboldCpp its buffers on the GPU add up to 17,860 MiB (model 16,331, cache 524, compute 1,005), against 15,914 MiB for Muse Glimmer 30B (15,246, 210 and 458) at the same context of 8192. The recorded rise is 110 % of the weights for Inkling 2 Mini and 100 to 101 % for Muse Glimmer 30B.
- **Layer counts.** The engine reports 52 layers for Muse Glimmer 30B and 48 for Inkling 2 Mini, and its placement line counts one more in each case. The model card of Inkling 2 Mini counts 24 layers of weights, of which the middle 12 run three times: 48 layer applications, which is what the GGUF file describes.
- **The new harness versions change little for Qwen 3.8 27B.** Both reruns place the model as on 2026-11-23, with the same model buffer of 15,718 MiB on the GPU, and pass the same 24 of 27 checks.
  - *Ollama 0.40.17 against 0.40.16:* the category medians of wall time and token rate agree within 1.3 %: 1.98, 1.97 and 1.41 s per request against 1.99, 1.97 and 1.43 s, at 33 to 34 output tokens per second in both, with the same median token counts (67, 66 and 47). The median first output differs by 1 to 5 ms.
  - *KoboldCpp 1.125.1 against 1.124.2:* the token rate is the same (27.0 to 27.7 against 26.9 to 27.4), and every task returns the same answer, but the reasoning before it changed length. Two coding tasks reason longer (`coding-boundary` 6 to 91 completion tokens, `coding-trace` 70 to 103), two other tasks shorter (`math-algebra` 75 to 57, `reasoning-navigation` 126 to 102), and five change by at most two tokens; over the 27 measured requests the total rose by 10 %. The coding median rose from 70 to 103 tokens and from 2.58 to 3.72 s; the math and reasoning medians of wall time are about the same (2.76 and 3.04 s against 2.78 and 3.07 s).
  - LM Studio is the version of 2026-11-23, so its Qwen job was not repeated.
- **LM Studio's verdicts rest on the VRAM counter.** Its managed launch keeps no placement lines, so the capacity and rise checks decided, as on 2026-11-23. Rises of 100 % and 110 % of the weights fit the weights, the cache and the compute buffers all on the GPU, but they are not a per-layer measurement. The bundle does not record LM Studio's engine either; the app listed its llama.cpp CUDA runtime 2.80.1 as selected before the campaign.
- **The VRAM counter moved once during a job.** It read 1,413 to 1,620 MiB before the launches and after the jobs, and in seven jobs the reading after the job is within 12 MiB of the one before. In the Qwen job on KoboldCpp, other programs' share rose by 195 MiB while the model was loaded: the counter stepped from 18,654 to 18,849 MiB between two category runs, at 0 % GPU utilization, and read 1,620 MiB after the unload against 1,425 MiB before the launch. That job's recorded peak and rise (18,849 and 17,424 MiB, 104 % of the weights) include those 195 MiB. The model accounts for about 17,229 MiB, 103 % of the weights, as in the KoboldCpp job of 2026-11-23 once the change of the counter on that day is taken out ([that section](#hardware-fit-in-wsl2-of-2026-11-23)).
- **Where each harness read the models.** The files of Muse Glimmer 30B and Inkling 2 Mini are on the guest's virtual disk, as the WSL profile expects. The Qwen file stayed on the Windows NTFS volume, as on 2026-11-23: KoboldCpp loaded it through `/mnt/c`, and Ollama imported its copy from there. Ollama imported a copy of each of the three files, 48.4 GiB together, into the private store of its new installation; the copies were removed after the campaign. LM Studio imported symbolic links, which were removed after its campaign.
- **Two installations per harness.** KoboldCpp 1.125.1 and Ollama 0.40.17 were installed by the harness setup into new prefixes of the guest, from the URLs the installer catalog pins and with its SHA-256 check. The installations of the earlier WSL2 runs (1.124.2 and 0.40.16) stay beside them; each case names its installation.
- **The guest's memory was bounded.** Each campaign ran in a transient systemd scope with a soft memory limit (`memory.high`) of 32 GiB, after the guest's page cache was dropped. Without it, the page cache that file reads leave behind grows to the guest's 52 GB limit and the Windows host starts paging ([decision models of the same day](#decision-models-in-wsl2-of-2026-11-24)). All three campaigns reached the limit, so the kernel reclaimed page cache while files were read: the artifact is verified before the launch and before each category run, and loaded once. Requests read no file. The Qwen job on Ollama, whose wall times and token rates agree with those of 2026-11-23 within 1.3 %, is the evidence that the limit did not change request times; the earlier runs had no such limit.
- **Programs and host memory.** The attestations list the consumer Ollama tray app, a Windows Ollama server, Microsoft Teams, the VMware tray and authorization service, the ProtonVPN client and the ChatGPT and Claude desktop apps, and no running virtual machine. The LM Studio desktop app was open in the guest during all three campaigns, with no model loaded during the first two. A sampler on the Windows host (`typeperf`, every 2 s) saw pages written out in 6 of the 458 samples of the KoboldCpp campaign (about 0.17 GiB, nearly all in the first three minutes), in 18 of the 419 samples of the Ollama campaign (about 0.03 GiB) and in none of the 173 samples of the LM Studio campaign. Available host memory stayed above 11,000 MiB throughout. The sampler's files are not part of the bundles.
- **Two starts of the KoboldCpp campaign are not published.** The first was stopped by the operator after about a minute, before any request: its attestation named no Windows program, because the operator's helper had failed to read the process list. The second ended at once, with every job blocked by the reservation the first had left behind ([known tooling issues](#known-tooling-issues-observed)). Neither holds a measurement.
- **No projection.** The candidate set of the projection covers the 17 models with model-offloading results, so neither new model has a projected fit to compare with. The facts a candidate entry needs are now in the backend logs: 52 layers, a trained context of 131,072 and 27.85B parameters for Muse Glimmer 30B; 48 layers, 1,048,576 and 26.07B for Inkling 2 Mini.

<!-- hardware-fit-wsl-2026-11-24:end -->

<!-- decision-models-wsl-2026-11-24:start -->

### Decision models in WSL2 of 2026-11-24

Until now the [decision models experiment](../../experiments/decision-models/README.md) had published results for two models, `nimble` and `tev1`. On 2026-11-24 (UTC) all ten case templates of the experiment were measured in WSL2 (Ubuntu 26.04) on the host of `raider-windows`: those two again, and `tev1:0.8b`, `nimble-v3`, `pplx-decider`, `clef`, `clef-flash`, `d1`, `d1-omni` and `laya` for the first time. The runs use Ollama 0.40.16, the version of the WSL2 run of 2026-11-18, and code revision `ce08c16`. The templates cover nine of the twelve decision models of the Ollama library, `tev1` at both of its sizes and the others at the size the template names; the 2B sizes of `d1` and `d1-omni` and the multilingual `laya` have no template and were not run. The other three decision models of the library were not run either: Ollama publishes them for its MLX runner only, which needs Apple silicon ([case templates](../../experiments/decision-models/README.md#decision-models-and-case-templates)).

Each router chooses one of three categories (coding, math or general) in six labelled decisions: the workload `original-routing-smoke` has one coding and one math prompt, and each is decided three times after one warm-up. The three repetitions of a prompt return the same probabilities, so the six decisions of a model hold two distinct answers. Each model is a locked alias in the harness's private Ollama store and is identified by the digest the store reports.

The campaign ran twice. The [first campaign](decision-models/campaign-20261124T224117Z-ce08f5a6-routing-decision-models-1/README.md) pushed the Windows host into paging. The [second campaign](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md) ran five minutes later with the guest's memory bounded, and the results index ranks it, as the newer of the two. The table is in the order of that ranking: by the median of the two category medians of wall time per request, which are over three decisions each (Ranked on). The other latencies are the time of the SystemOne call as the router measures it; its category medians are shorter than those of wall time by less than 0.1 ms.

| Model | Developer | US model | File in the store | Correct | Coding, router ms | Math, router ms | Ranked on: wall ms | All six, router ms: median / p95 | Brier (median) | First campaign, router ms: coding, math |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `d1` | Liquid AI on Google base | yes | 3.47 GiB, Q8_0 | 6/6 | 12.1 | 11.7 | 11.9 | 11.9 / 15.5 | 0.0030 | 19.1, 14.0 |
| `laya` | not recorded | not recorded | 0.79 GiB, BF16 | 6/6 | 18.8 | 8.4 | 13.6 | 17.9 / 51.3 | 0.0851 | 14.5, 13.8 |
| `d1-omni` | Liquid AI on Google, NVIDIA base | yes | 0.79 GiB, Q8_0 | 6/6 | 17.1 | 12.1 | 14.6 | 13.0 / 19.5 | 0.0912 | 39.8, 34.5 |
| `tev1:0.8b` | Together AI on Alibaba (Qwen) base | no | 0.78 GiB, Q8_0 | 6/6 | 17.3 | 16.7 | 17.0 | 17.0 / 20.3 | 0.0216 | 23.4, 12.9 |
| `tev1` | Together AI on Alibaba (Qwen) base | no | 4.29 GiB, Q8_0 | 6/6 | 30.8 | 31.5 | 31.1 | 31.1 / 37.6 | 0.0009 | 28.1, 26.5 |
| `clef-flash` | Cloudflare on Alibaba (Qwen) base | no | 9.85 GiB, Q8_0 | 6/6 | 42.0 | 45.4 | 43.7 | 45.3 / 48.8 | 0.0004 | 55.7, 54.1 |
| `nimble-v3` | Bespoke Labs on Alibaba (Qwen) base | no | 8.87 GiB, Q8_0 | 6/6 | 43.2 | 44.6 | 43.9 | 44.1 / 45.3 | <0.0001 | 54.9, 55.1 |
| `nimble` | Bespoke Labs on Alibaba (Qwen) base | no | 8.87 GiB, Q8_0 | 6/6 | 52.3 | 50.4 | 51.4 | 51.4 / 54.0 | <0.0001 | 52.7, 44.4 |
| `pplx-decider` | Perplexity on Alibaba (Qwen) base | no | 16.27 GiB, Q4_K_M | 6/6 | 94.0 | 104.4 | 99.2 | 104.2 / 108.4 | <0.0001 | 89.6, 106.6 |
| `clef` | Cloudflare on Alibaba (Qwen) base | no | 18.78 GiB, Q4_K_M | 6/6 | 483.1 | 314.4 | 398.8 | 441.3 / 500.4 | <0.0001 | 503.6, 565.9 |

What to keep in mind:

- **Every router gets all six decisions right, in both campaigns.** Accuracy and macro F1 are 1.0 for all ten, so the smoke set does not separate them. Six labelled decisions on two prompts show that a model answers through the SystemOne API with the right label on easy prompts. They do not establish routing quality on real traffic.
- **Latency follows model size, and the order among the fastest is within noise.** Four models decide in under 20 ms: `d1`, `laya`, `d1-omni` and `tev1:0.8b`. Their category medians rest on three decisions each, and single decisions of `laya` range from 8 to 61 ms in the second campaign. Between the two campaigns the order of these four changes.
- **The two measured US models are among the three fastest.** `d1` and `d1-omni` are from Liquid AI and are the only US models among those measured, by the [model origins](../MODELS.md#model-origins): they build on Liquid AI's own language models, with Google's SigLIP2 vision encoder and, in `d1-omni`, an audio encoder of NVIDIA lineage. The origin of `laya` (Convai Innovations) is not recorded there, so it is not counted as a US model.
- **`clef` is slow because it did not fit in VRAM.** Ollama's service log of the second campaign, which the bundle does not carry, shows 58 of 65 layers on the GPU for `clef` and every layer on the GPU for the other nine. `pplx-decider` has the same Qwen3.8-27B base and a smaller file (16.27 against 18.78 GiB), loaded completely at the same context of 16,384 tokens, and decides in about 100 ms where `clef` takes 290 to 510 ms. The contexts come from each model's own parameters in the library, from 512 tokens (`laya`) to 32,768 (`nimble-v3`); the harness sets none for SystemOne requests.
- **Calibration differs by orders of magnitude.** All choices are right, but the median Brier score runs from below 0.0001 (`nimble`, `nimble-v3`, `pplx-decider`, `clef`) to 0.09 (`laya`, `d1-omni`): the smallest models put less probability on the label they choose. The probabilities, and so the scores, are the same in both campaigns.
- **The peak GPU memory of the summary chart is not a per-model figure.** The sampler reads the device-wide VRAM use during each job, and Ollama keeps the model of the previous job loaded until the next one loads. Six of the ten jobs peak at their first sample, with the previous model still in VRAM: `d1`, a 3.47 GiB file, shows 14.4 GiB, the reading that `clef-flash` left behind, and ends at 5,485 MiB. The peak of `clef` itself, 23,755 of 24,463 MiB, fits its partial placement.
- **The first campaign made the Windows host page.** In two minutes it loaded ten models with 72.8 GiB of files. The guest's page cache grew toward its 52 GB limit, more than the 63.4 GiB host can spare beside its own programs. A sampler on the Windows host (`typeperf`, every 2 s) saw available memory fall from 43,321 MiB to 26 MiB and pages written out in 25 of the 58 samples of the campaign, about 13.3 GiB in total. Model loads slowed down: the first warm-up of `clef-flash` took 26.3 s, against 7.1 s in the second campaign, and that of `d1-omni` 12.9 s against 3.3 s. The decisions of `d1-omni` took 22 to 54 ms, against 6 to 20 ms in the second campaign.
- **The second campaign ran with the guest's memory bounded.** After the page cache was dropped, the campaign and its Ollama service ran in a transient systemd scope with a soft memory limit (`memory.high`) of 32 GiB. The scope reached that limit, so the kernel reclaimed page cache as models were loaded. The sampler saw pages written out in 2 of 34 samples, about 0.03 GiB, and at least 16,507 MiB of host memory available. The ten jobs took 68 s, against 117 s in the first campaign. The sampler's files and the service log are not part of the bundles.
- **Against the earlier runs.** For `nimble` and `tev1`, with the same digests and the same Ollama version as in the WSL2 run of 2026-11-18: `nimble` 52.3 ms for coding and 50.4 ms for math (55.4 and 50.6 then), `tev1` 30.8 and 31.5 ms (26.1 and 24.4 then). Each figure is the median router call time of three decisions.
- **Conditions.** Decision cases carry no hardware attestation. The LM Studio desktop app was not running in the guest during these two campaigns; it was started afterwards for the [hardware-fit campaigns](#hardware-fit-of-muse-glimmer-30b-and-inkling-2-mini-in-wsl2-of-2026-11-24), whose attestations list the Windows programs that were running a few minutes later.

<!-- decision-models-wsl-2026-11-24:end -->

<!-- hardware-fit-wsl-ollama-lmstudio-2026-11-23:start -->

### Hardware fit on Ollama and LM Studio in WSL2 of 2026-11-23

The first measured hardware-fit job ([section below](#hardware-fit-in-wsl2-of-2026-11-23)) ran on KoboldCpp only. Ollama's import copy would have left the Windows volume about 2 GiB, and LM Studio's import by symbolic link, which needs no copy, had not been tried. Once the disk had room, the same artifact was measured on Ollama 0.40.16 and LM Studio 0.4.28+2 in one campaign ([report](hardware-fit/campaign-20261123T120632Z-53d7833d-fit-hardware-fit-1/README.md)), later on 2026-11-23 (UTC). The campaign uses the same code revision, `2695cba`, and the same settings as the KoboldCpp job: `qwen38-27b` at UD-Q4_K_XL, every layer requested on the GPU, context 8192, the three smoke categories with one warm-up and three measured repetitions per task, temperature 0 and a 2,048-token output cap. Both jobs succeeded with the verdict `in_vram`.

| Evidence | Ollama 0.40.16 | LM Studio 0.4.28+2 | KoboldCpp 1.124.2, [section below](#hardware-fit-in-wsl2-of-2026-11-23) |
|---|---|---|---|
| Placement in the backend log | 66 of 66 layers, one model load, no cache on the CPU | none: the managed launch keeps no placement lines | 66 of 66 layers, one model load, no cache on the CPU |
| Buffers in the backend log | GPU: model 15,718 MiB, cache 512 MiB, compute 150 MiB; host: model 682 MiB | none | GPU: model 15,718 MiB, cache 528 MiB, compute 533 MiB; host: model 682 MiB |
| What the server reports | `size_vram` equal to `size`, 17,333,087,108 bytes | nothing | nothing |
| VRAM in use before the launch | 1,553 MiB | 1,553 MiB | 2,899 MiB |
| Sampled peak, of 24,463 MiB | 18,390 MiB | 19,390 MiB | 19,071 MiB |
| Rise in the evidence record | 16,837 MiB, 101 % of the 16,746 MiB of weights | 17,837 MiB, 107 % of the weights | 16,172 MiB, 97 %, which understates the model's share |

Checks are those passed out of the measured requests of each category; the other figures are medians over them.

| Harness | Category | Checks | Median wall s | Median output tok/s | Median first output s |
|---|---|---:|---:|---:|---:|
| LM Studio | coding | 9/9 | 0.75 | 61.6 | 0.10 |
| LM Studio | math | 9/9 | 0.97 | 69.1 | 0.10 |
| LM Studio | reasoning | 6/9 | 0.89 | 68.6 | 0.10 |
| Ollama | coding | 9/9 | 1.99 | 33.7 | 0.10 |
| Ollama | math | 9/9 | 1.97 | 33.6 | 0.10 |
| Ollama | reasoning | 6/9 | 1.43 | 32.9 | 0.11 |
| KoboldCpp | coding | 9/9 | 2.58 | 26.9 | 0.52 |
| KoboldCpp | math | 9/9 | 2.78 | 27.2 | 0.52 |
| KoboldCpp | reasoning | 6/9 | 3.07 | 27.4 | 0.52 |

What to keep in mind:

- **The same checks pass on all three harnesses.** On each, the three repetitions of `reasoning-logic` fail and every other check passes. The answers are short on all three: per-harness medians of 61 to 76 completion tokens and of 2 to 4 answer characters. Per task the token counts differ more, for example 36, 67 and 6 tokens for `coding-boundary` on LM Studio, Ollama and KoboldCpp.
- **LM Studio decodes about twice as fast as Ollama here.** The bundles do not show why. With the same checks on all three, the results index ranks LM Studio first by its lower wall time, and the recommended setup page for this experiment on `raider-wsl` now names LM Studio.
- **LM Studio's verdict rests on the VRAM counter.** Its managed launch keeps no placement lines, so the placement check had nothing to read, and the capacity and rise checks decided. A rise of 107 % of the weights fits the weights, the cache and the compute buffers all on the GPU, but it is not a per-layer measurement.
- **The VRAM counter was steady.** It read 1,550 to 1,553 MiB before each launch and 1,553 MiB in the last sample of each job, and the sampler never read less than 1,553 MiB before the model's buffers appeared. Unlike in the KoboldCpp job, other programs did not release memory during the launch, so the recorded rise does not understate the model's share.
- **LM Studio's first attempt failed.** The bundle records only that the launch raised a `RuntimeError`. The backend log in the guest, which the bundle does not carry, shows that `lms load` did not find the model it had just been told to import. The managed launcher calls `lms load` as soon as `lms import` returns, and LM Studio does not always list a new import at once: in a probe after the failure, an import was not listed right after `lms import` returned and was listed 10 s later. That this caused the failure is inferred. The cleanup after the first run had removed the import link, so the model was imported again by hand, with the same symbolic-link import the launcher uses, and was listed before the retry. The failed job was then retried in the same campaign with `llm-eval resume --campaign-dir CAMPAIGN_DIR --retry-failed` and succeeded. The failed attempt stays in the raw data of the bundle; the summaries use the retry. The launcher itself has not been changed. (The operator tooling of the WSL2 LM Studio matrix of 2026-11-22, which is not part of the repository, imported each model by hard link before its campaign.)
- **Where each harness read the model.** LM Studio imported a symbolic link to the file on the Windows NTFS volume, so it loaded the file through `/mnt/c`. Ollama imported a copy of the 16.35 GiB file into its private store on the guest's virtual disk; the copy was deleted after the first run, before the retry. The metadata of each category run copies the OS profile of the catalog, whose `model_filesystem` entry describes the usual setup ("not /mnt/c"); for the LM Studio job, the attestation in the resolved configuration is the accurate statement.
- **Programs and host memory.** The attestation lists no running virtual machine. It lists the consumer Ollama tray app, a Windows Ollama server, Microsoft Teams, the VMware tray and authorization service, the ChatGPT and Claude desktop apps and VS Code, and the LM Studio desktop app open in the guest, as LM Studio's managed runs require. The guest's page cache was dropped before the campaign and before the retry. A sampler on the Windows host (`typeperf`, every 2 s) saw pages written out in 2 of the 418 samples of the two runs, about 0.04 GiB in total, and at least 25 GiB of host memory available throughout. The sampler's file is not part of the bundle.

<!-- hardware-fit-wsl-ollama-lmstudio-2026-11-23:end -->

<!-- wsl-gemma4-ollama-2026-11-23:start -->

### WSL2 rerun of `gemma4-26b-moe` on Ollama of 2026-11-23

In the WSL2 measurement of 2026-11-18, the Ollama job of `gemma4-26b-moe` failed from the main checkout in the guest and succeeded only from a second checkout at the commit that changed the launcher, `61d1f30` ([that section](#wsl2-measurement-of-2026-11-17-and-2026-11-18) describes both jobs). That commit has been part of `main` since. On 2026-11-23 (UTC) the job was run again from the main guest checkout on `main` at `2695cba`. It succeeded: all 27 measured requests completed.

The two jobs use the same model files (the same artifact SHA-256 in both bundles), the same suites, Ollama 0.40.16, 11 of 31 layers requested on the GPU, context 4096, one warm-up and three measured repetitions per task, and the 52 GB guest memory limit without swap.

| Job | Guest checkout and revision | Checks | Median wall s | Median output tok/s |
|---|---|---:|---:|---:|
| [2026-11-23](model-offloading/campaign-20261123T104721Z-e2a3aa26-offload-model-offloading-1/README.md) | main checkout, `2695cba` | 24/27 | 12.55 | 15.94 |
| [2026-11-18](model-offloading/campaign-20261118T120658Z-2f4fa5af-offload-model-offloading-1/README.md) | second checkout, `61d1f30` | 24/27 | 12.60 | 15.87 |

Both jobs pass the same checks per category: coding 9 of 9, math 9 of 9, reasoning 6 of 9.

Conditions of the new job:

- **Programs running on the host.** The bundle attests the consumer Ollama tray app, a Windows Ollama server, Microsoft Teams, the VMware tray and authorization service, the ChatGPT and Claude desktop apps and VS Code. No virtual machine was running. The attestation lists Windows programs only: the LM Studio desktop app was also open in the guest, and 1,576 MiB of VRAM were in use before the campaign.
- **Host paging.** A sampler on the Windows host (`typeperf`, every 2 s) saw about 10 GiB written out in the first three minutes of the campaign, while the artifact was verified, imported into Ollama and loaded; available host memory fell to 11 MiB in that time. The first category run began two and a half minutes after the start of the campaign. In the remaining ten minutes the sampler saw about 0.08 GiB written out, with 0.8 to 2.0 GiB of host memory available. The sampler's file is not part of the bundle, and the bundle itself records the host memory fit as unverified, as every WSL2 bundle does.

<!-- wsl-gemma4-ollama-2026-11-23:end -->

<!-- hardware-fit-wsl-2026-11-23:start -->

### Hardware fit in WSL2 of 2026-11-23

The [hardware-fit experiment](../../experiments/hardware-fit/README.md) asks which model artifact is the best fit for one hardware configuration when the weights, the cache and the compute buffers must stay inside GPU VRAM. Its first published results come from WSL2 (Ubuntu 26.04) on the host of `raider-windows`, on 2026-11-23 (UTC), on code revision `2695cba`: one measured job and one projection campaign with two cases. No result of this experiment is published for native Windows or native Ubuntu. (Native Windows results followed on 2026-12-04, for two other models: see [that section](#hardware-fit-of-gpt-oss-20b-and-medgemma-2-e4b-on-windows-2026-12-04).)

**Measured job** ([report](hardware-fit/campaign-20261123T060454Z-d3e0de27-fit-hardware-fit-1/README.md)). `qwen38-27b` at UD-Q4_K_XL, one SHA256-locked GGUF of 17,559,178,144 bytes, on KoboldCpp 1.124.2 with every layer requested on the GPU (`launch.gpu_layers` 999), context 8192 and 16 threads. The three smoke categories ran with one warm-up and three measured repetitions per task, temperature 0 and a 2,048-token output cap. The job succeeded with the verdict `in_vram`.

| Evidence | Value |
|---|---|
| Layers offloaded | 66 of 66. The model has 64 layers; the engine's placement line counts two more. |
| Model loads in the backend log | 1, none partial |
| Model buffer | 15,718 MiB on the GPU, 682 MiB on the host |
| Cache buffer | 528 MiB on the GPU, none on the CPU |
| Compute buffer | 533 MiB on the GPU |
| VRAM in use before the launch | 2,899 MiB |
| Sampled peak | 19,071 of 24,463 MiB. The capacity rule allows 22,415 MiB, which keeps the 2,048 MiB reserve free. |
| Rise, as recorded | 16,172 MiB, 97 % of the 16,746 MiB of weights. The notes below explain why this understates the model's share. |

| Category | Checks | Median wall s | Median output tok/s | Median first output s |
|---|---:|---:|---:|---:|
| coding | 9/9 | 2.58 | 26.9 | 0.52 |
| math | 9/9 | 2.78 | 27.2 | 0.52 |
| reasoning | 6/9 | 3.07 | 27.4 | 0.52 |

**Projection** ([report](hardware-fit/campaign-20261123T060120Z-252fece8-fit-hardware-fit-1/README.md)). Both cases evaluate the 430 GGUF artifacts of the candidate set `measured-models-gguf` at context 8192 against the Raider profile with the WSL limits: 24 GiB of VRAM with 2 GiB reserved, a 46 GiB RAM budget and 24 threads. The report is the generic one. It lists the candidates per verdict as requests under the heading "Measurements by harness and model"; every one of these rows is projected and none is measured. A verdict names the first limit an artifact exceeds, in the order VRAM, RAM, disk.

| Case | VRAM baseline (`gpu_baseline_gib`) | Free disk space | Fits | Exceeds VRAM | Exceeds disk | Shortlist |
|---|---:|---:|---:|---:|---:|---|
| `measured-models-gguf`, the shipped case | 2.06 GiB, declared | 854.3 GiB, measured on the virtual disk of the guest | 183 | 247 | 0 | Nine artifacts, led by `qwen35-35b-moe-iq4_xs`, `laguna-xs21-iq4_xs` and `deepseek-r1-32b-q3_k_xl` |
| `measured-models-gguf-as-found` | 2.98 GiB, from the reading before the run | 18.7 GiB, measured on the Windows volume | 0 | 268 | 162 | Empty |

What to keep in mind:

- **The free disk space of the guest is virtual.** The guest's filesystem is a virtual disk that grows on the Windows volume. It reported 854 GiB free while the Windows volume that backs it had 18.7 GiB. The as-found case measures the Windows volume, where the model file of the measured job lies. The disk rule of the policy asks for two copies of the artifact and 10 GiB of headroom, which is 18.81 GiB for the smallest artifact of the set. With 18.7 GiB free, all 430 artifacts exceed it, so nothing fits.
- **The two cases differ in two inputs.** The as-found case changes the disk and the VRAM baseline together. Both baselines include the 113 MiB by which the profile's nominal 24 GiB exceeds the 24,463 MiB the card reports. To that the shipped case adds the 1,994 MiB that were in use before the Windows validation run, and the as-found case the 2,931 MiB in use when it was written. The bundle does not say which programs held that memory. The higher baseline moves 21 more artifacts above the VRAM limit, among them seven of the nine artifacts of the shipped shortlist and all three named in the table. Recomputed with the same code, the as-found baseline with enough disk space gives 162 fitting artifacts and a shortlist of seven.
- **The measured artifact is not the shortlisted one.** For each model that has a fitting artifact of at least 4 bits per weight, the shortlist names the one with the most bits per weight; nine of the 17 models have one under the shipped case. For `qwen38-27b` that is UD-Q5_K_M, with 0.03 GiB of projected headroom. Under the as-found baseline UD-Q5_K_M exceeds the VRAM limit by 0.89 GiB. The measured job ran UD-Q4_K_XL, the artifact that was already on disk. The shipped case projects 2.09 GiB of headroom for it and the as-found case 1.17 GiB.
- **Projected and observed VRAM for the measured artifact.** The projection asks 17.85 GiB for it: 16.35 GiB of weights, 0.50 GiB of cache and the 1 GiB compute allowance. The buffers in the evidence record add up to 16.39 GiB on the GPU: 15.35 GiB of model, 0.52 GiB of cache and 0.52 GiB of compute. That is 1.47 GiB less than projected. Measured with the VRAM counter, the model accounts for about 16.8 GiB of the peak (next point), so the projection was on the safe side by about 1 GiB.
- **The other programs' share of VRAM fell during the launch.** The counter covers every program on the card. It read 2,899 to 2,908 MiB before the launch, 1,873 MiB in the last sample before the model's buffers appeared, and 1,840 MiB after the job. The rise in the record, 16,172 MiB or 97 % of the weights, is taken from the reading before the launch and understates the model's share by about 1 GiB. Against the 1,873 MiB level the model accounts for about 17,200 MiB of the peak, 103 % of the weights. The capacity check does not depend on this: the peak stayed 3,344 MiB below its limit.
- **The model file was not copied into the guest, which departs from the OS profile.** KoboldCpp loaded it from the Windows NTFS volume through `/mnt/c`. The metadata of each category run copies the OS profile of the catalog, whose `model_filesystem` entry describes the usual setup: the guest's virtual disk, "not /mnt/c". For this job the attestation in the resolved configuration is the accurate statement. The harness verifies the artifact before the launch and before each of the three category runs, so with the load the 16.35 GiB file was read five times, and the job took 12 minutes. Request times are measured after the load.
- **Programs running on the host.** The bundle attests the consumer Ollama tray app, a Windows Ollama server, Microsoft Teams, the VMware tray and authorization service, a running VMware virtual machine, the ChatGPT and Claude desktop apps and VS Code, and the LM Studio desktop app open in the guest with no model loaded. The virtual machine was idle and held most of the host memory: about 600 MiB of 63 GiB was available on the Windows host before the run.
- **Host paging.** A sampler on the Windows host (`typeperf`, every 2 s) saw pages written out in 14 of the 361 samples of the run, about 0.05 GiB in total, and none in its last four minutes. In the eight seconds after the job ended it saw about 1.25 GiB written out. Available host memory fell to 5 MiB when the backend started, between the first read of the model file and its load, and stayed between 3.5 and 4.2 GiB from the sixth minute on. The sampler's file is not part of the bundle.
- **One harness at first.** Ollama imports a copy of the weights into its store, and a second 16.35 GiB copy would have left the Windows volume about 2 GiB, so it was not run in this campaign. LM Studio was not run either: the earlier WSL2 runs imported its models by hard link, which needs the file on the guest's own disk, and its symbolic-link import had not been tried. Both were measured later that day ([section above](#hardware-fit-on-ollama-and-lm-studio-in-wsl2-of-2026-11-23)). llama.cpp and ik_llama.cpp are not installed in the guest.
- **No platform comparison.** The only native Windows measured run of this artifact is the unpublished validation run that [docs/VALIDATION.md](../VALIDATION.md#hardware-fit) records: the same artifact on Ollama 0.40.15, also `in_vram` with 66 of 66 layers, 24 of 27 checks at about 33 output tokens per second. Harness and platform both differ from the job above, so the two rates do not compare the platforms.

<!-- hardware-fit-wsl-2026-11-23:end -->

<!-- rerun-2026-11-15:start -->

### Rerun of 2026-11-15

The offload matrix and the routing smoke ran again on the same host on 2026-11-15, to see whether the published figures repeat. All seventeen models of the matrix were measured again, the five slow ones on 2026-11-15 to 2026-11-16.

The runs use the same harness builds (Ollama 0.40.15, KoboldCpp 1.124.2, LM Studio 0.4.28+2), the same SHA256-locked GGUF files, the same placement policy, the same smoke suites, one warm-up and three measured repetitions per task, temperature 0 and the same 2,048-token output cap as the first measurements of 2026-11-08 to 2026-11-11. Two things differed, as each bundle records them.

- **Code revision.** The first matrix ran on the commits of its own days. The rerun ran on `4c11da3` for `qwen38-27b`, `deepseek-r1-32b`, `deepseek-r1-70b`, `kimi-dev-72b`, `phi4-reasoning-plus`, `nemotron-super-49b`; `e69e23c` for `kimi-linear-48b`, `gemma4-31b`, `gemma4-26b-moe`, `laguna-xs21`, `nemotron-nano-30b`, `qwen35-35b-moe`, `mistral-small31`, `gemma3-27b`, `llama33-70b`, `llama31-70b`, `llama3-70b`; `4c11da3` adds a retry of a refused heartbeat write on Windows and changes no measurement.
- **Programs running on the host.** The first matrix attested VMware, the consumer Ollama tray app and Teams closed. The rerun attests the tray app idle with no model loaded, Teams, the VMware tray and authorization service (no virtual machine), the ProtonVPN client and the ChatGPT and Claude desktop apps running, and, from the first LM Studio job on, LM Studio's own desktop app, which the harness starts.

Checks are those passed out of the 27 measured requests of the three categories; wall time and rate are medians over the measured requests. Each row compares the newest succeeded job of the first measurement with the rerun.

| Model | Harness | Checks first | Checks rerun | Wall s first | Wall s rerun | Wall difference | Output tok/s first | Output tok/s rerun | Rate difference |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `kimi-linear-48b` | Ollama | 24/27 | 24/27 | 0.139 | 0.141 | 1.7 % | 16.56 | 16.27 | -1.8 % |
| `kimi-linear-48b` | KoboldCpp | 24/27 | 24/27 | 0.573 | 0.574 | 0.2 % | 3.52 | 3.54 | 0.4 % |
| `kimi-linear-48b` | LM Studio | 24/27 | 24/27 | 0.134 | 0.143 | 7.1 % | 16.45 | 16.44 | -0.0 % |
| `qwen38-27b` | Ollama | 24/27 | 24/27 | 16.833 | 17.557 | 4.3 % | 3.57 | 3.43 | -3.9 % |
| `qwen38-27b` | KoboldCpp | 24/27 | 24/27 | 24.003 | 24.735 | 3.0 % | 3.52 | 3.47 | -1.2 % |
| `qwen38-27b` | LM Studio | 24/27 | 24/27 | 7.747 | 7.916 | 2.2 % | 6.40 | 6.44 | 0.6 % |
| `gemma4-31b` | Ollama | 24/27 | 24/27 | 51.559 | 50.177 | -2.7 % | 3.30 | 3.39 | 2.8 % |
| `gemma4-31b` | KoboldCpp | 21/27 | 21/27 | 0.840 | 0.839 | -0.1 % | 2.63 | 2.55 | -3.0 % |
| `gemma4-31b` | LM Studio | 24/27 | 24/27 | 60.154 | 58.833 | -2.2 % | 2.48 | 2.53 | 2.3 % |
| `gemma4-26b-moe` | KoboldCpp | 21/27 | 21/27 | 0.590 | 0.582 | -1.4 % | 3.53 | 3.53 | -0.1 % |
| `gemma4-26b-moe` | LM Studio | 21/27 | 21/27 | 14.579 | 14.511 | -0.5 % | 13.57 | 13.63 | 0.4 % |
| `laguna-xs21` | Ollama | 15/27 | 15/27 | 14.481 | 14.705 | 1.5 % | 32.01 | 31.55 | -1.4 % |
| `laguna-xs21` | KoboldCpp | 3/27 | 3/27 | 2.218 | 2.250 | 1.4 % | 27.05 | 26.67 | -1.4 % |
| `laguna-xs21` | LM Studio | 15/27 | 12/27 | 15.583 | 15.354 | -1.5 % | 27.30 | 27.16 | -0.5 % |
| `nemotron-nano-30b` | Ollama | 24/27 | 24/27 | 2.249 | 2.300 | 2.3 % | 29.82 | 29.19 | -2.1 % |
| `nemotron-nano-30b` | KoboldCpp | 3/27 | 3/27 | 1.079 | 1.102 | 2.1 % | 19.73 | 22.29 | 13.0 % |
| `nemotron-nano-30b` | LM Studio | 24/27 | 24/27 | 4.496 | 4.625 | 2.9 % | 14.71 | 14.43 | -1.9 % |
| `qwen35-35b-moe` | Ollama | 21/27 | 21/27 | 12.283 | 12.861 | 4.7 % | 29.97 | 29.15 | -2.7 % |
| `qwen35-35b-moe` | KoboldCpp | 18/27 | 18/27 | 0.683 | 0.661 | -3.3 % | 10.26 | 10.37 | 1.1 % |
| `qwen35-35b-moe` | LM Studio | 24/27 | 21/27 | 7.163 | 7.712 | 7.7 % | 43.06 | 40.47 | -6.0 % |
| `mistral-small31` | Ollama | 6/27 | 6/27 | 2.426 | 2.485 | 2.4 % | 2.89 | 2.82 | -2.4 % |
| `mistral-small31` | KoboldCpp | 6/27 | 6/27 | 6.102 | 7.679 | 25.8 % | 2.78 | 2.25 | -19.0 % |
| `mistral-small31` | LM Studio | 6/27 | 6/27 | 4.298 | 4.482 | 4.3 % | 2.33 | 2.24 | -3.8 % |
| `gemma3-27b` | Ollama | 18/27 | 18/27 | 1.434 | 1.530 | 6.7 % | 2.83 | 2.63 | -7.1 % |
| `gemma3-27b` | KoboldCpp | 18/27 | 18/27 | 1.341 | 1.290 | -3.8 % | 3.18 | 3.12 | -2.1 % |
| `gemma3-27b` | LM Studio | 18/27 | 18/27 | 1.894 | 1.904 | 0.5 % | 2.11 | 2.10 | -0.5 % |
| `llama33-70b` | Ollama | 15/27 | 15/27 | 1.140 | 1.162 | 1.9 % | 2.65 | 2.54 | -3.9 % |
| `llama33-70b` | KoboldCpp | 15/27 | 15/27 | 1.351 | 1.387 | 2.7 % | 2.22 | 2.16 | -2.6 % |
| `llama33-70b` | LM Studio | 15/27 | 15/27 | 1.340 | 1.367 | 2.0 % | 2.26 | 2.15 | -5.0 % |
| `llama31-70b` | Ollama | 0/27 | 0/27 | 10.156 | 10.472 | 3.1 % | 2.67 | 2.59 | -3.1 % |
| `llama31-70b` | KoboldCpp | 12/27 | 12/27 | 2.471 | 2.524 | 2.1 % | 2.43 | 2.38 | -2.1 % |
| `llama31-70b` | LM Studio | 0/27 | 0/27 | 10.557 | 13.997 | 32.6 % | 2.28 | 2.14 | -6.0 % |
| `llama3-70b` | Ollama | 15/27 | 15/27 | 1.133 | 1.388 | 22.5 % | 2.66 | 2.17 | -18.5 % |
| `llama3-70b` | KoboldCpp | 15/27 | 15/27 | 1.343 | 1.400 | 4.2 % | 2.23 | 2.14 | -4.1 % |
| `llama3-70b` | LM Studio | 15/27 | 15/27 | 1.324 | 1.674 | 26.4 % | 2.27 | 2.15 | -5.1 % |
| `deepseek-r1-32b` | Ollama | 3/27 | 3/27 | 88.235 | 95.150 | 7.8 % | 3.45 | 3.20 | -7.3 % |
| `deepseek-r1-32b` | KoboldCpp | 6/27 | 6/27 | 87.009 | 106.025 | 21.9 % | 3.49 | 3.49 | -0.2 % |
| `deepseek-r1-32b` | LM Studio | 3/27 | 6/27 | 120.749 | 119.025 | -1.4 % | 2.60 | 2.60 | -0.2 % |
| `deepseek-r1-70b` | Ollama | 6/27 | 6/27 | 151.695 | 151.894 | 0.1 % | 2.67 | 2.66 | -0.1 % |
| `deepseek-r1-70b` | KoboldCpp | 3/27 | 3/27 | 161.898 | 161.804 | -0.1 % | 2.63 | 2.63 | 0.0 % |
| `deepseek-r1-70b` | LM Studio | 6/27 | 3/27 | 201.866 | 165.141 | -18.2 % | 2.26 | 2.27 | 0.3 % |
| `kimi-dev-72b` | Ollama | 0/27 | 0/27 | 93.038 | 93.100 | 0.1 % | 2.36 | 2.36 | 0.0 % |
| `kimi-dev-72b` | KoboldCpp | 0/27 | 0/27 | 116.817 | 116.684 | -0.1 % | 2.36 | 2.36 | 0.2 % |
| `phi4-reasoning-plus` | Ollama | 0/27 | 0/27 | 393.698 | 391.254 | -0.6 % | 5.20 | 5.23 | 0.6 % |
| `phi4-reasoning-plus` | KoboldCpp | 15/27 | 15/27 | 0.605 | 0.596 | -1.6 % | 3.42 | 3.45 | 0.8 % |
| `phi4-reasoning-plus` | LM Studio | 0/27 | 0/27 | 68.649 | 68.099 | -0.8 % | 4.25 | 4.26 | 0.2 % |
| `nemotron-super-49b` | Ollama | 12/27 | 12/27 | 160.290 | 160.209 | -0.1 % | 3.07 | 3.07 | 0.2 % |
| `nemotron-super-49b` | KoboldCpp | 15/27 | 15/27 | 184.472 | 183.322 | -0.6 % | 3.02 | 3.03 | 0.4 % |
| `nemotron-super-49b` | LM Studio | 12/27 | 9/27 | 254.577 | 240.082 | -5.7 % | 2.65 | 2.64 | -0.2 % |

49 model and harness pairs have a succeeded run in both measurements; 44 pass the same number of checks. Median absolute difference: 2.2 % in median wall time per request, 1.8 % in median output tokens per second; largest 32.6 % and 19.0 %.

- All 5 pairs whose checks differ are on LM Studio. The 33 Ollama and KoboldCpp pairs pass the same number of checks in both measurements.
- `laguna-xs21` on LM Studio passes 15 checks in the first measurement and 12 in the rerun: `math-arithmetic` passed 3 of 3 repetitions at 1,345 output tokens and passed 0 of 3 at 1,580 output tokens. The three repetitions of a task gave the same answer in each measurement, so a changed task moves the count by three.
- `qwen35-35b-moe` on LM Studio passes 24 checks in the first measurement and 21 in the rerun: `coding-json-read` passed 3 of 3 repetitions at 761 output tokens and passed 0 of 3 at 2,048 output tokens with the answer cut at the output cap. The three repetitions of a task gave the same answer in each measurement, so a changed task moves the count by three.
- `deepseek-r1-32b` on LM Studio passes 3 checks in the first measurement and 6 in the rerun: `coding-json-read` passed 0 of 3 repetitions at 378 output tokens and passed 3 of 3 at 309 output tokens. The three repetitions of a task gave the same answer in each measurement, so a changed task moves the count by three.
- `deepseek-r1-70b` on LM Studio passes 6 checks in the first measurement and 3 in the rerun: `reasoning-order` passed 3 of 3 repetitions at 267 output tokens and passed 0 of 3 at 352 output tokens. The three repetitions of a task gave the same answer in each measurement, so a changed task moves the count by three.
- `nemotron-super-49b` on LM Studio passes 12 checks in the first measurement and 9 in the rerun: `reasoning-order` passed 3 of 3 repetitions at 584 output tokens and passed 0 of 3 at 361 output tokens. The three repetitions of a task gave the same answer in each measurement, so a changed task moves the count by three.
- Larger speed differences: `nemotron-nano-30b` on KoboldCpp 1.079 to 1.102 s per request (+2.1 %) and 19.73 to 22.29 tokens per second (+13.0 %); `mistral-small31` on KoboldCpp 6.102 to 7.679 s per request (+25.8 %) and 2.78 to 2.25 tokens per second (-19.0 %); `llama31-70b` on LM Studio 10.557 to 13.997 s per request (+32.6 %) and 2.28 to 2.14 tokens per second (-6.0 %); `llama3-70b` on Ollama 1.133 to 1.388 s per request (+22.5 %) and 2.66 to 2.17 tokens per second (-18.5 %); `llama3-70b` on LM Studio 1.324 to 1.674 s per request (+26.4 %) and 2.27 to 2.15 tokens per second (-5.1 %); `deepseek-r1-32b` on KoboldCpp 87.009 to 106.025 s per request (+21.9 %) and 3.49 to 3.49 tokens per second (-0.2 %); `deepseek-r1-70b` on LM Studio 201.866 to 165.141 s per request (-18.2 %) and 2.26 to 2.27 tokens per second (+0.3 %). Every other pair differs by under 10 % on both figures. The programs listed above are one candidate cause; it was not tested.
- `gemma4-26b-moe` on Ollama: no succeeded job in either measurement. The job failed in the rerun with `Error: invalid split GGUF: split GGUF "google_gemma-4-26B-A4B-it-bf16-00001-of-00002.gguf" has 1 shards, expected 2`.
- `kimi-dev-72b` on LM Studio: no succeeded job in either measurement. The job failed in the rerun because 1 warm-up request ended in TimeoutError; 27 of 27 measured requests completed.
- Routing smoke: decision accuracy is 1.0 for both routers in both runs. Median latency per decision, first run to rerun: nimble 50 to 61 ms for coding and 50 to 59 ms for math; tev1 27 to 29 ms for coding and 29 to 45 ms for math. Each cell is three requests.

<!-- rerun-2026-11-15:end -->

<!-- wsl-lmstudio-2026-11-22:start -->

### WSL2 LM Studio measurement of 2026-11-22

LM Studio 0.4.28+2 ran all seventeen models of the offload matrix in WSL2 (Ubuntu 26.04) on the host of `raider-windows`, on 2026-11-22 (UTC). It completes the WSL2 matrix: Ollama and KoboldCpp were measured on 2026-11-17 and 2026-11-18 (next section), when LM Studio was not yet installed in the guest. Every job succeeded with its 27 measured requests and no failed warm-up. The runs use the same SHA256-locked GGUF files, the same placement policy, the same smoke suites, one warm-up and three measured repetitions per task, temperature 0, the same 2,048-token output cap and the same 900 s request deadline as the Windows LM Studio runs, on code revision `7e46068`. The Windows columns are the newest succeeded Windows LM Studio job of the same model; `kimi-dev-72b` has no succeeded Windows LM Studio job, so its Windows figures come from the newest Windows job, which is recorded as failed although its measured requests completed. Models are listed newest WSL run first.

What differs from the Windows LM Studio runs, in addition to the operating system:

- **LM Studio build.** The version is 0.4.28+2 on both platforms: the Windows desktop app there, the vendor's Linux AppImage here, run as the desktop app under WSLg because the managed runs need it open. The vendor publishes no checksum for the AppImage; the SHA-256 observed for the installed file is in `placement_notes` of every resolved configuration (it starts `a3e6cf823369`).
- **Guest memory.** All seventeen jobs ran with `.wslconfig` memory=52GB (guest MemTotal 51.0 GiB) and no swap. The Ollama and KoboldCpp jobs of ten of these models ran with the WSL defaults instead (next section), so the three harnesses are not at one memory setting for those models.
- **RAM budget and GPU share.** The harness plans placement with a 46 GiB RAM budget in WSL and 52 GiB on Windows. LM Studio takes the GPU share as a ratio, not a layer count: 0.247 to 0.488 here, the same ratio as the Windows job for all seventeen models. The layer split LM Studio chose is not in its log.
- **Model import.** LM Studio imports each GGUF by hard link (`import_mode` in the resolved configuration), so no second copy of the weights is written.
- **Programs running on the host.** Every bundle attests the LM Studio desktop app open in the guest, and on the Windows side at the start of the job: consumer Ollama tray app, a Windows Ollama server, Microsoft Teams, VMware tray, VMware authorization service, ProtonVPN client, ChatGPT desktop app, Claude desktop app. BIOS, RAM speed, MSI power profile, MUX mode and GPU power limit are carried from the Windows attestation of 2026-11-08 and were not read again.
- **Memory fit.** The harness records no Windows-host memory counters for a WSL run, so `fits_within_installed_ram` is `unverified` in every bundle. The guest paging flag is set in 0 of the 51 category records; the guest had no swap. Peak memory in use in the guest was 19.1 to 50.4 GiB of 51.0 GiB (highest: `gemma4-26b-moe` 50.4 GiB, `kimi-dev-72b` 38.0 GiB, `nemotron-nano-30b` 35.0 GiB). Peak GPU memory was 4.1 to 20.0 GiB of 23.9 GiB (lowest: `nemotron-nano-30b` 4.1 GiB).

Checks are those passed out of the 27 measured requests of the three categories; wall time and rate are medians over the measured requests.

| Model | Checks Windows | Checks WSL | Wall s Windows | Wall s WSL | Wall difference | Output tok/s Windows | Output tok/s WSL | Rate difference |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `gemma4-26b-moe` | 21/27 | 21/27 | 14.511 | 14.528 | 0.1 % | 13.63 | 13.68 | 0.4 % |
| `kimi-dev-72b` | 0/27 (job recorded as failed) | 0/27 | 129.105 | 114.592 | -11.2 % | 1.88 | 1.91 | 1.4 % |
| `mistral-small31` | 6/27 | 6/27 | 4.482 | 4.151 | -7.4 % | 2.24 | 2.41 | 7.6 % |
| `deepseek-r1-70b` | 3/27 | 3/27 | 165.141 | 212.993 | 29.0 % | 2.27 | 2.25 | -0.5 % |
| `llama3-70b` | 15/27 | 15/27 | 1.674 | 1.326 | -20.8 % | 2.15 | 2.26 | 5.2 % |
| `llama31-70b` | 0/27 | 0/27 | 13.997 | 13.800 | -1.4 % | 2.14 | 2.26 | 5.5 % |
| `llama33-70b` | 15/27 | 15/27 | 1.367 | 1.327 | -2.9 % | 2.15 | 2.26 | 5.2 % |
| `qwen35-35b-moe` | 21/27 | 27/27 | 7.712 | 7.561 | -2.0 % | 40.47 | 42.41 | 4.8 % |
| `laguna-xs21` | 12/27 | 15/27 | 15.354 | 15.481 | 0.8 % | 27.16 | 27.00 | -0.6 % |
| `nemotron-super-49b` | 9/27 | 12/27 | 240.082 | 255.777 | 6.5 % | 2.64 | 2.63 | -0.3 % |
| `deepseek-r1-32b` | 6/27 | 6/27 | 119.024 | 104.094 | -12.5 % | 2.60 | 2.88 | 11.1 % |
| `gemma4-31b` | 24/27 | 24/27 | 58.833 | 52.970 | -10.0 % | 2.53 | 2.81 | 11.1 % |
| `phi4-reasoning-plus` | 0/27 | 0/27 | 68.099 | 65.918 | -3.2 % | 4.26 | 4.39 | 3.2 % |
| `qwen38-27b` | 24/27 | 24/27 | 7.916 | 7.250 | -8.4 % | 6.44 | 7.03 | 9.2 % |
| `gemma3-27b` | 18/27 | 18/27 | 1.904 | 1.699 | -10.8 % | 2.10 | 2.35 | 12.1 % |
| `nemotron-nano-30b` | 24/27 | 24/27 | 4.625 | 5.094 | 10.1 % | 14.43 | 14.49 | 0.4 % |
| `kimi-linear-48b` | 24/27 | 24/27 | 0.143 | 0.138 | -3.5 % | 16.44 | 15.45 | -6.0 % |

All 17 models have 27 completed measured requests on both platforms; 14 pass the same number of checks. Median absolute difference: 7.4 % in median wall time per request, 5.2 % in median output tokens per second; largest 29.0 % and 12.1 %.

- 3 models pass a different number of checks; the other 14 pass the same number on both platforms.
- `qwen35-35b-moe` passes 21 checks on Windows and 27 in WSL: `coding-json-read` passed 0 of 3 repetitions on Windows (2048 output tokens) and 3 of 3 in WSL (389 output tokens); `reasoning-logic` passed 0 of 3 repetitions on Windows (328 output tokens) and 3 of 3 in WSL (373 output tokens).
- `laguna-xs21` passes 12 checks on Windows and 15 in WSL: `math-arithmetic` passed 0 of 3 repetitions on Windows (1580 output tokens) and 3 of 3 in WSL (1310 output tokens).
- `nemotron-super-49b` passes 9 checks on Windows and 12 in WSL: `reasoning-order` passed 0 of 3 repetitions on Windows (361 output tokens) and 3 of 3 in WSL (428 output tokens).
- Larger speed differences (wall time beyond 25 % or rate beyond 10 %), Windows to WSL: `deepseek-r1-70b` 165.141 to 212.993 s per request (+29.0 %) and 2.27 to 2.25 tokens per second (-0.5 %); `deepseek-r1-32b` 119.024 to 104.094 s per request (-12.5 %) and 2.60 to 2.88 tokens per second (+11.1 %); `gemma3-27b` 1.904 to 1.699 s per request (-10.8 %) and 2.10 to 2.35 tokens per second (+12.1 %); `gemma4-31b` 58.833 to 52.970 s per request (-10.0 %) and 2.53 to 2.81 tokens per second (+11.1 %). The bundles do not show a cause.
- `kimi-dev-72b`: no Windows LM Studio job of this model is recorded as succeeded. The newest (bundle `campaign-20261116T080605Z-9fa41c54`) is recorded as failed because 1 warm-up request ended in `TimeoutError` after 900 s, while 27 of 27 measured requests completed; those are the Windows figures of its row. In WSL every warm-up and measured request of the model completed within the same 900 s deadline.

<!-- wsl-lmstudio-2026-11-22:end -->

<!-- wsl-2026-11-18:start -->

### WSL2 measurement of 2026-11-17 and 2026-11-18

The offload matrix and the routing smoke ran in WSL2 (Ubuntu 26.04) on the host of `raider-windows`, to compare the two platforms on the same laptop. All seventeen models of the matrix were run on Ollama 0.40.16 and KoboldCpp 1.124.2; every pair has a job with measured requests, the Ollama job of `gemma4-26b-moe` after a change of the launcher (see below). LM Studio was not installed in the guest at that time; it was measured on 2026-11-22 and has [its own section](#wsl2-lm-studio-measurement-of-2026-11-22). The runs use the same SHA256-locked GGUF files, the same placement policy, the same smoke suites, one warm-up and three measured repetitions per task, temperature 0 and the same 2,048-token output cap, on code revision `7e46068`, except `gemma4-26b-moe` on Ollama on `61d1f30`. The Windows columns are the newest succeeded Windows measurement of the same model and harness, the rerun of 2026-11-15 for every pair that has one; the Ollama job of `gemma4-26b-moe` has no succeeded Windows job. Models are listed newest WSL run first.

What differs from the Windows runs, in addition to the operating system:

- **Guest memory, `.wslconfig` memory=52GB (guest MemTotal 51.0 GiB), no swap** (seven models, listed newest first): `gemma4-26b-moe`, `kimi-dev-72b`, `deepseek-r1-70b`, `llama3-70b`, `llama33-70b`, `llama31-70b`, `mistral-small31`.
- **Guest memory, WSL defaults (guest MemTotal 31.1 GiB), 8 GiB swap** (ten models, listed newest first): `nemotron-super-49b`, `phi4-reasoning-plus`, `deepseek-r1-32b`, `gemma3-27b`, `qwen35-35b-moe`, `nemotron-nano-30b`, `laguna-xs21`, `gemma4-31b`, `qwen38-27b`, `kimi-linear-48b`.
- **Harness builds.** Ollama is 0.40.16 in WSL and was 0.40.15 on Windows; KoboldCpp 1.124.2 is the same release, built for Linux in WSL. The LM Studio rows are in the [LM Studio section](#wsl2-lm-studio-measurement-of-2026-11-22).
- **RAM budget.** The harness plans placement with a 46 GiB RAM budget in WSL and 52 GiB on Windows; GPU layers and threads are the same.
- **Launcher change for one job.** The Ollama job of `gemma4-26b-moe` ran on code revision `61d1f30`, which is `7e46068` plus one commit that makes the managed Ollama launcher import a GGUF split into parts from the directory of its parts. The worker refuses a checkout with uncommitted changes, so that job ran from a second checkout of the repository in the guest at that commit, with the same model files, Ollama install and operator tooling; the other jobs ran from the checkout at `7e46068`. The commit changes `src/llm_eval/launch.py`, its test and `docs/PLATFORMS.md` and nothing else.
- **Programs running on the host.** The WSL offload bundles attest the consumer Ollama tray app, a Windows Ollama server, Teams, the VMware tray and authorization service, the LM Studio desktop app, the ProtonVPN client and the ChatGPT and Claude desktop apps as running on the Windows side. BIOS, RAM speed, MSI power profile, MUX mode and GPU power limit are carried from the Windows attestation of 2026-11-08 and were not read again.
- **Memory fit.** The harness records no Windows-host memory counters for a WSL run, so `fits_within_installed_ram` is `unverified` in every offload bundle and no Windows host paging figure is published for these runs. The harness's guest paging flag (guest swap in or out grew during a category) is set in 53 of the 60 category records of the default-memory jobs and in 0 of the 42 category records of the capped jobs. This is paging inside the guest, not on the Windows host.
- **Guest swap.** The ten default-memory runs had 8 GiB of swap and used 0.00 to 2.69 GiB of it at peak (highest: `qwen38-27b` on KoboldCpp 2.69 GiB, `kimi-linear-48b` on KoboldCpp 2.34 GiB, `qwen38-27b` on Ollama 2.13 GiB); the capped runs had swap disabled.

Checks are those passed out of the 27 measured requests of the three categories; wall time and rate are medians over the measured requests. Each row compares the newest succeeded Windows job with the WSL job. A dash is a figure the job does not have: the Ollama job of `gemma4-26b-moe` failed on Windows, so its row has no Windows figures. The `kimi-dev-72b` Ollama row is the third WSL job of that model, run with a longer request deadline than the rest, and the `gemma4-26b-moe` Ollama row is the second, run on a changed launcher; the bullets below the table say how they differ.

| Model | Harness | WSL guest memory | Checks Windows | Checks WSL | Wall s Windows | Wall s WSL | Wall difference | Output tok/s Windows | Output tok/s WSL | Rate difference |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `gemma4-26b-moe` | Ollama | capped, 51.0 GiB, no swap | - | 24/27 | - | 12.600 | - | - | 15.87 | - |
| `gemma4-26b-moe` | KoboldCpp | capped, 51.0 GiB, no swap | 21/27 | 21/27 | 0.582 | 0.524 | -10.0 % | 3.53 | 3.83 | 8.4 % |
| `kimi-dev-72b` | Ollama | capped, 51.0 GiB, no swap | 0/27 | 0/27 | 93.100 | 94.618 | 1.6 % | 2.36 | 2.33 | -1.4 % |
| `kimi-dev-72b` | KoboldCpp | capped, 51.0 GiB, no swap | 0/27 | 0/27 | 116.684 | 111.563 | -4.4 % | 2.36 | 2.27 | -4.2 % |
| `deepseek-r1-70b` | Ollama | capped, 51.0 GiB, no swap | 6/27 | 6/27 | 151.894 | 179.968 | 18.5 % | 2.66 | 2.62 | -1.5 % |
| `deepseek-r1-70b` | KoboldCpp | capped, 51.0 GiB, no swap | 3/27 | 3/27 | 161.804 | 160.305 | -0.9 % | 2.63 | 2.59 | -1.7 % |
| `llama3-70b` | Ollama | capped, 51.0 GiB, no swap | 15/27 | 15/27 | 1.388 | 1.140 | -17.8 % | 2.17 | 2.63 | 21.3 % |
| `llama3-70b` | KoboldCpp | capped, 51.0 GiB, no swap | 15/27 | 15/27 | 1.400 | 1.339 | -4.4 % | 2.14 | 2.24 | 4.6 % |
| `llama33-70b` | Ollama | capped, 51.0 GiB, no swap | 15/27 | 15/27 | 1.162 | 1.143 | -1.6 % | 2.54 | 2.63 | 3.3 % |
| `llama33-70b` | KoboldCpp | capped, 51.0 GiB, no swap | 15/27 | 15/27 | 1.387 | 1.336 | -3.7 % | 2.16 | 2.24 | 3.8 % |
| `llama31-70b` | Ollama | capped, 51.0 GiB, no swap | 0/27 | 0/27 | 10.472 | 10.327 | -1.4 % | 2.59 | 2.62 | 1.0 % |
| `llama31-70b` | KoboldCpp | capped, 51.0 GiB, no swap | 12/27 | 12/27 | 2.524 | 2.497 | -1.1 % | 2.38 | 2.36 | -0.7 % |
| `mistral-small31` | Ollama | capped, 51.0 GiB, no swap | 6/27 | 6/27 | 2.485 | 2.465 | -0.8 % | 2.82 | 2.84 | 0.8 % |
| `mistral-small31` | KoboldCpp | capped, 51.0 GiB, no swap | 6/27 | 6/27 | 7.679 | 6.128 | -20.2 % | 2.25 | 2.76 | 22.6 % |
| `nemotron-super-49b` | Ollama | default, 31.1 GiB, swap | 12/27 | 12/27 | 160.209 | 170.017 | 6.1 % | 3.07 | 3.02 | -1.7 % |
| `nemotron-super-49b` | KoboldCpp | default, 31.1 GiB, swap | 15/27 | 15/27 | 183.322 | 188.387 | 2.8 % | 3.03 | 2.92 | -3.5 % |
| `phi4-reasoning-plus` | Ollama | default, 31.1 GiB, swap | 0/27 | 0/27 | 391.254 | 396.831 | 1.4 % | 5.23 | 5.16 | -1.4 % |
| `phi4-reasoning-plus` | KoboldCpp | default, 31.1 GiB, swap | 15/27 | 15/27 | 0.596 | 0.627 | 5.2 % | 3.45 | 3.54 | 2.5 % |
| `deepseek-r1-32b` | Ollama | default, 31.1 GiB, swap | 3/27 | 3/27 | 95.150 | 87.632 | -7.9 % | 3.20 | 3.47 | 8.4 % |
| `deepseek-r1-32b` | KoboldCpp | default, 31.1 GiB, swap | 6/27 | 6/27 | 106.025 | 91.724 | -13.5 % | 3.49 | 3.38 | -3.0 % |
| `gemma3-27b` | Ollama | default, 31.1 GiB, swap | 18/27 | 18/27 | 1.530 | 1.405 | -8.2 % | 2.63 | 2.85 | 8.2 % |
| `gemma3-27b` | KoboldCpp | default, 31.1 GiB, swap | 18/27 | 18/27 | 1.290 | 1.420 | 10.1 % | 3.12 | 2.96 | -4.8 % |
| `qwen35-35b-moe` | Ollama | default, 31.1 GiB, swap | 21/27 | 21/27 | 12.861 | 13.996 | 8.8 % | 29.15 | 27.72 | -4.9 % |
| `qwen35-35b-moe` | KoboldCpp | default, 31.1 GiB, swap | 18/27 | 18/27 | 0.661 | 0.769 | 16.3 % | 10.37 | 9.85 | -5.1 % |
| `nemotron-nano-30b` | Ollama | default, 31.1 GiB, swap | 24/27 | 24/27 | 2.300 | 2.429 | 5.6 % | 29.19 | 27.02 | -7.4 % |
| `nemotron-nano-30b` | KoboldCpp | default, 31.1 GiB, swap | 3/27 | 3/27 | 1.102 | 0.648 | -41.2 % | 22.29 | 6.18 | -72.3 % |
| `laguna-xs21` | Ollama | default, 31.1 GiB, swap | 15/27 | 21/27 | 14.705 | 16.113 | 9.6 % | 31.55 | 29.81 | -5.5 % |
| `laguna-xs21` | KoboldCpp | default, 31.1 GiB, swap | 3/27 | 3/27 | 2.250 | 3.925 | 74.4 % | 26.67 | 25.02 | -6.2 % |
| `gemma4-31b` | Ollama | default, 31.1 GiB, swap | 24/27 | 24/27 | 50.177 | 50.640 | 0.9 % | 3.39 | 3.36 | -0.9 % |
| `gemma4-31b` | KoboldCpp | default, 31.1 GiB, swap | 21/27 | 21/27 | 0.839 | 0.891 | 6.2 % | 2.55 | 2.53 | -0.7 % |
| `qwen38-27b` | Ollama | default, 31.1 GiB, swap | 24/27 | 24/27 | 17.557 | 16.411 | -6.5 % | 3.43 | 3.65 | 6.4 % |
| `qwen38-27b` | KoboldCpp | default, 31.1 GiB, swap | 24/27 | 24/27 | 24.735 | 23.847 | -3.6 % | 3.47 | 3.52 | 1.3 % |
| `kimi-linear-48b` | Ollama | default, 31.1 GiB, swap | 24/27 | 24/27 | 0.141 | 0.136 | -3.3 % | 16.27 | 15.80 | -2.8 % |
| `kimi-linear-48b` | KoboldCpp | default, 31.1 GiB, swap | 24/27 | 24/27 | 0.574 | 0.524 | -8.6 % | 3.54 | 3.82 | 7.9 % |

33 model and harness pairs have a succeeded run on both platforms; 32 pass the same number of checks. Median absolute difference: 6.1 % in median wall time per request, 3.8 % in median output tokens per second; largest 74.4 % and 72.3 %.

- 1 pair passes a different number of checks; the other 32 pass the same number on both platforms.
- `laguna-xs21` on Ollama passes 15 checks on Windows and 21 in WSL: `math-arithmetic` passed 0 of 3 repetitions on Windows (1666 output tokens) and 3 of 3 in WSL (1064 output tokens); `math-probability` passed 0 of 3 repetitions on Windows (692 output tokens) and 3 of 3 in WSL (482 output tokens). The three repetitions of a task gave the same answer on each platform, so a changed task moves the count by three.
- Larger speed differences (wall time beyond 25 % or rate beyond 10 %), Windows to WSL: `laguna-xs21` on KoboldCpp 2.250 to 3.925 s per request (+74.4 %) and 26.67 to 25.02 tokens per second (-6.2 %); `nemotron-nano-30b` on KoboldCpp 1.102 to 0.648 s per request (-41.2 %) and 22.29 to 6.18 tokens per second (-72.3 %); `mistral-small31` on KoboldCpp 7.679 to 6.128 s per request (-20.2 %) and 2.25 to 2.76 tokens per second (+22.6 %); `llama3-70b` on Ollama 1.388 to 1.140 s per request (-17.8 %) and 2.17 to 2.63 tokens per second (+21.3 %). The bundles do not show a cause.
- `kimi-dev-72b` on Ollama ran three times in WSL, and the row above is the third. The 900 s request deadline of the first two jobs ended a warm-up request; the third ran with a longer deadline:
  - **First job** (bundle `campaign-20261118T014808Z-cc8eec8c`, recorded as failed): its `coding-json-read` warm-up request ended in `AttributeError` after 900 s, at the request deadline of 900 s, where the harness records `TimeoutError` elsewhere (no traceback is published). All 27 measured requests completed (median wall time 94.961 s, 2.32 output tokens per second).
  - **Second job**, same settings, not published: it failed the same way, with the warm-up of the same task ending in `AttributeError` after 900.004 s while its 27 measured requests completed.
  - **Third job** (the row above, bundle `campaign-20261118T091847Z-e5ed63b4`, succeeded): the request deadline was 1800 s instead of 900 s (`timeout_s` in its resolved configuration; every other WSL offload job of this section ran 900 s). Its `coding-json-read` warm-up generated 2,048 tokens (the output cap, finish reason `length`) in 902.8 s at 2.27 tokens per second, 2.8 s past a 900 s deadline, while the three measured repetitions of the same task generated 960 tokens (finish reason `stop`) in 416.5 s. The measured requests of the third job generate the same number of tokens per task as those of the first, and the median wall time of a task differs by at most 0.8 %.
  - **Windows**: the Windows Ollama job generated 2,048 tokens for the same warm-up in 888.3 s (2.31 tokens per second), 11.7 s under the 900 s deadline.
  - **Warm-up against repetitions**: in the third job the warm-up request generated a different number of tokens than its three repetitions for 6 of the 9 tasks (warm-up tokens against repetition tokens: `coding-boundary` 420 against 466; `coding-json-read` 2,048 against 960; `coding-trace` 172 against 174; `math-probability` 253 against 173; `reasoning-logic` 190 against 206; `reasoning-navigation` 286 against 288).
  - **Not shown by the bundles**: why a warm-up request generates a different answer than the repetitions of the same prompt at temperature 0, and why the harness records `AttributeError` instead of `TimeoutError` at the deadline.
  - **Disturbance**: while the third job ran, short Python programs that test the request deadline ran on the same laptop between 09:19 and 09:28 UTC (times from the operator's session log and the guest's directory names, not from the bundle): about 7 minutes of them in the guest, the first run and the first half of the second on the Windows host. The job's first request, a warm-up, started at about 09:20:45 UTC, so the programs overlapped the warm-ups and most of the measured repetitions of the first two tasks of the reasoning category, `reasoning-order` and `reasoning-logic`. The median wall times of those tasks are unchanged: `reasoning-order` 45.46 s in the third job against 45.47 s in the first, `reasoning-logic` 88.51 s in the third job against 88.51 s in the first. The bundle's list of other workloads does not include the programs.
- `gemma4-26b-moe` on Ollama ran twice in WSL, and the row above is the second; the Windows job of this pair failed, so the row has no Windows figures. The first WSL job (bundle `campaign-20261118T050451Z-60d1fe39`, recorded as failed) could not import the model, as on Windows: `Error: invalid split GGUF: split GGUF "google_gemma-4-26B-A4B-it-bf16-00001-of-00002.gguf" has 1 shards, expected 2` (the bundle does not carry the message). The second ran on code revision `61d1f30` (see the launcher change above) and succeeded: all 27 measured requests completed, 24 of 27 checks passed, median wall time 12.600 s and 15.87 output tokens per second. On the same file the KoboldCpp job of this section passes 21 of 27 checks (median wall time 0.524 s, 3.83 tokens per second), and the Windows KoboldCpp and LM Studio jobs pass 21 and 21. Ollama and KoboldCpp differ on 1 task: `reasoning-navigation` passed 3 of 3 repetitions on Ollama (217 output tokens) and 0 of 3 on KoboldCpp (12 output tokens). The bundles do not show why. The two jobs do not generate the same number of tokens: Ollama generates 140 to 400 per request and reports 353 to 778 characters of reasoning, KoboldCpp generates 2 to 12 and reports none, and the visible answers have the same output hash on 8 of the 9 tasks. The check counts are comparable; the median wall time and the output rate are not, because the KoboldCpp rate is its median first-output time of 0.52 s divided into answers of a few tokens, not a decode rate. The Windows job was not rerun with the changed launcher.
- Routing smoke, median latency per decision, Windows rerun to WSL: nimble 61 to 55 ms for coding and 59 to 51 ms for math (decision accuracy 1.0 on Windows, 1.0 in WSL); tev1 29 to 26 ms for coding and 45 to 24 ms for math (decision accuracy 1.0 on Windows, 1.0 in WSL). Each cell is three requests.

<!-- wsl-2026-11-18:end -->

<!-- legal-wsl-2026-11-18:start -->

### Legal benchmark in WSL2 of 2026-11-18

The experiment was renamed `legal-models` on 2026-11-24. These runs were published under its former id `legal-benchmark`, which their report paths keep.

**Correction of 2026-12-06:** the generation and workflow runs below, like those of 2026-11-15 on Windows, used prompt template `legal-screening-1`, which listed each authority only by its passage label `authority_id@version`. A model that copies the label cites an authority id the corpus does not have, so the `fabricated_citation` rate of 1.0 in the `lexical-eligible` arm of the generation, workflow and score runs measures that defect, not the model's legal quality. The retrieval run renders no prompt and is not affected. See [Legal models reports](../RESULTS.md#legal-models-reports).

The four legal benchmark runs that ran on the Windows host on 2026-11-15 ran again in WSL2 with Ubuntu 26.04 on the same machine, on 2026-11-18. The served model is the same, `kimi-linear-48b` (Kimi-Linear-48B-A3B-Instruct Q6_K, same revision). Ollama was 0.40.15 on Windows and is 0.40.16 in WSL, and the operating system differs, so the cohort digests differ and the runs are set side by side, not compared as one cohort. The suite is the approved public-synthetic fixture suite `legal-original-smoke`: 16 matters of a fictional jurisdiction. No bundle holds private matter. Each bundle needed its own authorization of the run, recorded from the operator's written instruction. Every output requires human review, and none of this says anything about legal quality.

| Run | Report |
|---|---|
| retrieval, a fixture run with no model | [report](legal-benchmark/campaign-20261118T064854Z-6746b621-retrieval-legal-benchmark-1/README.md) |
| generation | [report](legal-benchmark/campaign-20261118T064854Z-6746b621-generation-legal-benchmark-1/README.md) |
| workflow | [report](legal-benchmark/campaign-20261118T064854Z-6746b621-workflow-legal-benchmark-1/README.md) |
| score of the stored generation outputs | [report](legal-benchmark/campaign-20261118T071704Z-9ee36cc3-score-legal-benchmark-1/README.md) |

**Against the Windows runs of 2026-11-15.** Each arm has 16 requests, one per matter. The table gives the timings of the two modes that call the model and how many of the 94 metrics of an arm are equal between the hosts. Timings are medians over the responses with status ok: 16 on each host in the lexical-eligible arms, 10 on Windows and 13 in WSL in generation no-context, and 7 on each host in workflow no-context.

| Mode | Arm | Median wall s, Windows | Median wall s, WSL | Median first output s, Windows | Median first output s, WSL | Metrics equal, of 94 |
|---|---|---:|---:|---:|---:|---:|
| generation | lexical-eligible | 11.1 | 12.1 | 0.187 | 2.04 | 87 |
| generation | no-context | 10.6 | 12.2 | 0.764 | 2.11 | 61 |
| workflow | lexical-eligible | 28.7 | 39.7 | 1.30 | 4.10 | 85 |
| workflow | no-context | 30.4 | 36.6 | 1.31 | 4.19 | 76 |

- No arm passes all checks for any matter on either host: `all_pass` is 0 of 16 in both arms of both modes on both hosts.
- Retrieval: 25 of the 27 metrics of each arm are equal. The two that differ are the median and p95 of the elapsed time, both below 0.001 s in both runs.
- Score: it grades the stored outputs of the WSL generation run, and 88 of its 94 metrics per arm equal those of the generation bundle. The other six are timings, which a score run does not measure.
- Median wall time per request is 9 to 38 % longer in WSL, and median time to first output is 2.8 to 10.9 times longer. The bundles do not show a cause.
- Apart from timings, 1 to 27 of the 94 metrics of an arm differ between the hosts. A rate over all 16 matters moves by 0.0625 when one matter changes. The bundles do not show why the outputs differ.

**Conditions of the serving qualification.** The generation and workflow roles use a serving profile frozen from one attempt of a `model-offloading` qualification run over the `legal-shaped` workload, in the same guest, served by a private Ollama service the operator started for the legal stages. That run is not published: its benchmark names start with `legal-`, which the publisher refuses. The bundles carry no field for host memory or paging, so these conditions are stated here.

- Cold loads of the 37.7 GiB model paged on the Windows host: `Pages Output/sec` rose above zero while it loaded in attempts 1, 2 and 4 of four cold attempts of 2026-11-18. Host paging that began before attempt 3 disturbed it. A cold load on this host is therefore not attested as free of paging. The run records of the four cold attempts carry `paging: none`, which the host samples contradict for three of them. Those records are not published and are not evidence of a paging-free load.
- The serving profile was frozen from a fifth attempt that ran warm: an earlier request had loaded the model, so no load falls inside it. The run attestation of that attempt says `paging: none` and says that it holds for a warm attempt only. The model stayed resident from the cold load of attempt 4, which paged the host, through the evaluation. During attempts 3, 4 and 5 the guest's clean, unmapped page cache was dropped every 2 s, which does not drop mapped model pages.
- The Windows host sampled `Pages Output/sec` and `Available MBytes` every 5 s through the published evaluation and score runs, from 06:48:54 to 07:17:05 UTC: 337 samples, no page-out, and at least 21,707 MB (21.2 GiB) available. By the operator's account, the published evaluation ran warm with the model resident and no page-cache script running.
- The guest had 51.0 GiB of memory and no swap, from `memory=52GB`, `processors=24` and `swap=0` in `.wslconfig`.
- By the operator's account, a first evaluation of the same roles ran with a script that dropped the guest's page cache every 2 s during its requests. It produced no report: the [projection](../../experiments/legal-models/README.md#classification-gates-and-the-report-projection) rejected the generation and workflow reports at `disk_read_bytes`, which was 1.6 to 5.0 GB, above the bound of 10^9 bytes. The published evaluation is a rerun without the script, and its disk reads were 0.4 to 38 MB. The bound is below the size of the model file, so an evaluation whose attempt reads the model from disk would be rejected as well. That was not run.
- BIOS, RAM speed, MSI power profile, MUX mode and GPU power limit are carried from the Windows attestation of 2026-11-08 and were not read again. Programs running on the Windows side at the start of the qualification: the consumer Ollama tray app (idle, no model loaded), Microsoft Teams, VMware tray and authorization service, the LM Studio desktop app, the ProtonVPN client, and the ChatGPT and Claude desktop apps.

<!-- legal-wsl-2026-11-18:end -->

</details>

## Results index

<!-- results-index:start -->

### Browse by category

| Category | Indexes (results) |
|---|---|
| Hardware configuration | [raider-ubuntu](index/hardware/raider-ubuntu.md) (1) · [raider-windows](index/hardware/raider-windows.md) (412) · [raider-wsl](index/hardware/raider-wsl.md) (93) |
| Experiment | [categorization](index/experiment/categorization.md) (54) · [decision-models](index/experiment/decision-models.md) (41) · [embedding-models](index/experiment/embedding-models.md) (93) · [hardware-fit](index/experiment/hardware-fit.md) (19) · [legal-models](index/experiment/legal-models.md) (68) · [model-offloading](index/experiment/model-offloading.md) (181) · [summarization](index/experiment/summarization.md) (27) · [transcription](index/experiment/transcription.md) (5) · [visual-analysis](index/experiment/visual-analysis.md) (18) |
| Harness | [category](index/harness/category.md) (1) · [fixture](index/harness/fixture.md) (2) · [koboldcpp](index/harness/koboldcpp.md) (118) · [lmstudio](index/harness/lmstudio.md) (165) · [ollama](index/harness/ollama.md) (213) · [ollama-api-audio](index/harness/ollama-api-audio.md) (2) · [ollama-audio-cli](index/harness/ollama-audio-cli.md) (1) · [openai-whisper](index/harness/openai-whisper.md) (2) · [projection](index/harness/projection.md) (2) |
| Model | [bge-m3](index/model/bge-m3.md) (9) · [category](index/model/category.md) (1) · [deepseek-r1-32b](index/model/deepseek-r1-32b.md) (12) · [deepseek-r1-70b](index/model/deepseek-r1-70b.md) (9) · [embeddinggemma-2](index/model/embeddinggemma-2.md) (6) · [embeddinggemma-300m](index/model/embeddinggemma-300m.md) (3) · [fixture](index/model/fixture.md) (2) · [gemma3-12b](index/model/gemma3-12b.md) (3) · [gemma3-12b-json](index/model/gemma3-12b-json.md) (3) · [gemma3-27b](index/model/gemma3-27b.md) (9) · [gemma4-26b-moe](index/model/gemma4-26b-moe.md) (11) · [gemma4-31b](index/model/gemma4-31b.md) (22) · [gemma4-31b-json](index/model/gemma4-31b-json.md) (9) · [gemma4-e4b](index/model/gemma4-e4b.md) (1) · [glm45-air](index/model/glm45-air.md) (3) · [gpt-oss-120b](index/model/gpt-oss-120b.md) (3) · [gpt-oss-20b-mxfp4](index/model/gpt-oss-20b-mxfp4.md) (3) · [granite-embedding-311m-multilingual-r2](index/model/granite-embedding-311m-multilingual-r2.md) (6) · [granite-embedding-english-r2](index/model/granite-embedding-english-r2.md) (6) · [granite-speech-5.0-2b-q8_0](index/model/granite-speech-5.0-2b-q8_0.md) (1) · [granite3.2-vision-2b](index/model/granite3.2-vision-2b.md) (3) · [inkling2-mini-26b](index/model/inkling2-mini-26b.md) (3) · [inkling2-mini-26b-iq4_nl](index/model/inkling2-mini-26b-iq4_nl.md) (3) · [kimi-dev-72b](index/model/kimi-dev-72b.md) (10) · [kimi-linear-48b](index/model/kimi-linear-48b.md) (9) · [laguna-xs21](index/model/laguna-xs21.md) (9) · [lfm2.5-embedding-350m](index/model/lfm2.5-embedding-350m.md) (6) · [lfm3-audio-2b](index/model/lfm3-audio-2b.md) (1) · [llama-nemotron-embed-1b-v2](index/model/llama-nemotron-embed-1b-v2.md) (6) · [llama3-70b](index/model/llama3-70b.md) (9) · [llama3.1-8b](index/model/llama3.1-8b.md) (9) · [llama3.1-8b-json](index/model/llama3.1-8b-json.md) (9) · [llama31-70b](index/model/llama31-70b.md) (9) · [llama33-70b](index/model/llama33-70b.md) (9) · [llm-eval-clef-flash:locked](index/model/llm-eval-clef-flash-locked.md) (3) · [llm-eval-clef:locked](index/model/llm-eval-clef-locked.md) (3) · [llm-eval-d1-omni:locked](index/model/llm-eval-d1-omni-locked.md) (3) · [llm-eval-d1:locked](index/model/llm-eval-d1-locked.md) (3) · [llm-eval-d3-4b-q8-0:locked](index/model/llm-eval-d3-4b-q8-0-locked.md) (1) · [llm-eval-d3-9b-q8-0:locked](index/model/llm-eval-d3-9b-q8-0-locked.md) (1) · [llm-eval-gemma4-31b](index/model/llm-eval-gemma4-31b.md) (3) · [llm-eval-gemma4-31b:locked](index/model/llm-eval-gemma4-31b-locked.md) (3) · [llm-eval-gpt-oss-20b](index/model/llm-eval-gpt-oss-20b.md) (12) · [llm-eval-gpt-oss-20b:locked](index/model/llm-eval-gpt-oss-20b-locked.md) (6) · [llm-eval-inkling2-mini-26b](index/model/llm-eval-inkling2-mini-26b.md) (9) · [llm-eval-inkling2-mini-26b:locked](index/model/llm-eval-inkling2-mini-26b-locked.md) (6) · [llm-eval-kev-4b-q8-0:locked](index/model/llm-eval-kev-4b-q8-0-locked.md) (1) · [llm-eval-kev-9b-q8-0:locked](index/model/llm-eval-kev-9b-q8-0-locked.md) (1) · [llm-eval-kimi-linear-48b:locked](index/model/llm-eval-kimi-linear-48b-locked.md) (6) · [llm-eval-laya:locked](index/model/llm-eval-laya-locked.md) (3) · [llm-eval-muse-glimmer-30b](index/model/llm-eval-muse-glimmer-30b.md) (9) · [llm-eval-muse-glimmer-30b:locked](index/model/llm-eval-muse-glimmer-30b-locked.md) (3) · [llm-eval-nemotron-nano-30b](index/model/llm-eval-nemotron-nano-30b.md) (6) · [llm-eval-nemotron-nano-30b:locked](index/model/llm-eval-nemotron-nano-30b-locked.md) (3) · [llm-eval-nimble-v3:locked](index/model/llm-eval-nimble-v3-locked.md) (3) · [llm-eval-nimble:locked](index/model/llm-eval-nimble-locked.md) (6) · [llm-eval-pplx-decider:locked](index/model/llm-eval-pplx-decider-locked.md) (3) · [llm-eval-tev1-0.8b:locked](index/model/llm-eval-tev1-0.8b-locked.md) (3) · [llm-eval-tev1:locked](index/model/llm-eval-tev1-locked.md) (6) · [measured-models-gguf](index/model/measured-models-gguf.md) (1) · [measured-models-gguf-as-found](index/model/measured-models-gguf-as-found.md) (1) · [medgemma2-26b-moe](index/model/medgemma2-26b-moe.md) (3) · [medgemma2-e4b-q8_0](index/model/medgemma2-e4b-q8_0.md) (3) · [mistral-small31](index/model/mistral-small31.md) (9) · [muse-glimmer-30b](index/model/muse-glimmer-30b.md) (15) · [muse-glimmer-30b-kquant-17gb-q4_k_m](index/model/muse-glimmer-30b-kquant-17gb-q4_k_m.md) (3) · [nemotron-3.5-lightning-latest](index/model/nemotron-3.5-lightning-latest.md) (9) · [nemotron-3.5-lightning-latest-json](index/model/nemotron-3.5-lightning-latest-json.md) (9) · [nemotron-nano-30b](index/model/nemotron-nano-30b.md) (9) · [nemotron-super-49b](index/model/nemotron-super-49b.md) (9) · [nemotron3-33b](index/model/nemotron3-33b.md) (12) · [nemotron3-33b-json](index/model/nemotron3-33b-json.md) (9) · [nomic-embed-text-v1.5](index/model/nomic-embed-text-v1.5.md) (9) · [nomic-embed-text-v2-moe](index/model/nomic-embed-text-v2-moe.md) (9) · [phi4-reasoning-plus](index/model/phi4-reasoning-plus.md) (9) · [qwen3-embedding-0.6b](index/model/qwen3-embedding-0.6b.md) (9) · [qwen3-embedding-4b](index/model/qwen3-embedding-4b.md) (9) · [qwen3-embedding-8b](index/model/qwen3-embedding-8b.md) (9) · [qwen35-122b-moe](index/model/qwen35-122b-moe.md) (3) · [qwen35-35b-moe](index/model/qwen35-35b-moe.md) (9) · [qwen38-27b](index/model/qwen38-27b.md) (9) · [qwen38-27b-ud-q4_k_xl](index/model/qwen38-27b-ud-q4_k_xl.md) (5) · [qwen4-35b-moe](index/model/qwen4-35b-moe.md) (3) · [snowflake-arctic-embed2](index/model/snowflake-arctic-embed2.md) (3) · [voyage-4-nano](index/model/voyage-4-nano.md) (3) · [whisper-large-v3-float16](index/model/whisper-large-v3-float16.md) (1) · [whisper-large-v3-turbo-float16](index/model/whisper-large-v3-turbo-float16.md) (1) |
| Date (UTC) | [2026-12-10](index/date/2026-12-10.md) (49) · [2026-12-09](index/date/2026-12-09.md) (5) · [2026-12-08](index/date/2026-12-08.md) (12) · [2026-12-07](index/date/2026-12-07.md) (27) · [2026-12-06](index/date/2026-12-06.md) (39) · [2026-12-05](index/date/2026-12-05.md) (110) · [2026-12-04](index/date/2026-12-04.md) (18) · [2026-12-03](index/date/2026-12-03.md) (25) · [2026-12-02](index/date/2026-12-02.md) (13) · [2026-11-24](index/date/2026-11-24.md) (28) · [2026-11-23](index/date/2026-11-23.md) (6) · [2026-11-22](index/date/2026-11-22.md) (17) · [2026-11-18](index/date/2026-11-18.md) (12) · [2026-11-17](index/date/2026-11-17.md) (30) · [2026-11-16](index/date/2026-11-16.md) (12) · [2026-11-15](index/date/2026-11-15.md) (45) · [2026-11-11](index/date/2026-11-11.md) (3) · [2026-11-10](index/date/2026-11-10.md) (30) · [2026-11-09](index/date/2026-11-09.md) (19) · [2026-11-08](index/date/2026-11-08.md) (6) |

### visual-analysis: models by harness

Each cell links to the report of every published run of that model on that harness, newest first. Models are ordered by their newest run.

| Model | [lmstudio](index/harness/lmstudio.md) | [ollama](index/harness/ollama.md) |
|---|---|---|
| [muse-glimmer-30b](index/model/muse-glimmer-30b.md) | [2026-12-10 raider-windows](visual-analysis/campaign-20261210T181730Z-1e49ad16-visualanalysis-visual-analysis-1/README.md)<br>[2026-12-06 raider-windows](visual-analysis/campaign-20261206T214843Z-0827cc34-visualanalysis-visual-analysis-1/README.md) | [2026-12-02 raider-windows](visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/README.md) |
| [nemotron3-33b](index/model/nemotron3-33b.md) | [2026-12-10 raider-windows](visual-analysis/campaign-20261210T181552Z-741584bb-visualanalysis-visual-analysis-1/README.md)<br>[2026-12-06 raider-windows](visual-analysis/campaign-20261206T214702Z-c9987d16-visualanalysis-visual-analysis-1/README.md) | [2026-12-03 raider-windows](visual-analysis/campaign-20261203T035704Z-e2784aeb-visualanalysis-visual-analysis-1/README.md) |
| [gemma4-31b](index/model/gemma4-31b.md) | [2026-12-10 raider-windows](visual-analysis/campaign-20261210T181433Z-76f6865f-visualanalysis-visual-analysis-1/README.md)<br>[2026-12-06 raider-windows](visual-analysis/campaign-20261206T214227Z-f8c021be-visualanalysis-visual-analysis-1/README.md) | [2026-12-02 raider-windows](visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/README.md) |
| [granite3.2-vision-2b](index/model/granite3.2-vision-2b.md) | [2026-12-10 raider-windows](visual-analysis/campaign-20261210T181335Z-61216fa3-visualanalysis-visual-analysis-1/README.md)<br>[2026-12-06 raider-windows](visual-analysis/campaign-20261206T214127Z-afd8fbf2-visualanalysis-visual-analysis-1/README.md) | [2026-12-03 raider-windows](visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/README.md) |
| [gemma3-12b](index/model/gemma3-12b.md) | [2026-12-10 raider-windows](visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/README.md)<br>[2026-12-06 raider-windows](visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/README.md) | [2026-12-03 raider-windows](visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/README.md) |
| [gemma3-12b-json](index/model/gemma3-12b-json.md) | [2026-12-10 raider-windows](visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/README.md)<br>[2026-12-06 raider-windows](visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/README.md) | [2026-12-03 raider-windows](visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/README.md) |

### summarization: models by harness

Each cell links to the report of every published run of that model on that harness, newest first. Models are ordered by their newest run.

| Model | [lmstudio](index/harness/lmstudio.md) | [ollama](index/harness/ollama.md) |
|---|---|---|
| [muse-glimmer-30b](index/model/muse-glimmer-30b.md) | [2026-12-10 raider-windows failed](summarization/campaign-20261210T172230Z-98edbf19-summarization-summarization-1/README.md)<br>[2026-12-06 raider-windows failed](summarization/campaign-20261206T212543Z-00c6af3b-summarization-summarization-1/README.md) | [2026-12-02 raider-windows](summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/README.md) |
| [nemotron3-33b](index/model/nemotron3-33b.md) | [2026-12-10 raider-windows failed](summarization/campaign-20261210T163417Z-51df458c-summarization-summarization-1/README.md)<br>[2026-12-06 raider-windows failed](summarization/campaign-20261206T211556Z-289ef8c4-summarization-summarization-1/README.md) | [2026-12-03 raider-windows](summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) |
| [nemotron3-33b-json](index/model/nemotron3-33b-json.md) | [2026-12-10 raider-windows](summarization/campaign-20261210T163417Z-51df458c-summarization-summarization-1/README.md)<br>[2026-12-06 raider-windows](summarization/campaign-20261206T211556Z-289ef8c4-summarization-summarization-1/README.md) | [2026-12-03 raider-windows](summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) |
| [nemotron-3.5-lightning-latest](index/model/nemotron-3.5-lightning-latest.md) | [2026-12-10 raider-windows](summarization/campaign-20261210T155255Z-3d94135c-summarization-summarization-1/README.md)<br>[2026-12-06 raider-windows](summarization/campaign-20261206T211239Z-5aa66d5d-summarization-summarization-1/README.md) | [2026-12-03 raider-windows](summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) |
| [nemotron-3.5-lightning-latest-json](index/model/nemotron-3.5-lightning-latest-json.md) | [2026-12-10 raider-windows](summarization/campaign-20261210T155255Z-3d94135c-summarization-summarization-1/README.md)<br>[2026-12-06 raider-windows](summarization/campaign-20261206T211239Z-5aa66d5d-summarization-summarization-1/README.md) | [2026-12-03 raider-windows](summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) |
| [llama3.1-8b](index/model/llama3.1-8b.md) | [2026-12-10 raider-windows failed](summarization/campaign-20261210T154959Z-515e9d85-summarization-summarization-1/README.md)<br>[2026-12-06 raider-windows failed](summarization/campaign-20261206T211108Z-472651a2-summarization-summarization-1/README.md) | [2026-12-03 raider-windows failed](summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) |
| [llama3.1-8b-json](index/model/llama3.1-8b-json.md) | [2026-12-10 raider-windows](summarization/campaign-20261210T154959Z-515e9d85-summarization-summarization-1/README.md)<br>[2026-12-06 raider-windows](summarization/campaign-20261206T211108Z-472651a2-summarization-summarization-1/README.md) | [2026-12-03 raider-windows](summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) |
| [gemma4-31b](index/model/gemma4-31b.md) | [2026-12-10 raider-windows failed](summarization/campaign-20261210T154714Z-ddce9b39-summarization-summarization-1/README.md)<br>[2026-12-06 raider-windows failed](summarization/campaign-20261206T210701Z-d8fd577f-summarization-summarization-1/README.md) | [2026-12-02 raider-windows failed](summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/README.md) |
| [gemma4-31b-json](index/model/gemma4-31b-json.md) | [2026-12-10 raider-windows](summarization/campaign-20261210T154714Z-ddce9b39-summarization-summarization-1/README.md)<br>[2026-12-06 raider-windows](summarization/campaign-20261206T210701Z-d8fd577f-summarization-summarization-1/README.md) | [2026-12-02 raider-windows](summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/README.md) |

### categorization: models by harness

Each cell links to the report of every published run of that model on that harness, newest first. Models are ordered by their newest run.

| Model | [lmstudio](index/harness/lmstudio.md) | [ollama](index/harness/ollama.md) |
|---|---|---|
| [muse-glimmer-30b](index/model/muse-glimmer-30b.md) | [2026-12-10 raider-windows failed](categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-1/README.md)<br>[2026-12-10 raider-windows failed](categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-2/README.md)<br>[2026-12-06 raider-windows failed](categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-1/README.md)<br>[2026-12-06 raider-windows failed](categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-2/README.md) | [2026-12-02 raider-windows](categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/README.md)<br>[2026-12-02 raider-windows failed](categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/README.md) |
| [nemotron3-33b](index/model/nemotron3-33b.md) | [2026-12-10 raider-windows](categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/README.md)<br>[2026-12-10 raider-windows](categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/README.md)<br>[2026-12-06 raider-windows](categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/README.md)<br>[2026-12-06 raider-windows](categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/README.md) | [2026-12-03 raider-windows](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md)<br>[2026-12-03 raider-windows](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) |
| [nemotron3-33b-json](index/model/nemotron3-33b-json.md) | [2026-12-10 raider-windows](categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/README.md)<br>[2026-12-10 raider-windows](categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/README.md)<br>[2026-12-06 raider-windows](categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/README.md)<br>[2026-12-06 raider-windows](categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/README.md) | [2026-12-03 raider-windows](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md)<br>[2026-12-03 raider-windows](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) |
| [nemotron-3.5-lightning-latest](index/model/nemotron-3.5-lightning-latest.md) | [2026-12-10 raider-windows](categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/README.md)<br>[2026-12-10 raider-windows](categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/README.md)<br>[2026-12-06 raider-windows](categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/README.md)<br>[2026-12-06 raider-windows](categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/README.md) | [2026-12-03 raider-windows](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md)<br>[2026-12-03 raider-windows](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) |
| [nemotron-3.5-lightning-latest-json](index/model/nemotron-3.5-lightning-latest-json.md) | [2026-12-10 raider-windows](categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/README.md)<br>[2026-12-10 raider-windows](categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/README.md)<br>[2026-12-06 raider-windows](categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/README.md)<br>[2026-12-06 raider-windows](categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/README.md) | [2026-12-03 raider-windows](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md)<br>[2026-12-03 raider-windows](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) |
| [llama3.1-8b](index/model/llama3.1-8b.md) | [2026-12-10 raider-windows](categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/README.md)<br>[2026-12-10 raider-windows failed](categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/README.md)<br>[2026-12-06 raider-windows](categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/README.md)<br>[2026-12-06 raider-windows failed](categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/README.md) | [2026-12-03 raider-windows](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md)<br>[2026-12-03 raider-windows failed](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) |
| [llama3.1-8b-json](index/model/llama3.1-8b-json.md) | [2026-12-10 raider-windows](categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/README.md)<br>[2026-12-10 raider-windows](categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/README.md)<br>[2026-12-06 raider-windows](categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/README.md)<br>[2026-12-06 raider-windows](categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/README.md) | [2026-12-03 raider-windows](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md)<br>[2026-12-03 raider-windows failed](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) |
| [gemma4-31b](index/model/gemma4-31b.md) | [2026-12-10 raider-windows](categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/README.md)<br>[2026-12-10 raider-windows failed](categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/README.md)<br>[2026-12-06 raider-windows](categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/README.md)<br>[2026-12-06 raider-windows failed](categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/README.md) | [2026-12-02 raider-windows](categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/README.md)<br>[2026-12-02 raider-windows failed](categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/README.md) |
| [gemma4-31b-json](index/model/gemma4-31b-json.md) | [2026-12-10 raider-windows](categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/README.md)<br>[2026-12-10 raider-windows](categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/README.md)<br>[2026-12-06 raider-windows](categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/README.md)<br>[2026-12-06 raider-windows](categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/README.md) | [2026-12-02 raider-windows](categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/README.md)<br>[2026-12-02 raider-windows](categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/README.md) |

### legal-models: models by harness

Each cell links to the report of every published run of that model on that harness, newest first. Models are ordered by their newest run.

| Model | [fixture](index/harness/fixture.md) | [koboldcpp](index/harness/koboldcpp.md) | [lmstudio](index/harness/lmstudio.md) | [ollama](index/harness/ollama.md) |
|---|---|---|---|---|
| [llm-eval-nemotron-nano-30b](index/model/llm-eval-nemotron-nano-30b.md) | – | [2026-12-08 raider-windows score-only](legal-models/campaign-20261208T033940Z-b428e5ac-score-legal-models-1/README.md)<br>[2026-12-08 raider-windows measured](legal-models/campaign-20261208T025936Z-32edacf9-generation-legal-models-1/README.md)<br>[2026-12-08 raider-windows measured](legal-models/campaign-20261208T025936Z-32edacf9-workflow-legal-models-1/README.md) | [2026-12-10 raider-windows score-only](legal-models/campaign-20261210T141354Z-db613e41-score-legal-models-1/README.md)<br>[2026-12-10 raider-windows measured](legal-models/campaign-20261210T132837Z-7ddc1b77-generation-legal-models-1/README.md)<br>[2026-12-10 raider-windows measured](legal-models/campaign-20261210T132837Z-7ddc1b77-workflow-legal-models-1/README.md) | – |
| [llm-eval-muse-glimmer-30b](index/model/llm-eval-muse-glimmer-30b.md) | – | [2026-12-08 raider-windows score-only](legal-models/campaign-20261208T012307Z-ee65e112-score-legal-models-1/README.md)<br>[2026-12-08 raider-windows measured](legal-models/campaign-20261208T010017Z-b10e190d-generation-legal-models-1/README.md)<br>[2026-12-08 raider-windows measured](legal-models/campaign-20261208T010017Z-b10e190d-workflow-legal-models-1/README.md)<br>[2026-12-07 raider-windows score-only](legal-models/campaign-20261207T175217Z-8e349a56-score-legal-models-1/README.md)<br>[2026-12-07 raider-windows measured](legal-models/campaign-20261207T172926Z-e6ad4ebe-generation-legal-models-1/README.md)<br>[2026-12-07 raider-windows measured](legal-models/campaign-20261207T172926Z-e6ad4ebe-workflow-legal-models-1/README.md) | [2026-12-10 raider-windows score-only](legal-models/campaign-20261210T060301Z-ef825547-score-legal-models-1/README.md)<br>[2026-12-10 raider-windows measured](legal-models/campaign-20261210T025857Z-98b220c9-generation-legal-models-1/README.md)<br>[2026-12-10 raider-windows measured](legal-models/campaign-20261210T025857Z-98b220c9-workflow-legal-models-1/README.md) | – |
| [llm-eval-inkling2-mini-26b](index/model/llm-eval-inkling2-mini-26b.md) | – | [2026-12-07 raider-windows score-only](legal-models/campaign-20261207T171959Z-4b4cfe34-score-legal-models-1/README.md)<br>[2026-12-07 raider-windows measured](legal-models/campaign-20261207T170144Z-3beb2bb4-generation-legal-models-1/README.md)<br>[2026-12-07 raider-windows measured](legal-models/campaign-20261207T170144Z-3beb2bb4-workflow-legal-models-1/README.md)<br>[2026-12-07 raider-windows score-only](legal-models/campaign-20261207T143901Z-59d3a838-score-legal-models-1/README.md)<br>[2026-12-07 raider-windows measured](legal-models/campaign-20261207T142101Z-aacfc33c-generation-legal-models-1/README.md)<br>[2026-12-07 raider-windows measured](legal-models/campaign-20261207T142101Z-aacfc33c-workflow-legal-models-1/README.md) | [2026-12-10 raider-windows score-only](legal-models/campaign-20261210T025833Z-c99683be-score-legal-models-1/README.md)<br>[2026-12-10 raider-windows measured](legal-models/campaign-20261210T013425Z-a8d6fdec-generation-legal-models-1/README.md)<br>[2026-12-10 raider-windows measured](legal-models/campaign-20261210T013425Z-a8d6fdec-workflow-legal-models-1/README.md) | – |
| [llm-eval-gpt-oss-20b](index/model/llm-eval-gpt-oss-20b.md) | – | [2026-12-07 raider-windows score-only](legal-models/campaign-20261207T135653Z-141b6d2e-score-legal-models-1/README.md)<br>[2026-12-07 raider-windows measured](legal-models/campaign-20261207T134722Z-47beb582-generation-legal-models-1/README.md)<br>[2026-12-07 raider-windows measured](legal-models/campaign-20261207T134722Z-47beb582-workflow-legal-models-1/README.md)<br>[2026-12-07 raider-windows score-only](legal-models/campaign-20261207T131812Z-9d305c94-score-legal-models-1/README.md)<br>[2026-12-07 raider-windows measured](legal-models/campaign-20261207T131154Z-9012fab1-generation-legal-models-1/README.md)<br>[2026-12-07 raider-windows measured](legal-models/campaign-20261207T131154Z-9012fab1-workflow-legal-models-1/README.md) | [2026-12-10 raider-windows score-only](legal-models/campaign-20261210T013357Z-256937bf-score-legal-models-1/README.md)<br>[2026-12-10 raider-windows measured](legal-models/campaign-20261210T011455Z-2f788ddb-generation-legal-models-1/README.md)<br>[2026-12-10 raider-windows measured](legal-models/campaign-20261210T011455Z-2f788ddb-workflow-legal-models-1/README.md)<br>[2026-12-10 raider-windows score-only](legal-models/campaign-20261210T011432Z-2dc3e66d-score-legal-models-1/README.md)<br>[2026-12-10 raider-windows measured](legal-models/campaign-20261210T010353Z-49b13123-generation-legal-models-1/README.md)<br>[2026-12-10 raider-windows measured](legal-models/campaign-20261210T010353Z-49b13123-workflow-legal-models-1/README.md) | – |
| [llm-eval-gemma4-31b](index/model/llm-eval-gemma4-31b.md) | – | [2026-12-10 raider-windows score-only](legal-models/campaign-20261210T010216Z-b2a208b7-score-legal-models-1/README.md)<br>[2026-12-09 raider-windows measured](legal-models/campaign-20261209T201712Z-61e5ac06-generation-legal-models-1/README.md)<br>[2026-12-09 raider-windows measured](legal-models/campaign-20261209T201712Z-61e5ac06-workflow-legal-models-1/README.md) | – | – |
| [llm-eval-inkling2-mini-26b:locked](index/model/llm-eval-inkling2-mini-26b-locked.md) | – | – | – | [2026-12-09 raider-windows score-only](legal-models/campaign-20261209T054119Z-393ca398-score-legal-models-1/README.md)<br>[2026-12-09 raider-windows measured](legal-models/campaign-20261209T041226Z-26e4ec87-generation-legal-models-1/README.md)<br>[2026-12-09 raider-windows measured](legal-models/campaign-20261209T041226Z-26e4ec87-workflow-legal-models-1/README.md)<br>[2026-12-07 raider-windows score-only](legal-models/campaign-20261207T141550Z-3ab60495-score-legal-models-1/README.md)<br>[2026-12-07 raider-windows measured](legal-models/campaign-20261207T135738Z-c3ed9e80-generation-legal-models-1/README.md)<br>[2026-12-07 raider-windows measured](legal-models/campaign-20261207T135738Z-c3ed9e80-workflow-legal-models-1/README.md) |
| [llm-eval-gemma4-31b:locked](index/model/llm-eval-gemma4-31b-locked.md) | – | – | – | [2026-12-08 raider-windows score-only](legal-models/campaign-20261208T111745Z-4b96594c-score-legal-models-1/README.md)<br>[2026-12-08 raider-windows measured](legal-models/campaign-20261208T062955Z-08b0a5ef-generation-legal-models-1/README.md)<br>[2026-12-08 raider-windows measured](legal-models/campaign-20261208T062955Z-08b0a5ef-workflow-legal-models-1/README.md) |
| [llm-eval-nemotron-nano-30b:locked](index/model/llm-eval-nemotron-nano-30b-locked.md) | – | – | – | [2026-12-08 raider-windows score-only](legal-models/campaign-20261208T015859Z-e23b604b-score-legal-models-1/README.md)<br>[2026-12-08 raider-windows measured](legal-models/campaign-20261208T012429Z-4a817079-generation-legal-models-1/README.md)<br>[2026-12-08 raider-windows measured](legal-models/campaign-20261208T012429Z-4a817079-workflow-legal-models-1/README.md) |
| [llm-eval-muse-glimmer-30b:locked](index/model/llm-eval-muse-glimmer-30b-locked.md) | – | – | – | [2026-12-07 raider-windows score-only](legal-models/campaign-20261207T220146Z-50666e52-score-legal-models-1/README.md)<br>[2026-12-07 raider-windows measured](legal-models/campaign-20261207T191320Z-2d0adb91-generation-legal-models-1/README.md)<br>[2026-12-07 raider-windows measured](legal-models/campaign-20261207T191320Z-2d0adb91-workflow-legal-models-1/README.md) |
| [llm-eval-gpt-oss-20b:locked](index/model/llm-eval-gpt-oss-20b-locked.md) | – | – | – | [2026-12-07 raider-windows score-only](legal-models/campaign-20261207T125606Z-a649cb66-score-legal-models-1/README.md)<br>[2026-12-07 raider-windows measured](legal-models/campaign-20261207T124952Z-d65249d5-generation-legal-models-1/README.md)<br>[2026-12-07 raider-windows measured](legal-models/campaign-20261207T124952Z-d65249d5-workflow-legal-models-1/README.md)<br>[2026-12-07 raider-windows score-only](legal-models/campaign-20261207T124930Z-7782ec3e-score-legal-models-1/README.md)<br>[2026-12-07 raider-windows measured](legal-models/campaign-20261207T124257Z-1d771b60-generation-legal-models-1/README.md)<br>[2026-12-07 raider-windows measured](legal-models/campaign-20261207T124257Z-1d771b60-workflow-legal-models-1/README.md) |
| [llm-eval-kimi-linear-48b:locked](index/model/llm-eval-kimi-linear-48b-locked.md) | – | – | – | [2026-11-18 raider-wsl score-only](legal-benchmark/campaign-20261118T071704Z-9ee36cc3-score-legal-benchmark-1/README.md)<br>[2026-11-18 raider-wsl measured](legal-benchmark/campaign-20261118T064854Z-6746b621-generation-legal-benchmark-1/README.md)<br>[2026-11-18 raider-wsl measured](legal-benchmark/campaign-20261118T064854Z-6746b621-workflow-legal-benchmark-1/README.md)<br>[2026-11-15 raider-windows score-only](legal-benchmark/campaign-20261115T140033Z-ed2177f1-score-legal-benchmark-1/README.md)<br>[2026-11-15 raider-windows measured](legal-benchmark/campaign-20261115T133729Z-ff84f63f-generation-legal-benchmark-1/README.md)<br>[2026-11-15 raider-windows measured](legal-benchmark/campaign-20261115T133729Z-ff84f63f-workflow-legal-benchmark-1/README.md) |
| [fixture](index/model/fixture.md) | [2026-11-18 raider-wsl fixture](legal-benchmark/campaign-20261118T064854Z-6746b621-retrieval-legal-benchmark-1/README.md)<br>[2026-11-15 raider-windows fixture](legal-benchmark/campaign-20261115T133729Z-ff84f63f-retrieval-legal-benchmark-1/README.md) | – | – | – |

### embedding-models: models by harness

Each cell links to the report of every published run of that model on that harness, newest first. Models are ordered by their newest run.

| Model | [koboldcpp](index/harness/koboldcpp.md) | [lmstudio](index/harness/lmstudio.md) | [ollama](index/harness/ollama.md) |
|---|---|---|---|
| [qwen3-embedding-8b](index/model/qwen3-embedding-8b.md) | [2026-12-05 raider-windows](embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/README.md) | [2026-12-06 raider-windows](embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/README.md)<br>[2026-12-06 raider-windows](embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/README.md)<br>[2026-12-06 raider-windows](embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/README.md) | [2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| [qwen3-embedding-4b](index/model/qwen3-embedding-4b.md) | [2026-12-05 raider-windows](embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/README.md) | [2026-12-06 raider-windows](embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/README.md)<br>[2026-12-06 raider-windows](embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/README.md)<br>[2026-12-06 raider-windows](embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/README.md) | [2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| [bge-m3](index/model/bge-m3.md) | [2026-12-05 raider-windows](embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/README.md) | [2026-12-05 raider-windows](embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/README.md) | [2026-12-05 raider-windows failed](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| [qwen3-embedding-0.6b](index/model/qwen3-embedding-0.6b.md) | [2026-12-05 raider-windows](embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/README.md) | [2026-12-05 raider-windows](embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/README.md) | [2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| [nomic-embed-text-v2-moe](index/model/nomic-embed-text-v2-moe.md) | [2026-12-05 raider-windows](embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/README.md) | [2026-12-05 raider-windows](embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/README.md) | [2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| [embeddinggemma-2](index/model/embeddinggemma-2.md) | – | [2026-12-05 raider-windows](embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/README.md) | [2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| [granite-embedding-english-r2](index/model/granite-embedding-english-r2.md) | [2026-12-05 raider-windows](embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/README.md) | – | [2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| [llama-nemotron-embed-1b-v2](index/model/llama-nemotron-embed-1b-v2.md) | [2026-12-05 raider-windows](embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/README.md) | – | [2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| [lfm2.5-embedding-350m](index/model/lfm2.5-embedding-350m.md) | [2026-12-05 raider-windows](embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/README.md) | – | [2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| [granite-embedding-311m-multilingual-r2](index/model/granite-embedding-311m-multilingual-r2.md) | [2026-12-05 raider-windows](embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/README.md) | – | [2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| [embeddinggemma-300m](index/model/embeddinggemma-300m.md) | – | – | [2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| [snowflake-arctic-embed2](index/model/snowflake-arctic-embed2.md) | – | – | [2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| [voyage-4-nano](index/model/voyage-4-nano.md) | – | – | [2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| [nomic-embed-text-v1.5](index/model/nomic-embed-text-v1.5.md) | [2026-12-05 raider-windows](embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/README.md) | [2026-12-05 raider-windows](embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/README.md) | [2026-12-05 raider-windows](embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/README.md)<br>[2026-12-05 raider-windows](embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/README.md) |

### decision-models: models by harness

Each cell links to the report of every published run of that model on that harness, newest first. Models are ordered by their newest run.

| Model | [category](index/harness/category.md) | [ollama](index/harness/ollama.md) |
|---|---|---|
| [llm-eval-clef-flash:locked](index/model/llm-eval-clef-flash-locked.md) | – | [2026-12-05 raider-windows](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md)<br>[2026-11-24 raider-wsl](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md)<br>[2026-11-24 raider-wsl](decision-models/campaign-20261124T224117Z-ce08f5a6-routing-decision-models-1/README.md) |
| [llm-eval-clef:locked](index/model/llm-eval-clef-locked.md) | – | [2026-12-05 raider-windows](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md)<br>[2026-11-24 raider-wsl](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md)<br>[2026-11-24 raider-wsl](decision-models/campaign-20261124T224117Z-ce08f5a6-routing-decision-models-1/README.md) |
| [llm-eval-d1-omni:locked](index/model/llm-eval-d1-omni-locked.md) | – | [2026-12-05 raider-windows](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md)<br>[2026-11-24 raider-wsl](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md)<br>[2026-11-24 raider-wsl](decision-models/campaign-20261124T224117Z-ce08f5a6-routing-decision-models-1/README.md) |
| [llm-eval-d1:locked](index/model/llm-eval-d1-locked.md) | – | [2026-12-05 raider-windows](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md)<br>[2026-11-24 raider-wsl](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md)<br>[2026-11-24 raider-wsl](decision-models/campaign-20261124T224117Z-ce08f5a6-routing-decision-models-1/README.md) |
| [llm-eval-d3-4b-q8-0:locked](index/model/llm-eval-d3-4b-q8-0-locked.md) | – | [2026-12-05 raider-windows](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) |
| [llm-eval-d3-9b-q8-0:locked](index/model/llm-eval-d3-9b-q8-0-locked.md) | – | [2026-12-05 raider-windows](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) |
| [llm-eval-kev-4b-q8-0:locked](index/model/llm-eval-kev-4b-q8-0-locked.md) | – | [2026-12-05 raider-windows](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) |
| [llm-eval-kev-9b-q8-0:locked](index/model/llm-eval-kev-9b-q8-0-locked.md) | – | [2026-12-05 raider-windows](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) |
| [llm-eval-laya:locked](index/model/llm-eval-laya-locked.md) | – | [2026-12-05 raider-windows](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md)<br>[2026-11-24 raider-wsl](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md)<br>[2026-11-24 raider-wsl](decision-models/campaign-20261124T224117Z-ce08f5a6-routing-decision-models-1/README.md) |
| [llm-eval-nimble-v3:locked](index/model/llm-eval-nimble-v3-locked.md) | – | [2026-12-05 raider-windows](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md)<br>[2026-11-24 raider-wsl](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md)<br>[2026-11-24 raider-wsl](decision-models/campaign-20261124T224117Z-ce08f5a6-routing-decision-models-1/README.md) |
| [llm-eval-nimble:locked](index/model/llm-eval-nimble-locked.md) | – | [2026-12-05 raider-windows](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md)<br>[2026-11-24 raider-wsl](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md)<br>[2026-11-24 raider-wsl](decision-models/campaign-20261124T224117Z-ce08f5a6-routing-decision-models-1/README.md)<br>[2026-11-18 raider-wsl](llm-routing/campaign-20261118T051019Z-d72bad77-routing-llm-routing-1/README.md)<br>[2026-11-15 raider-windows](llm-routing/campaign-20261115T130420Z-a4e6c761-routing-llm-routing-1/README.md)<br>[2026-11-08 raider-windows](llm-routing/campaign-20261108T035738Z-332b0246-routing-llm-routing-1/README.md) |
| [llm-eval-pplx-decider:locked](index/model/llm-eval-pplx-decider-locked.md) | – | [2026-12-05 raider-windows](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md)<br>[2026-11-24 raider-wsl](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md)<br>[2026-11-24 raider-wsl](decision-models/campaign-20261124T224117Z-ce08f5a6-routing-decision-models-1/README.md) |
| [llm-eval-tev1-0.8b:locked](index/model/llm-eval-tev1-0.8b-locked.md) | – | [2026-12-05 raider-windows](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md)<br>[2026-11-24 raider-wsl](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md)<br>[2026-11-24 raider-wsl](decision-models/campaign-20261124T224117Z-ce08f5a6-routing-decision-models-1/README.md) |
| [llm-eval-tev1:locked](index/model/llm-eval-tev1-locked.md) | – | [2026-12-05 raider-windows](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md)<br>[2026-11-24 raider-wsl](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md)<br>[2026-11-24 raider-wsl](decision-models/campaign-20261124T224117Z-ce08f5a6-routing-decision-models-1/README.md)<br>[2026-11-18 raider-wsl](llm-routing/campaign-20261118T051019Z-d72bad77-routing-llm-routing-1/README.md)<br>[2026-11-15 raider-windows](llm-routing/campaign-20261115T130420Z-a4e6c761-routing-llm-routing-1/README.md)<br>[2026-11-08 raider-windows](llm-routing/campaign-20261108T035738Z-332b0246-routing-llm-routing-1/README.md) |
| [category](index/model/category.md) | [2026-11-08 raider-ubuntu synthetic](llm-routing/campaign-20261108T013814Z-7ff2610d-routing-llm-routing-1/README.md) | – |

### model-offloading: models by harness

Each cell links to the report of every published run of that model on that harness, newest first. Models are ordered by their newest run.

| Model | [koboldcpp](index/harness/koboldcpp.md) | [lmstudio](index/harness/lmstudio.md) | [ollama](index/harness/ollama.md) |
|---|---|---|---|
| [glm45-air](index/model/glm45-air.md) | [2026-12-05 raider-windows cap 2048](model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/README.md) | [2026-12-05 raider-windows cap 2048](model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/README.md) | [2026-12-05 raider-windows cap 2048](model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/README.md) |
| [qwen35-122b-moe](index/model/qwen35-122b-moe.md) | [2026-12-05 raider-windows cap 2048](model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/README.md) | [2026-12-05 raider-windows cap 2048](model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/README.md) | [2026-12-05 raider-windows cap 2048](model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/README.md) |
| [gpt-oss-120b](index/model/gpt-oss-120b.md) | [2026-12-05 raider-windows cap 2048](model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/README.md) | [2026-12-05 raider-windows cap 2048](model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/README.md) | [2026-12-05 raider-windows cap 2048](model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/README.md) |
| [qwen4-35b-moe](index/model/qwen4-35b-moe.md) | [2026-12-04 raider-windows cap 2048 failed](model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/README.md) | [2026-12-04 raider-windows cap 2048](model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/README.md) | [2026-12-04 raider-windows cap 2048](model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/README.md) |
| [muse-glimmer-30b](index/model/muse-glimmer-30b.md) | [2026-12-04 raider-windows cap 2048](model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/README.md) | [2026-12-04 raider-windows cap 2048](model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/README.md) | [2026-12-04 raider-windows cap 2048](model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/README.md) |
| [inkling2-mini-26b](index/model/inkling2-mini-26b.md) | [2026-12-04 raider-windows cap 2048](model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/README.md) | [2026-12-04 raider-windows cap 2048](model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/README.md) | [2026-12-04 raider-windows cap 2048](model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/README.md) |
| [medgemma2-26b-moe](index/model/medgemma2-26b-moe.md) | [2026-12-04 raider-windows cap 2048](model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/README.md) | [2026-12-04 raider-windows cap 2048](model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/README.md) | [2026-12-04 raider-windows cap 2048](model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/README.md) |
| [gemma4-26b-moe](index/model/gemma4-26b-moe.md) | [2026-11-18 raider-wsl cap 2048](model-offloading/campaign-20261118T050451Z-60d1fe39-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1/README.md)<br>[2026-11-11 raider-windows cap 2048](model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/README.md) | [2026-11-22 raider-wsl cap 2048](model-offloading/campaign-20261122T143702Z-f61498fb-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1/README.md)<br>[2026-11-11 raider-windows cap 2048](model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/README.md) | [2026-11-23 raider-wsl cap 2048](model-offloading/campaign-20261123T104721Z-e2a3aa26-offload-model-offloading-1/README.md)<br>[2026-11-18 raider-wsl cap 2048](model-offloading/campaign-20261118T120658Z-2f4fa5af-offload-model-offloading-1/README.md)<br>[2026-11-18 raider-wsl cap 2048 failed](model-offloading/campaign-20261118T050451Z-60d1fe39-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048 failed](model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1/README.md)<br>[2026-11-11 raider-windows cap 2048 failed](model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/README.md) |
| [kimi-dev-72b](index/model/kimi-dev-72b.md) | [2026-11-18 raider-wsl cap 2048](model-offloading/campaign-20261118T014808Z-cc8eec8c-offload-model-offloading-1/README.md)<br>[2026-11-16 raider-windows cap 2048](model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/README.md) | [2026-11-22 raider-wsl cap 2048](model-offloading/campaign-20261122T124804Z-80069b0a-offload-model-offloading-1/README.md)<br>[2026-11-16 raider-windows cap 2048 failed](model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048 failed](model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/README.md) | [2026-11-18 raider-wsl cap 2048](model-offloading/campaign-20261118T091847Z-e5ed63b4-offload-model-offloading-1/README.md)<br>[2026-11-18 raider-wsl cap 2048 failed](model-offloading/campaign-20261118T014808Z-cc8eec8c-offload-model-offloading-1/README.md)<br>[2026-11-16 raider-windows cap 2048](model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/README.md) |
| [mistral-small31](index/model/mistral-small31.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T195001Z-d94a644a-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/README.md) | [2026-11-22 raider-wsl cap 2048](model-offloading/campaign-20261122T122121Z-ad75034c-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/README.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T195001Z-d94a644a-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/README.md) |
| [deepseek-r1-70b](index/model/deepseek-r1-70b.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T220944Z-fb65881a-offload-model-offloading-1/README.md)<br>[2026-11-16 raider-windows cap 2048](model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/README.md) | [2026-11-22 raider-wsl cap 2048](model-offloading/campaign-20261122T101018Z-e2ea6a6f-offload-model-offloading-1/README.md)<br>[2026-11-16 raider-windows cap 2048](model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/README.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T220944Z-fb65881a-offload-model-offloading-1/README.md)<br>[2026-11-16 raider-windows cap 2048](model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/README.md) |
| [llama3-70b](index/model/llama3-70b.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T213717Z-0797f5e5-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/README.md) | [2026-11-22 raider-wsl cap 2048](model-offloading/campaign-20261122T094709Z-cbbdfa68-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/README.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T213717Z-0797f5e5-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/README.md) |
| [llama31-70b](index/model/llama31-70b.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T202720Z-89dcd579-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/README.md) | [2026-11-22 raider-wsl cap 2048](model-offloading/campaign-20261122T092400Z-30894afc-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/README.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T202720Z-89dcd579-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/README.md) |
| [llama33-70b](index/model/llama33-70b.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T210308Z-f839a69f-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/README.md) | [2026-11-22 raider-wsl cap 2048](model-offloading/campaign-20261122T090027Z-2fbb4fe0-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/README.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T210308Z-f839a69f-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/README.md) |
| [qwen35-35b-moe](index/model/qwen35-35b-moe.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T070552Z-eb1d47f8-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/README.md) | [2026-11-22 raider-wsl cap 2048](model-offloading/campaign-20261122T083921Z-1f20982a-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/README.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T070552Z-eb1d47f8-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/README.md) |
| [laguna-xs21](index/model/laguna-xs21.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T061720Z-22ef705a-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/README.md) | [2026-11-22 raider-wsl cap 2048](model-offloading/campaign-20261122T080915Z-a8f825b0-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/README.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T061720Z-22ef705a-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/README.md) |
| [nemotron-super-49b](index/model/nemotron-super-49b.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T152529Z-a4c8f742-offload-model-offloading-1/README.md)<br>[2026-11-16 raider-windows cap 2048](model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1/README.md)<br>[2026-11-09 raider-windows cap 2048](model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/README.md) | [2026-11-22 raider-wsl cap 2048](model-offloading/campaign-20261122T051919Z-18802dd7-offload-model-offloading-1/README.md)<br>[2026-11-16 raider-windows cap 2048](model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1/README.md)<br>[2026-11-09 raider-windows cap 2048](model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/README.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T152529Z-a4c8f742-offload-model-offloading-1/README.md)<br>[2026-11-16 raider-windows cap 2048](model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1/README.md)<br>[2026-11-09 raider-windows cap 2048](model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/README.md) |
| [deepseek-r1-32b](index/model/deepseek-r1-32b.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T080318Z-29021cec-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1/README.md)<br>[2026-11-09 raider-windows cap 2048](model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/README.md) | [2026-11-22 raider-wsl cap 2048](model-offloading/campaign-20261122T035237Z-c1de26ec-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1/README.md)<br>[2026-11-09 raider-windows cap 2048](model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/README.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T080318Z-29021cec-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1/README.md)<br>[2026-11-09 raider-windows cap 2048](model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/README.md)<br>[2026-11-08 raider-windows cap 2048](model-offloading/campaign-20261108T140651Z-a0b0cfdf-offload-model-offloading-1/README.md)<br>[2026-11-08 raider-windows cap 256](model-offloading/campaign-20261108T035738Z-332b0246-offload-model-offloading-1/README.md)<br>[2026-11-08 raider-windows cap 256 failed](model-offloading/campaign-20261108T035331Z-833eafe8-offload-model-offloading-1/README.md) |
| [gemma4-31b](index/model/gemma4-31b.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T052908Z-16a250ab-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1/README.md)<br>[2026-11-09 raider-windows cap 2048](model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/README.md) | [2026-11-22 raider-wsl cap 2048](model-offloading/campaign-20261122T030132Z-4cfa054c-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1/README.md)<br>[2026-11-09 raider-windows cap 2048](model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/README.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T052908Z-16a250ab-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1/README.md)<br>[2026-11-09 raider-windows cap 2048](model-offloading/campaign-20261109T180247Z-c38f462b-offload-model-offloading-1/README.md)<br>[2026-11-09 raider-windows cap 2048 failed](model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/README.md) |
| [phi4-reasoning-plus](index/model/phi4-reasoning-plus.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T101636Z-6ef57688-offload-model-offloading-1/README.md)<br>[2026-11-16 raider-windows cap 2048](model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/README.md) | [2026-11-22 raider-wsl cap 2048](model-offloading/campaign-20261122T012251Z-02ce34e6-offload-model-offloading-1/README.md)<br>[2026-11-16 raider-windows cap 2048](model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/README.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T101636Z-6ef57688-offload-model-offloading-1/README.md)<br>[2026-11-16 raider-windows cap 2048](model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/README.md) |
| [qwen38-27b](index/model/qwen38-27b.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T044726Z-01d2a5a1-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1/README.md)<br>[2026-11-09 raider-windows cap 2048](model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/README.md) | [2026-11-22 raider-wsl cap 2048](model-offloading/campaign-20261122T010725Z-569a049b-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1/README.md)<br>[2026-11-09 raider-windows cap 2048](model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/README.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T044726Z-01d2a5a1-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1/README.md)<br>[2026-11-09 raider-windows cap 2048](model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/README.md) |
| [gemma3-27b](index/model/gemma3-27b.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T073753Z-bee9d8ce-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1/README.md)<br>[2026-11-09 raider-windows cap 2048](model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/README.md) | [2026-11-22 raider-wsl cap 2048](model-offloading/campaign-20261122T004854Z-df06d9cb-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1/README.md)<br>[2026-11-09 raider-windows cap 2048](model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/README.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T073753Z-bee9d8ce-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1/README.md)<br>[2026-11-09 raider-windows cap 2048](model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/README.md) |
| [nemotron-nano-30b](index/model/nemotron-nano-30b.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T064606Z-ca04bbea-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1/README.md)<br>[2026-11-09 raider-windows cap 2048](model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/README.md) | [2026-11-22 raider-wsl cap 2048](model-offloading/campaign-20261122T003348Z-8d8d894b-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1/README.md)<br>[2026-11-09 raider-windows cap 2048](model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/README.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T064606Z-ca04bbea-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1/README.md)<br>[2026-11-09 raider-windows cap 2048](model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/README.md) |
| [kimi-linear-48b](index/model/kimi-linear-48b.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T043857Z-d2cbbd81-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/README.md) | [2026-11-22 raider-wsl cap 2048](model-offloading/campaign-20261122T001756Z-e1adff6b-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/README.md) | [2026-11-17 raider-wsl cap 2048](model-offloading/campaign-20261117T043857Z-d2cbbd81-offload-model-offloading-1/README.md)<br>[2026-11-15 raider-windows cap 2048](model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1/README.md)<br>[2026-11-10 raider-windows cap 2048](model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/README.md) |

### hardware-fit: models by harness

Each cell links to the report of every published run of that model on that harness, newest first. Models are ordered by their newest run.

| Model | [koboldcpp](index/harness/koboldcpp.md) | [lmstudio](index/harness/lmstudio.md) | [ollama](index/harness/ollama.md) | [projection](index/harness/projection.md) |
|---|---|---|---|---|
| [medgemma2-e4b-q8_0](index/model/medgemma2-e4b-q8_0.md) | [2026-12-04 raider-windows cap 2048 failed](hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/README.md) | [2026-12-04 raider-windows cap 2048 failed](hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/README.md) | [2026-12-04 raider-windows cap 2048 failed](hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/README.md) | – |
| [gpt-oss-20b-mxfp4](index/model/gpt-oss-20b-mxfp4.md) | [2026-12-04 raider-windows cap 2048](hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md) | [2026-12-04 raider-windows cap 2048](hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md) | [2026-12-04 raider-windows cap 2048](hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md) | – |
| [inkling2-mini-26b-iq4_nl](index/model/inkling2-mini-26b-iq4_nl.md) | [2026-11-24 raider-wsl cap 2048](hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/README.md) | [2026-11-24 raider-wsl cap 2048](hardware-fit/campaign-20261124T232244Z-86c68e03-fit-hardware-fit-1/README.md) | [2026-11-24 raider-wsl cap 2048 failed](hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/README.md) | – |
| [muse-glimmer-30b-kquant-17gb-q4_k_m](index/model/muse-glimmer-30b-kquant-17gb-q4_k_m.md) | [2026-11-24 raider-wsl cap 2048](hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/README.md) | [2026-11-24 raider-wsl cap 2048](hardware-fit/campaign-20261124T232244Z-86c68e03-fit-hardware-fit-1/README.md) | [2026-11-24 raider-wsl cap 2048](hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/README.md) | – |
| [qwen38-27b-ud-q4_k_xl](index/model/qwen38-27b-ud-q4_k_xl.md) | [2026-11-24 raider-wsl cap 2048](hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/README.md)<br>[2026-11-23 raider-wsl cap 2048](hardware-fit/campaign-20261123T060454Z-d3e0de27-fit-hardware-fit-1/README.md) | [2026-11-23 raider-wsl cap 2048](hardware-fit/campaign-20261123T120632Z-53d7833d-fit-hardware-fit-1/README.md) | [2026-11-24 raider-wsl cap 2048](hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/README.md)<br>[2026-11-23 raider-wsl cap 2048](hardware-fit/campaign-20261123T120632Z-53d7833d-fit-hardware-fit-1/README.md) | – |
| [measured-models-gguf](index/model/measured-models-gguf.md) | – | – | – | [2026-11-23 raider-wsl](hardware-fit/campaign-20261123T060120Z-252fece8-fit-hardware-fit-1/README.md) |
| [measured-models-gguf-as-found](index/model/measured-models-gguf-as-found.md) | – | – | – | [2026-11-23 raider-wsl](hardware-fit/campaign-20261123T060120Z-252fece8-fit-hardware-fit-1/README.md) |

### transcription: models by harness

Each cell links to the report of every published run of that model on that harness, newest first. Models are ordered by their newest run.

| Model | [ollama-api-audio](index/harness/ollama-api-audio.md) | [ollama-audio-cli](index/harness/ollama-audio-cli.md) | [openai-whisper](index/harness/openai-whisper.md) |
|---|---|---|---|
| [gemma4-e4b](index/model/gemma4-e4b.md) | [2026-12-03 raider-windows](transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/README.md) | – | – |
| [lfm3-audio-2b](index/model/lfm3-audio-2b.md) | [2026-12-03 raider-windows](transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/README.md) | – | – |
| [whisper-large-v3-turbo-float16](index/model/whisper-large-v3-turbo-float16.md) | – | – | [2026-12-03 raider-windows](transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/README.md) |
| [granite-speech-5.0-2b-q8_0](index/model/granite-speech-5.0-2b-q8_0.md) | – | [2026-12-02 raider-windows](transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/README.md) | – |
| [whisper-large-v3-float16](index/model/whisper-large-v3-float16.md) | – | – | [2026-12-02 raider-windows](transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/README.md) |

### Results by class and cohort

These results are not ranked with other experiments. Two runs are comparable only when their cohort digests are equal; fixture and score-only runs do not measure a model.

**Fixture runs** (fixture)

| Experiment | Cohorts | Mode | OS | Harness | Model | Status | Checks passed, all cohorts of the job | Run |
|---|---|---|---|---|---|---|---:|---|
| [legal-models](index/experiment/legal-models.md) | 51bfc24c09cb, a703a0efa8ee, ec47becd2a64, f42b95936572 | retrieval | windows-11-wsl2-ubuntu-26.04 | [fixture](index/harness/fixture.md) | [fixture](index/model/fixture.md) | succeeded (fixture) | 39/56 | [2026-11-18](legal-benchmark/campaign-20261118T064854Z-6746b621-retrieval-legal-benchmark-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 6bf6a5a2277b, 6f2d41f843f3, baeeaeeac14f, cd5c9a086d15 | retrieval | windows-11-native | [fixture](index/harness/fixture.md) | [fixture](index/model/fixture.md) | succeeded (fixture) | 39/56 | [2026-11-15](legal-benchmark/campaign-20261115T133729Z-ff84f63f-retrieval-legal-benchmark-1/README.md) |

**Measured runs** (measured)

| Experiment | Cohorts | Mode | OS | Harness | Model | Status | Checks passed, all cohorts of the job | Run |
|---|---|---|---|---|---|---|---:|---|
| [legal-models](index/experiment/legal-models.md) | 60ba9ac6d37e, 80204a801548, 89cc4f5ff8fe | generation | windows-11-native | [lmstudio](index/harness/lmstudio.md) | [llm-eval-nemotron-nano-30b](index/model/llm-eval-nemotron-nano-30b.md) | succeeded (measured) | 0/32 | [2026-12-10](legal-models/campaign-20261210T132837Z-7ddc1b77-generation-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 7c5c2c625533, c64392b13beb, f90f1a88d12c | workflow | windows-11-native | [lmstudio](index/harness/lmstudio.md) | [llm-eval-nemotron-nano-30b](index/model/llm-eval-nemotron-nano-30b.md) | succeeded (measured) | 0/32 | [2026-12-10](legal-models/campaign-20261210T132837Z-7ddc1b77-workflow-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 41d0bd169b70, c305854083d7, d86269b33bd3 | generation | windows-11-native | [lmstudio](index/harness/lmstudio.md) | [llm-eval-muse-glimmer-30b](index/model/llm-eval-muse-glimmer-30b.md) | succeeded (measured) | 4/32 | [2026-12-10](legal-models/campaign-20261210T025857Z-98b220c9-generation-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 09a98276a9ba, ba9cd2980b88, e061597574ea | workflow | windows-11-native | [lmstudio](index/harness/lmstudio.md) | [llm-eval-muse-glimmer-30b](index/model/llm-eval-muse-glimmer-30b.md) | succeeded (measured) | 1/32 | [2026-12-10](legal-models/campaign-20261210T025857Z-98b220c9-workflow-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 11cc73593d7e, 698680b7f626, a577cae0417c | generation | windows-11-native | [lmstudio](index/harness/lmstudio.md) | [llm-eval-inkling2-mini-26b](index/model/llm-eval-inkling2-mini-26b.md) | succeeded (measured) | 5/32 | [2026-12-10](legal-models/campaign-20261210T013425Z-a8d6fdec-generation-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 55e391e78684, c1161c6600d1, d1cb5e2fd56c | workflow | windows-11-native | [lmstudio](index/harness/lmstudio.md) | [llm-eval-inkling2-mini-26b](index/model/llm-eval-inkling2-mini-26b.md) | succeeded (measured) | 2/32 | [2026-12-10](legal-models/campaign-20261210T013425Z-a8d6fdec-workflow-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | d256c18fe819, d6b8787cfaf7, e47dd204632a | generation | windows-11-native | [lmstudio](index/harness/lmstudio.md) | [llm-eval-gpt-oss-20b](index/model/llm-eval-gpt-oss-20b.md) | succeeded (measured) | 5/32 | [2026-12-10](legal-models/campaign-20261210T011455Z-2f788ddb-generation-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 3ff99bdd3a15, 4df963bd4d88, 932d0d1e180e | workflow | windows-11-native | [lmstudio](index/harness/lmstudio.md) | [llm-eval-gpt-oss-20b](index/model/llm-eval-gpt-oss-20b.md) | succeeded (measured) | 2/32 | [2026-12-10](legal-models/campaign-20261210T011455Z-2f788ddb-workflow-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 7c9137aa12d1, a15092494928, b794dcdcf1f3 | generation | windows-11-native | [lmstudio](index/harness/lmstudio.md) | [llm-eval-gpt-oss-20b](index/model/llm-eval-gpt-oss-20b.md) | succeeded (measured) | 2/32 | [2026-12-10](legal-models/campaign-20261210T010353Z-49b13123-generation-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 41ceb15c4c2d, 564f859a8bf4, c21c58e81952 | workflow | windows-11-native | [lmstudio](index/harness/lmstudio.md) | [llm-eval-gpt-oss-20b](index/model/llm-eval-gpt-oss-20b.md) | succeeded (measured) | 0/32 | [2026-12-10](legal-models/campaign-20261210T010353Z-49b13123-workflow-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | dbe17fab1d18, ed4230cae747, f6bbd7fcc10f | generation | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-gemma4-31b](index/model/llm-eval-gemma4-31b.md) | succeeded (measured) | 4/32 | [2026-12-09](legal-models/campaign-20261209T201712Z-61e5ac06-generation-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 4c6d8ad6e3fb, ec8d154b257f, f41dd53d0ef4 | workflow | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-gemma4-31b](index/model/llm-eval-gemma4-31b.md) | succeeded (measured) | 4/32 | [2026-12-09](legal-models/campaign-20261209T201712Z-61e5ac06-workflow-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 4c0ffed9f294, 7f7be6dc9e50, a23659d76112 | generation | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-inkling2-mini-26b:locked](index/model/llm-eval-inkling2-mini-26b-locked.md) | succeeded (measured) | 5/32 | [2026-12-09](legal-models/campaign-20261209T041226Z-26e4ec87-generation-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 5e760bc79e74, 9f48a350d06d, c074fef0bf95 | workflow | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-inkling2-mini-26b:locked](index/model/llm-eval-inkling2-mini-26b-locked.md) | succeeded (measured) | 0/32 | [2026-12-09](legal-models/campaign-20261209T041226Z-26e4ec87-workflow-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 2699a86bd544, 3d9b5015f7b8, dca251baf06d | generation | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-gemma4-31b:locked](index/model/llm-eval-gemma4-31b-locked.md) | succeeded (measured) | 4/32 | [2026-12-08](legal-models/campaign-20261208T062955Z-08b0a5ef-generation-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 13487a8fa90a, 48a0a1d1c526, bd6f9c58f57e | workflow | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-gemma4-31b:locked](index/model/llm-eval-gemma4-31b-locked.md) | succeeded (measured) | 4/32 | [2026-12-08](legal-models/campaign-20261208T062955Z-08b0a5ef-workflow-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 27cf8b0daacf, 310754461448, fc93dbf5dd33 | generation | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-nemotron-nano-30b](index/model/llm-eval-nemotron-nano-30b.md) | succeeded (measured) | 0/32 | [2026-12-08](legal-models/campaign-20261208T025936Z-32edacf9-generation-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 233cd6bec67d, d7597b0534bc, db23f683a969 | workflow | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-nemotron-nano-30b](index/model/llm-eval-nemotron-nano-30b.md) | succeeded (measured) | 0/32 | [2026-12-08](legal-models/campaign-20261208T025936Z-32edacf9-workflow-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 177ff002475e, bd8a74f58609, f03e5f52de3d | generation | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-nemotron-nano-30b:locked](index/model/llm-eval-nemotron-nano-30b-locked.md) | succeeded (measured) | 0/32 | [2026-12-08](legal-models/campaign-20261208T012429Z-4a817079-generation-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 18f29f811045, 4eb82b3b8b6c, 9fbecb6702c6 | workflow | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-nemotron-nano-30b:locked](index/model/llm-eval-nemotron-nano-30b-locked.md) | succeeded (measured) | 0/32 | [2026-12-08](legal-models/campaign-20261208T012429Z-4a817079-workflow-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 4a429b68f0dd, 9430043192d9, a05ac18e1382 | generation | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-muse-glimmer-30b](index/model/llm-eval-muse-glimmer-30b.md) | succeeded (measured) | 0/32 | [2026-12-08](legal-models/campaign-20261208T010017Z-b10e190d-generation-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 16c5560a9ef2, 9078ce19be93, d4552f6bb236 | workflow | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-muse-glimmer-30b](index/model/llm-eval-muse-glimmer-30b.md) | succeeded (measured) | 3/32 | [2026-12-08](legal-models/campaign-20261208T010017Z-b10e190d-workflow-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 2617ad2e3307, 2f84233c5ef7, e2e2ece74bbd | generation | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-muse-glimmer-30b:locked](index/model/llm-eval-muse-glimmer-30b-locked.md) | succeeded (measured) | 6/32 | [2026-12-07](legal-models/campaign-20261207T191320Z-2d0adb91-generation-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 04451dc95701, 585ed35e2838, a8b441de61ae | workflow | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-muse-glimmer-30b:locked](index/model/llm-eval-muse-glimmer-30b-locked.md) | succeeded (measured) | 1/32 | [2026-12-07](legal-models/campaign-20261207T191320Z-2d0adb91-workflow-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 16350ae3c37c, 8a1e40eee5bf, c6719f5a81b0 | generation | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-muse-glimmer-30b](index/model/llm-eval-muse-glimmer-30b.md) | succeeded (measured) | 0/32 | [2026-12-07](legal-models/campaign-20261207T172926Z-e6ad4ebe-generation-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 04167ed74089, 4045d47d2bf9, f0b252c7c35b | workflow | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-muse-glimmer-30b](index/model/llm-eval-muse-glimmer-30b.md) | succeeded (measured) | 3/32 | [2026-12-07](legal-models/campaign-20261207T172926Z-e6ad4ebe-workflow-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 08e40f83f658, 727839c1aebe, e00bbd065c14 | generation | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-inkling2-mini-26b](index/model/llm-eval-inkling2-mini-26b.md) | succeeded (measured) | 6/32 | [2026-12-07](legal-models/campaign-20261207T170144Z-3beb2bb4-generation-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 4729522fc0b6, 83270afd95ea, ddabf557a75f | workflow | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-inkling2-mini-26b](index/model/llm-eval-inkling2-mini-26b.md) | succeeded (measured) | 4/32 | [2026-12-07](legal-models/campaign-20261207T170144Z-3beb2bb4-workflow-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 6a44f4b1c127, 92cdfc4086a2, 9309bd62995c | generation | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-inkling2-mini-26b](index/model/llm-eval-inkling2-mini-26b.md) | succeeded (measured) | 6/32 | [2026-12-07](legal-models/campaign-20261207T142101Z-aacfc33c-generation-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 760f260d7208, ee12b0dcef7f, f3a3732fe709 | workflow | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-inkling2-mini-26b](index/model/llm-eval-inkling2-mini-26b.md) | succeeded (measured) | 4/32 | [2026-12-07](legal-models/campaign-20261207T142101Z-aacfc33c-workflow-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 6c5ce9466464, c5047b255f7d, ec6a36d3e4a6 | generation | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-inkling2-mini-26b:locked](index/model/llm-eval-inkling2-mini-26b-locked.md) | succeeded (measured) | 0/32 | [2026-12-07](legal-models/campaign-20261207T135738Z-c3ed9e80-generation-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 1b57223db6e4, bb71e84e680d, fbd8110a45a5 | workflow | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-inkling2-mini-26b:locked](index/model/llm-eval-inkling2-mini-26b-locked.md) | succeeded (measured) | 0/32 | [2026-12-07](legal-models/campaign-20261207T135738Z-c3ed9e80-workflow-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 27a9ecde4e63, a4ee5583a16a, cad837f987a8 | generation | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-gpt-oss-20b](index/model/llm-eval-gpt-oss-20b.md) | succeeded (measured) | 0/32 | [2026-12-07](legal-models/campaign-20261207T134722Z-47beb582-generation-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 216bb9600054, f67b6033b816, fd62bf400f17 | workflow | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-gpt-oss-20b](index/model/llm-eval-gpt-oss-20b.md) | succeeded (measured) | 0/32 | [2026-12-07](legal-models/campaign-20261207T134722Z-47beb582-workflow-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 594a604317dd, 626eb4a36b97, aa46a68a00d9 | generation | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-gpt-oss-20b](index/model/llm-eval-gpt-oss-20b.md) | succeeded (measured) | 0/32 | [2026-12-07](legal-models/campaign-20261207T131154Z-9012fab1-generation-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 1c611723fa5e, 76dd6c987ede, 82344d84e88d | workflow | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-gpt-oss-20b](index/model/llm-eval-gpt-oss-20b.md) | succeeded (measured) | 0/32 | [2026-12-07](legal-models/campaign-20261207T131154Z-9012fab1-workflow-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 13e8831cc2f0, 89774a4b332d, f1af27682073 | generation | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-gpt-oss-20b:locked](index/model/llm-eval-gpt-oss-20b-locked.md) | succeeded (measured) | 3/32 | [2026-12-07](legal-models/campaign-20261207T124952Z-d65249d5-generation-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 708617553dfd, 8b233c79679d, e739557c8bac | workflow | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-gpt-oss-20b:locked](index/model/llm-eval-gpt-oss-20b-locked.md) | succeeded (measured) | 0/32 | [2026-12-07](legal-models/campaign-20261207T124952Z-d65249d5-workflow-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 1b593ceffc27, 24f4f325192e, b7714095ec71 | generation | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-gpt-oss-20b:locked](index/model/llm-eval-gpt-oss-20b-locked.md) | succeeded (measured) | 4/32 | [2026-12-07](legal-models/campaign-20261207T124257Z-1d771b60-generation-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 20bd8358c19b, 2af6ff482dd8, 6f5242e5d7de | workflow | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-gpt-oss-20b:locked](index/model/llm-eval-gpt-oss-20b-locked.md) | succeeded (measured) | 3/32 | [2026-12-07](legal-models/campaign-20261207T124257Z-1d771b60-workflow-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | a4c61fc0ea5c, b128b835b565 | generation | windows-11-wsl2-ubuntu-26.04 | [ollama](index/harness/ollama.md) | [llm-eval-kimi-linear-48b:locked](index/model/llm-eval-kimi-linear-48b-locked.md) | succeeded (measured) | 0/32 | [2026-11-18](legal-benchmark/campaign-20261118T064854Z-6746b621-generation-legal-benchmark-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 472486def2e9, 6c4923f1df12 | workflow | windows-11-wsl2-ubuntu-26.04 | [ollama](index/harness/ollama.md) | [llm-eval-kimi-linear-48b:locked](index/model/llm-eval-kimi-linear-48b-locked.md) | succeeded (measured) | 0/32 | [2026-11-18](legal-benchmark/campaign-20261118T064854Z-6746b621-workflow-legal-benchmark-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 73ba2c0309ec, 9410c5b3239f | generation | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-kimi-linear-48b:locked](index/model/llm-eval-kimi-linear-48b-locked.md) | succeeded (measured) | 0/32 | [2026-11-15](legal-benchmark/campaign-20261115T133729Z-ff84f63f-generation-legal-benchmark-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 2e44e4cdb02b, 39c96ebf6e5d | workflow | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-kimi-linear-48b:locked](index/model/llm-eval-kimi-linear-48b-locked.md) | succeeded (measured) | 0/32 | [2026-11-15](legal-benchmark/campaign-20261115T133729Z-ff84f63f-workflow-legal-benchmark-1/README.md) |

**Score-only runs** (score-only)

| Experiment | Cohorts | Mode | OS | Harness | Model | Status | Checks passed, all cohorts of the job | Run |
|---|---|---|---|---|---|---|---:|---|
| [legal-models](index/experiment/legal-models.md) | 098bab0f1df5, 38bd733b8252, 87a1b6c26f51 | score | windows-11-native | [lmstudio](index/harness/lmstudio.md) | [llm-eval-nemotron-nano-30b](index/model/llm-eval-nemotron-nano-30b.md) | succeeded (score-only) | 0/32 | [2026-12-10](legal-models/campaign-20261210T141354Z-db613e41-score-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 171263220dc8, 354c87b9bf8d, bfd2cda283a1 | score | windows-11-native | [lmstudio](index/harness/lmstudio.md) | [llm-eval-muse-glimmer-30b](index/model/llm-eval-muse-glimmer-30b.md) | succeeded (score-only) | 4/32 | [2026-12-10](legal-models/campaign-20261210T060301Z-ef825547-score-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 0582799114d3, 5ec7c1aadfef, 882f86cfb459 | score | windows-11-native | [lmstudio](index/harness/lmstudio.md) | [llm-eval-inkling2-mini-26b](index/model/llm-eval-inkling2-mini-26b.md) | succeeded (score-only) | 5/32 | [2026-12-10](legal-models/campaign-20261210T025833Z-c99683be-score-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 00e37db5ca72, d3002e8016b9, fb13ab824cc2 | score | windows-11-native | [lmstudio](index/harness/lmstudio.md) | [llm-eval-gpt-oss-20b](index/model/llm-eval-gpt-oss-20b.md) | succeeded (score-only) | 5/32 | [2026-12-10](legal-models/campaign-20261210T013357Z-256937bf-score-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 3ef25fd97e0f, 40aaf002b1ad, 939c35391d2d | score | windows-11-native | [lmstudio](index/harness/lmstudio.md) | [llm-eval-gpt-oss-20b](index/model/llm-eval-gpt-oss-20b.md) | succeeded (score-only) | 2/32 | [2026-12-10](legal-models/campaign-20261210T011432Z-2dc3e66d-score-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 0be4984779e9, 2eb47cf9b808, 649989a79dbc | score | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-gemma4-31b](index/model/llm-eval-gemma4-31b.md) | succeeded (score-only) | 4/32 | [2026-12-10](legal-models/campaign-20261210T010216Z-b2a208b7-score-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 0ff3154b85de, 354ed5318dd5, 3ddc3f438356 | score | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-inkling2-mini-26b:locked](index/model/llm-eval-inkling2-mini-26b-locked.md) | succeeded (score-only) | 5/32 | [2026-12-09](legal-models/campaign-20261209T054119Z-393ca398-score-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 0a55f6aaed74, 7270b3ebd1f4, ade786501e4a | score | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-gemma4-31b:locked](index/model/llm-eval-gemma4-31b-locked.md) | succeeded (score-only) | 4/32 | [2026-12-08](legal-models/campaign-20261208T111745Z-4b96594c-score-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 052d224c8123, b04f83d36b85, f7db87bd795f | score | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-nemotron-nano-30b](index/model/llm-eval-nemotron-nano-30b.md) | succeeded (score-only) | 0/32 | [2026-12-08](legal-models/campaign-20261208T033940Z-b428e5ac-score-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 28c3471bef68, b74fd3e2591c, cbbccfb09d54 | score | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-nemotron-nano-30b:locked](index/model/llm-eval-nemotron-nano-30b-locked.md) | succeeded (score-only) | 0/32 | [2026-12-08](legal-models/campaign-20261208T015859Z-e23b604b-score-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 5cf20373df73, 86ddc8f73bb0, b79fff139cb4 | score | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-muse-glimmer-30b](index/model/llm-eval-muse-glimmer-30b.md) | succeeded (score-only) | 0/32 | [2026-12-08](legal-models/campaign-20261208T012307Z-ee65e112-score-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 25880155dae0, b68212c7721e, fb4d23c4193f | score | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-muse-glimmer-30b:locked](index/model/llm-eval-muse-glimmer-30b-locked.md) | succeeded (score-only) | 6/32 | [2026-12-07](legal-models/campaign-20261207T220146Z-50666e52-score-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 7356adaba1a3, ad91ab7db7fc, d4013e2f3633 | score | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-muse-glimmer-30b](index/model/llm-eval-muse-glimmer-30b.md) | succeeded (score-only) | 0/32 | [2026-12-07](legal-models/campaign-20261207T175217Z-8e349a56-score-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 2bf7e09df009, b5b2c9a05821, dd33052f596d | score | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-inkling2-mini-26b](index/model/llm-eval-inkling2-mini-26b.md) | succeeded (score-only) | 6/32 | [2026-12-07](legal-models/campaign-20261207T171959Z-4b4cfe34-score-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 0f6487bfe86f, ac30b64ceac7, b8c9d72402e9 | score | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-inkling2-mini-26b](index/model/llm-eval-inkling2-mini-26b.md) | succeeded (score-only) | 6/32 | [2026-12-07](legal-models/campaign-20261207T143901Z-59d3a838-score-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 753231a63d89, a303d5832775, e737f47e9207 | score | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-inkling2-mini-26b:locked](index/model/llm-eval-inkling2-mini-26b-locked.md) | succeeded (score-only) | 0/32 | [2026-12-07](legal-models/campaign-20261207T141550Z-3ab60495-score-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 1d3eb316bb28, 5a0ff86d1424, 88ba3a316406 | score | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-gpt-oss-20b](index/model/llm-eval-gpt-oss-20b.md) | succeeded (score-only) | 0/32 | [2026-12-07](legal-models/campaign-20261207T135653Z-141b6d2e-score-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | bbbf5b474b6e, c4b6de40647b, f10c0debf5f5 | score | windows-11-native | [koboldcpp](index/harness/koboldcpp.md) | [llm-eval-gpt-oss-20b](index/model/llm-eval-gpt-oss-20b.md) | succeeded (score-only) | 0/32 | [2026-12-07](legal-models/campaign-20261207T131812Z-9d305c94-score-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 5742e5413d50, 7a63aa649b63, 9426153c82af | score | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-gpt-oss-20b:locked](index/model/llm-eval-gpt-oss-20b-locked.md) | succeeded (score-only) | 3/32 | [2026-12-07](legal-models/campaign-20261207T125606Z-a649cb66-score-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 344ac34479c7, 5eea533aaadc, 80043cb11bee | score | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-gpt-oss-20b:locked](index/model/llm-eval-gpt-oss-20b-locked.md) | succeeded (score-only) | 4/32 | [2026-12-07](legal-models/campaign-20261207T124930Z-7782ec3e-score-legal-models-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 1ebf89d17c04, 79bcd479444d | score | windows-11-wsl2-ubuntu-26.04 | [ollama](index/harness/ollama.md) | [llm-eval-kimi-linear-48b:locked](index/model/llm-eval-kimi-linear-48b-locked.md) | succeeded (score-only) | 0/32 | [2026-11-18](legal-benchmark/campaign-20261118T071704Z-9ee36cc3-score-legal-benchmark-1/README.md) |
| [legal-models](index/experiment/legal-models.md) | 2a8c00595072, 91eb97d690a1 | score | windows-11-native | [ollama](index/harness/ollama.md) | [llm-eval-kimi-linear-48b:locked](index/model/llm-eval-kimi-linear-48b-locked.md) | succeeded (score-only) | 0/32 | [2026-11-15](legal-benchmark/campaign-20261115T140033Z-ed2177f1-score-legal-benchmark-1/README.md) |

Full table and per-category pages: [results index](index/README.md). Inspect workloads, placement and reproducibility details in the [setup evidence](index/recommended/README.md).

<!-- results-index:end -->

## Results by experiment, harness and model

### Experiment `decision-models`, formerly `llm-routing` (mode `decision`)

A router model picks the category of each prompt; decisions are scored against labels. Workload `original-routing-smoke`, 3 requests in each of the coding and math categories.

#### Harness: Ollama 0.40.21 (SystemOne API)

##### Models: the fourteen case templates, eleven decision models of the Ollama library with `tev1`, `d3` and `kev` at two sizes

Hardware configuration `raider-windows`, [run of 2026-12-05 12:16](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) ([notes](#decision-models-on-windows-2026-12-05)). Latency is over the six decisions of each model.

| Model | Decisions | Accuracy | Macro F1 | Brier (median) | Router latency s (median / p95) |
|---|---:|---:|---:|---:|---:|
| `llm-eval-d1-omni:locked` | 6 | 1.00 | 1.00 | 0.0929 | 0.015 / 0.031 |
| `llm-eval-laya:locked` | 6 | 1.00 | 1.00 | 0.0841 | 0.016 / 0.037 |
| `llm-eval-d1:locked` | 6 | 1.00 | 1.00 | 0.0029 | 0.018 / 0.031 |
| `llm-eval-tev1-0.8b:locked` | 6 | 1.00 | 1.00 | 0.0179 | 0.021 / 0.030 |
| `llm-eval-kev-4b-q8-0:locked` | 6 | 1.00 | 1.00 | 0.0698 | 0.027 / 0.041 |
| `llm-eval-d3-4b-q8-0:locked` | 6 | 1.00 | 1.00 | <0.0001 | 0.034 / 0.048 |
| `llm-eval-kev-9b-q8-0:locked` | 6 | 1.00 | 1.00 | 0.0181 | 0.033 / 0.047 |
| `llm-eval-tev1:locked` | 6 | 1.00 | 1.00 | 0.0009 | 0.045 / 0.047 |
| `llm-eval-nimble:locked` | 6 | 1.00 | 1.00 | <0.0001 | 0.052 / 0.069 |
| `llm-eval-nimble-v3:locked` | 6 | 1.00 | 1.00 | <0.0001 | 0.062 / 0.065 |
| `llm-eval-d3-9b-q8-0:locked` | 6 | 1.00 | 1.00 | <0.0001 | 0.061 / 0.064 |
| `llm-eval-pplx-decider:locked` | 6 | 1.00 | 1.00 | <0.0001 | 0.112 / 0.134 |
| `llm-eval-clef-flash:locked` | 6 | 1.00 | 1.00 | 0.0004 | 0.174 / 0.180 |
| `llm-eval-clef:locked` | 6 | 1.00 | 1.00 | <0.0001 | 0.474 / 0.494 |

All fourteen routers classify the smoke prompts perfectly with no abstentions and no fallbacks. `d1-omni`, `laya` and `d1` decide in under 20 ms; `clef-flash` and `clef` take 0.17 and 0.47 s, because Ollama placed only 10 of 33 and 4 of 65 of their layers on the GPU. `d1-omni`, `laya` and `kev:4b-q8_0` are the least sure of their right choices. Six labelled decisions per router is a smoke-level sample and does not establish routing quality on real traffic.

#### Harness: Ollama 0.40.16 (SystemOne API)

##### Models: the ten case templates, nine decision models of the Ollama library with `tev1` at two sizes

Hardware configuration `raider-wsl`, [run of 2026-11-24 22:46](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md), the second of two campaigns of that day ([notes](#decision-models-in-wsl2-of-2026-11-24)). Latency is over the six decisions of each model.

| Model | Decisions | Accuracy | Macro F1 | Brier (median) | Router latency s (median / p95) |
|---|---:|---:|---:|---:|---:|
| `llm-eval-d1:locked` | 6 | 1.00 | 1.00 | 0.0030 | 0.012 / 0.015 |
| `llm-eval-laya:locked` | 6 | 1.00 | 1.00 | 0.0851 | 0.018 / 0.051 |
| `llm-eval-d1-omni:locked` | 6 | 1.00 | 1.00 | 0.0912 | 0.013 / 0.020 |
| `llm-eval-tev1-0.8b:locked` | 6 | 1.00 | 1.00 | 0.0216 | 0.017 / 0.020 |
| `llm-eval-tev1:locked` | 6 | 1.00 | 1.00 | 0.0009 | 0.031 / 0.038 |
| `llm-eval-clef-flash:locked` | 6 | 1.00 | 1.00 | 0.0004 | 0.045 / 0.049 |
| `llm-eval-nimble-v3:locked` | 6 | 1.00 | 1.00 | <0.0001 | 0.044 / 0.045 |
| `llm-eval-nimble:locked` | 6 | 1.00 | 1.00 | <0.0001 | 0.051 / 0.054 |
| `llm-eval-pplx-decider:locked` | 6 | 1.00 | 1.00 | <0.0001 | 0.104 / 0.108 |
| `llm-eval-clef:locked` | 6 | 1.00 | 1.00 | <0.0001 | 0.441 / 0.500 |

All ten routers classify the smoke prompts perfectly with no abstentions or policy violations. The four smallest models decide in under 20 ms; `clef`, the largest, takes about 0.44 s because Ollama placed only 58 of its 65 layers on the GPU. The smallest models are also the least sure of their right choices. Six labelled decisions per router is a smoke-level sample and does not establish routing quality on real traffic.

#### Harness: Ollama 0.40.15 (SystemOne API)

##### Models: `llm-eval-nimble:locked` and `llm-eval-tev1:locked`

Hardware configuration `raider-windows`, [run of 2026-11-08 03:57](llm-routing/campaign-20261108T035738Z-332b0246-routing-llm-routing-1/README.md).

| Model | Decisions | Accuracy | Macro F1 | Brier (median) | Router latency s (median / p95) |
|---|---:|---:|---:|---:|---:|
| `llm-eval-nimble:locked` | 6 | 1.00 | 1.00 | <0.0001 | 0.050 / 0.070 |
| `llm-eval-tev1:locked` | 6 | 1.00 | 1.00 | 0.0010 | 0.028 / 0.052 |

Both routers classify the smoke prompts perfectly with no abstentions or policy violations. Tev1 is roughly 1.8x faster; Nimble is better calibrated. Six labelled decisions per router is a smoke-level sample and does not establish routing quality on real traffic.

#### Harness: built-in `category` router (synthetic fixture)

Declared for hardware configuration `raider-ubuntu`, [run of 2026-11-08 01:38](llm-routing/campaign-20261108T013814Z-7ff2610d-routing-llm-routing-1/README.md): 2 synthetic requests, 0 errors. It validates the harness end to end (plan, run, report, status) at zero cost and establishes nothing about model quality or hardware performance. No real `raider-ubuntu` measurements exist yet.

### Experiment `model-offloading` (mode `category-smoke`)

Model quality, performance and memory placement of an over-VRAM model on one serving harness. Workload: three short-answer tasks in each of the reasoning, coding and math categories, 3 repeats plus 1 warmup per task, 4,096-token context, one request at a time.

#### Harness: Ollama 0.40.15

Pinned archive install, private server on loopback, one loaded model, one parallel request.

##### Model: `gemma4-26b-moe` (gemma-4-26B-A4B-it bf16, 50.5 GB GGUF in two parts, SHA256-locked)

Not measured. `ollama create` rejects the model with `invalid split GGUF: split GGUF "google_gemma-4-26B-A4B-it-bf16-00001-of-00002.gguf" has 1 shards, expected 2`: the harness writes a Modelfile with one `FROM` line naming the first part, so Ollama 0.40.15 is never given the second. The [campaign of 2026-11-11 11:02](model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/README.md) records this job as failed and the report as incomplete. In WSL2 the job ran after the launcher was changed to name the directory of the parts, and succeeded; see the [WSL2 section](#wsl2-measurement-of-2026-11-17-and-2026-11-18). It was not rerun on Windows.

##### Model: `kimi-dev-72b` (Kimi-Dev-72B Q4_K_M, 47.4 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 81 layers on GPU (confirmed in the backend log), 16 CPU threads, harness-managed server.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 19:41](model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 178.5 / 518.7 | 0.48 | 0.5 | 420 / 1208 | 2.35 | stop 9/9 | 0/9 |
| | 2,048 | math | 9 | 93.0 / 137.5 | 0.48 | 0.5 | 220 / 324 | 2.36 | stop 9/9 | 0/9 |
| | 2,048 | reasoning | 9 | 87.5 / 122.5 | 0.46 | 0.5 | 206 / 288 | 2.36 | stop 9/9 | 0/9 |

- **0/27 at 2.36 tokens per second.** Every answer is prose without a reasoning field: 395 to 4,826 characters and 112 to 1,208 tokens, 47 to 519 s per request. `coding-json-read` takes 1,208 tokens and about 518 s on every repeat.
- **13,669 MiB of GPU memory with 20 of 81 layers**, 36.6 GiB resident and 49.0 GiB peak system RAM.

##### Model: `deepseek-r1-70b` (DeepSeek-R1-Distill-Llama-70B Q4_K_M, 42.5 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 81 layers on GPU (confirmed in the backend log), 16 CPU threads, harness-managed server.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 14:26](model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 175.3 / 181.2 | 1.21 | 152.0 | 467 / 481 | 2.66 | stop 9/9 | 3/9 |
| | 2,048 | math | 9 | 91.3 / 103.8 | 1.15 | 32.5 | 244 / 277 | 2.67 | stop 9/9 | 0/9 |
| | 2,048 | reasoning | 9 | 180.7 / 207.6 | 1.18 | 112.4 | 481 / 551 | 2.66 | stop 9/9 | 3/9 |

- **6/27 at 2.67 tokens per second, reasoning on every request.** Answers take 242 to 551 tokens and 90 to 208 s; visible text starts after a median of 32.5 s on math and 112 to 152 s on reasoning and coding. Only `coding-json-read` and `reasoning-order` pass, with 9- and 3-character answers; the other seven tasks return 78 to 651 characters after the reasoning.
- **61 of 81 layers on the CPU** hold decode at 2.67 tokens per second, the rate of the three Llama 70B models at this split, while the GPU holds only 12,299 MiB.

##### Model: `llama3-70b` (Meta-Llama-3-70B-Instruct Q4_K_M, 42.5 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 81 layers on GPU (confirmed in the backend log), 16 CPU threads, harness-managed server.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 13:07](model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 2.4 / 37.9 | 0.41 | 0.4 | 6 / 101 | 2.65 | stop 9/9 | 6/9 |
| | 2,048 | math | 9 | 0.8 / 15.7 | 0.40 | 0.4 | 2 / 42 | 2.62 | stop 9/9 | 6/9 |
| | 2,048 | reasoning | 9 | 1.1 / 34.6 | 0.39 | 0.4 | 3 / 93 | 2.68 | stop 9/9 | 3/9 |

- **15/27 with the same four failing tasks as Llama 3.3** at 2.66 tokens per second. Passing answers take 0.7 to 2.4 s; the text on `coding-boundary`, `math-algebra` and `reasoning-navigation` (101 to 349 characters) takes 16 to 38 s.

##### Model: `llama31-70b` (Meta-Llama-3.1-70B-Instruct Q4_K_M, 42.5 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 81 layers on GPU (confirmed in the backend log), 16 CPU threads, harness-managed server.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 12:23](model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 8.3 / 10.2 | 0.76 | 0.8 | 22 / 27 | 2.66 | stop 9/9 | 0/9 |
| | 2,048 | math | 9 | 9.0 / 12.0 | 0.76 | 0.8 | 24 / 32 | 2.67 | stop 9/9 | 0/9 |
| | 2,048 | reasoning | 9 | 12.7 / 15.4 | 0.76 | 0.8 | 34 / 41 | 2.67 | stop 9/9 | 0/9 |

- **0/27: every answer is a sentence.** Outputs are 22 to 41 tokens and 53 to 115 characters on every task, where the suite expects a bare `A`, `703` or `[2, 2]`, so the exact or JSON-equality check fails each one. Whether the sentences contain the right values is not known, because outputs are not saved.
- **The prompt is 103 to 127 tokens against 47 to 71 for Llama 3.3** on the same harness and the same tasks, so this GGUF's chat template inserts more system text than the 3.3 template; the model then answers conversationally.

##### Model: `llama33-70b` (Llama-3.3-70B-Instruct Q4_K_M, 42.5 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 81 layers on GPU (confirmed in the backend log), 16 CPU threads, harness-managed server.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 11:36](model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 2.3 / 2.7 | 0.40 | 0.4 | 6 / 7 | 2.62 | stop 9/9 | 6/9 |
| | 2,048 | math | 9 | 0.8 / 28.0 | 0.39 | 0.4 | 2 / 75 | 2.65 | stop 9/9 | 6/9 |
| | 2,048 | reasoning | 9 | 1.1 / 43.8 | 0.40 | 0.4 | 3 / 117 | 2.66 | stop 9/9 | 3/9 |

- **15/27 at 2.65 tokens per second.** Passing answers are 2 to 6 tokens and take 0.8 to 2.3 s. Four tasks fail on every repeat: `coding-boundary`, `math-algebra`, `reasoning-logic` and `reasoning-navigation`; `math-algebra` and `reasoning-navigation` return 176 to 273 characters of text over 28 to 44 s.
- **61 of 81 layers on the CPU** hold decode at 2.65 tokens per second, below every Q8_0 model of 27B to 35B measured on Ollama (2.83 to 32 tokens per second), while the GPU holds only 12,220 MiB.

##### Model: `kimi-linear-48b` (Kimi-Linear-48B-A3B-Instruct Q6_K, 40.5 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 13 of 28 layers on GPU (confirmed in the backend log; the placement policy stopped at 13 because a layer of this model is about 1.35 GiB), 16 CPU threads, harness-managed server.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 11:13](model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 0.1 / 0.2 | 0.10 | 0.1 | 2 / 6 | 17.04 | stop 9/9 | 9/9 |
| | 2,048 | math | 9 | 0.1 / 0.2 | 0.09 | 0.1 | 2 / 2 | 17.25 | stop 9/9 | 9/9 |
| | 2,048 | reasoning | 9 | 0.2 / 0.3 | 0.10 | 0.1 | 3 / 7 | 16.16 | stop 9/9 | 6/9 |

- **The fastest answers of the matrix**: 2 to 3 output tokens per answer and 0.1 to 0.2 s per request, with no reasoning. The 16.6 tokens per second figure rests on 2 to 7 tokens per answer and is not a decode-rate measurement.
- **Quality 24/27**, only `reasoning-logic` failing: a 3-character answer where the check expects `no`.
- **19,687 MiB of GPU memory with 13 of 28 layers**, the most of any published Ollama run (KoboldCpp reached 19,959 MiB with the same model), because a layer of this 48B model is about 1.35 GiB.

##### Model: `laguna-xs21` (Laguna-XS-2.1 Q8_0, 35.6 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 41 layers on GPU (confirmed in the backend log), 16 CPU threads, harness-managed server.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 10:27](model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 10.2 / 12.7 | 1.17 | 10.1 | 327 / 406 | 32.21 | stop 9/9 | 9/9 |
| | 2,048 | math | 9 | 28.5 / 54.8 | 0.44 | 28.5 | 892 / 1666 | 31.29 | stop 9/9 | 3/9 |
| | 2,048 | reasoning | 9 | 14.5 / 16.9 | 1.16 | 11.8 | 464 / 531 | 32.04 | stop 9/9 | 3/9 |

- **32 tokens per second with reasoning**: 327 to 892 output tokens per answer by category median. Math answers run longest, one to 1,666 tokens and 55 s.
- **Quality 15/27**: every coding task passes. `math-arithmetic`, `math-probability` and all reasoning tasks but `reasoning-order` fail with 305 to 932 characters of output, text after the reasoning rather than the bare answer.

##### Model: `qwen35-35b-moe` (Qwen3.5-35B-A3B Q8_0, 37.8 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 42 layers on GPU (confirmed in the backend log), 16 CPU threads, harness-managed server.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 09:45](model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 13.6 / 68.3 | 0.12 | 12.9 | 410 / 2048 | 30.06 | stop 6/9, length 3/9 | 6/9 |
| | 2,048 | math | 9 | 10.4 / 13.3 | 0.12 | 10.4 | 311 / 397 | 29.86 | stop 9/9 | 9/9 |
| | 2,048 | reasoning | 9 | 10.0 / 16.3 | 0.12 | 10.0 | 300 / 481 | 29.95 | stop 9/9 | 6/9 |

- **30 tokens per second with reasoning**: 300 to 410 output tokens per answer by category median and 10 to 14 s per answer, the same rate as Nemotron 3 Nano 30B, another mixture-of-experts model with about 3B active parameters.
- **Quality 21/27.** `coding-json-read` ran to the 2,048 cap on all three repeats with an empty visible answer, the reasoning having used the whole budget, and `reasoning-navigation` fails on every repeat.

##### Model: `mistral-small31` (Mistral-Small-3.1-24B-Instruct-2503 bf16, 47.2 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 16 of 41 layers on GPU (confirmed in the backend log; the placement policy stopped at 16 because a bf16 layer of this model is about 1.1 GiB), 16 CPU threads, harness-managed server.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 08:34](model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 2.4 / 3.5 | 0.36 | 0.4 | 7 / 10 | 2.87 | stop 9/9 | 0/9 |
| | 2,048 | math | 9 | 5.9 / 42.7 | 0.37 | 0.4 | 17 / 124 | 2.90 | stop 9/9 | 3/9 |
| | 2,048 | reasoning | 9 | 1.0 / 44.4 | 0.37 | 0.4 | 3 / 129 | 2.89 | stop 9/9 | 3/9 |

- **Quality 6/27**: only `math-probability` and `reasoning-order` pass. Answers are short (3 to 17 tokens by category median) and wrong rather than verbose: `coding-trace` returns a single character where `10` is expected.
- **2.89 tokens per second at bf16** with 16 of 41 layers on GPU. 21 of 27 requests finish in 0.7 to 6 s because the answers are short; the longest answers run to 124 to 129 tokens and 43 to 44 s.
- **19,236 MiB of GPU memory for 16 layers**, each about 1.1 GiB, which is why the placement policy stopped short of the usual 20.

##### Model: `phi4-reasoning-plus` (Phi-4-reasoning-plus bf16, 29.3 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 41 layers on GPU (confirmed in the backend log), 16 CPU threads, harness-managed server.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 01:40](model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 394.1 / 396.9 | 0.40 | 0.4 | 2048 / 2048 | 5.20 | length 9/9 | 0/9 |
| | 2,048 | math | 9 | 392.1 / 394.3 | 0.39 | 0.4 | 2048 / 2048 | 5.22 | length 9/9 | 0/9 |
| | 2,048 | reasoning | 9 | 393.7 / 397.9 | 0.42 | 0.4 | 2048 / 2048 | 5.20 | length 9/9 | 0/9 |

- **Every request hit the 2,048-token cap** (finish reason `length` on 27 of 27) after about 394 s at 5.20 tokens per second, so quality is 0/27: no answer ever arrived.
- **The reasoning is not separated.** No reasoning field is reported and the content is 6,800 to 11,000 characters per request, so the thinking comes back inline and counts against the cap.
- **The prompt is 250 to 274 tokens against 26 to 50 on KoboldCpp** for the same tasks. The likely source is the default system prompt in the model's chat template, which Ollama and LM Studio apply and KoboldCpp's own prompt builder omits.

##### Model: `nemotron-super-49b` (Llama-3.3-Nemotron-Super-49B-v1.5 Q5_K_M, 35.4 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 81 layers on GPU (confirmed in the backend log), 16 CPU threads, harness-managed server.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-09 18:48](model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 131.2 / 216.5 | 1.36 | 130.5 | 404 / 660 | 3.07 | stop 9/9 | 6/9 |
| | 2,048 | math | 9 | 259.8 / 316.6 | 1.36 | 210.3 | 797 / 964 | 3.07 | stop 9/9 | 0/9 |
| | 2,048 | reasoning | 9 | 158.0 / 160.4 | 1.35 | 123.1 | 481 / 492 | 3.05 | stop 9/9 | 6/9 |

- **Reasons at length on every request**: 404 to 797 output tokens per answer by category median at 3.07 tokens per second, so an answer takes about two to five minutes (109 to 317 s) and the math category a median of 260 s.
- **Quality 12/27.** All three math tasks, `coding-boundary` and `reasoning-navigation` fail on every repeat. Four of those five tasks return 281 to 760 characters, so what the exact check rejects is the text after the reasoning; `math-algebra` returns 7 characters and still fails.
- **Only 8,678 MiB of GPU memory in use** with 20 of 81 layers placed; the 61 CPU-side layers hold decode at about 3 tokens per second while GPU utilization still reads 100 %.

##### Model: `gemma4-31b` (gemma-4-31B-it Q8_0, 32.6 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 61 layers on GPU (confirmed in the backend log), 16 CPU threads, harness-managed server. This is a rerun: in the [15:43 campaign](model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/README.md) the warmup request timed out while the model was still loading, which marked the job failed although its 27 measured requests succeeded. That harness defect was fixed before this run.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-09 18:02](model-offloading/campaign-20261109T180247Z-c38f462b-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 53.9 / 60.2 | 1.62 | 53.3 | 178 / 198 | 3.30 | stop 9/9 | 9/9 |
| | 2,048 | math | 9 | 39.8 / 88.1 | 1.62 | 39.5 | 131 / 291 | 3.29 | stop 9/9 | 9/9 |
| | 2,048 | reasoning | 9 | 48.2 / 55.9 | 1.62 | 47.9 | 159 / 184 | 3.29 | stop 9/9 | 6/9 |

- **Reasons before answering**: 131 to 178 output tokens per answer at 3.30 tokens per second, so a short answer takes 40 to 54 s.
- **Quality 24/27**, with `reasoning-logic` failing on every repeat.
- **The rerun reproduces the flagged run**: every latency, throughput and quality figure is within 0.1 of the failed-warmup job in the earlier campaign.

##### Model: `nemotron-nano-30b` (Nemotron-3-Nano-30B-A3B Q8_0, 33.6 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 53 layers on GPU (confirmed in the backend log), 16 CPU threads, harness-managed server. Mixture-of-experts model: about 3B of its 30B parameters are active per token.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-09 17:49](model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 2.5 / 6.2 | 0.11 | 2.4 | 73 / 187 | 29.97 | stop 9/9 | 9/9 |
| | 2,048 | math | 9 | 2.1 / 2.3 | 0.11 | 2.0 | 62 / 66 | 29.63 | stop 9/9 | 9/9 |
| | 2,048 | reasoning | 9 | 3.1 / 3.3 | 0.11 | 3.0 | 92 / 97 | 29.89 | stop 9/9 | 6/9 |

- **About 30 output tokens per second with most of the model in RAM**, eight to nine times the dense models of similar size on the same split. Answers arrive in 2 to 3 s including a short reasoning step.
- **Quality 24/27**, the same single failing task as Qwen 3.8 27B and Gemma 4 31B (`reasoning-logic`).
- **First run on the fixed request timeout.** The 31.3 GiB model loaded on the first request without the warmup failure seen with Gemma 4 31B.

##### Model: `gemma3-27b` (gemma-3-27b-it Q8_0, 28.7 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 63 layers on GPU (confirmed in the backend log), 16 CPU threads, harness-managed server.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-09 17:14](model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 1.4 / 2.3 | 0.61 | 0.6 | 4 / 7 | 2.83 | stop 9/9 | 9/9 |
| | 2,048 | math | 9 | 1.2 / 38.6 | 0.63 | 0.6 | 3 / 136 | 2.55 | stop 9/9 | 6/9 |
| | 2,048 | reasoning | 9 | 3.9 / 10.6 | 0.61 | 0.6 | 13 / 37 | 3.33 | stop 9/9 | 3/9 |

- **Answers in one to four seconds.** The model does not reason before answering: a typical answer is 3 to 13 tokens, so wall time is mostly the 0.6 s to the first token. One math task occasionally runs to 136 tokens and 39 s, which sets the p95.
- **Token rate is not comparable with the reasoning models.** With answers this short the rate is dominated by time to first token; read wall time instead.
- **Quality 18/27.** Three tasks fail on every repeat: `math-arithmetic`, `reasoning-logic` and `reasoning-navigation`.

##### Model: `qwen38-27b` (Qwen3.8-27B Q8_0, 29.0 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 66 layers on GPU (confirmed in the backend log), 16 CPU threads, harness-managed server.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-09 14:52](model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 18.7 / 22.5 | 0.41 | 18.4 | 67 / 80 | 3.58 | stop 9/9 | 9/9 |
| | 2,048 | math | 9 | 16.0 / 22.5 | 0.42 | 15.8 | 57 / 80 | 3.55 | stop 9/9 | 9/9 |
| | 2,048 | reasoning | 9 | 16.8 / 26.9 | 0.42 | 16.6 | 60 / 96 | 3.56 | stop 9/9 | 6/9 |

- **Same token rate as DeepSeek-R1-32B, a fifth of the wait.** About 3.56 output tokens per second, but answers take 57 to 67 tokens instead of 243 to 413, so a short answer arrives in 16 to 19 s.
- **Quality 24/27.** The one failing task, `reasoning-logic`, fails on all three repeats.

##### Model: `deepseek-r1-32b` (DeepSeek-R1-Distill-Qwen-32B Q8_0, 34.8 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 65 layers on GPU, 16 CPU threads. The 2026-11-08 runs used a hand-started private server; the 2026-11-09 run used a harness-managed one.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-09 11:12](model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 119.7 / 134.7 | 0.92 | 107.8 | 413 / 457 | 3.44 | stop 9/9 | 3/9 |
| | 2,048 | math | 9 | 70.4 / 82.7 | 0.90 | 25.8 | 243 / 285 | 3.44 | stop 9/9 | 0/9 |
| | 2,048 | reasoning | 9 | 88.2 / 112.5 | 0.92 | 83.3 | 304 / 388 | 3.45 | stop 9/9 | 0/9 |
| [2026-11-08 14:06](model-offloading/campaign-20261108T140651Z-a0b0cfdf-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 119.8 / 132.7 | 0.92 | 107.9 | 413 / 457 | 3.44 | stop 9/9 | 3/9 |
| | 2,048 | math | 9 | 70.3 / 82.5 | 0.90 | 25.7 | 243 / 285 | 3.46 | stop 9/9 | 0/9 |
| | 2,048 | reasoning | 9 | 88.1 / 112.5 | 0.92 | 83.2 | 304 / 388 | 3.45 | stop 9/9 | 0/9 |
| [2026-11-08 03:57](model-offloading/campaign-20261108T035738Z-332b0246-offload-model-offloading-1/README.md) | 256 | coding | 9 | 73.9 / 73.9 | 0.90 | – | 256 / 256 | 3.47 | length 9/9 | 0/9 |
| | 256 | math | 9 | 70.1 / 73.8 | 0.89 | 25.6 | 243 / 256 | 3.47 | stop 6/9, length 3/9 | 0/9 |
| | 256 | reasoning | 9 | 75.4 / 76.5 | 0.92 | 30.2 (3 of 9) | 256 / 256 | 3.39 | length 9/9 | 0/9 |

| Run | Peak system RAM | Backend RSS | Peak GPU memory | GPU utilization | GPU power | GPU temperature | Swap used (in/out) |
|---|---:|---:|---:|---:|---:|---:|---|
| 2,048 cap, 2026-11-09 | 37.4 GiB | 25.0 GiB | 11.8 GiB | 95 % | 43.5 W | 47 °C | 0.8 GiB (0 / 0) |
| 2,048 cap, 2026-11-08 | 34.9 GiB | 25.0 GiB | 11.8 GiB | 94 % | 47.1 W | 47 °C | 1.0 GiB (0 / 0) |
| 256 cap, 2026-11-08 | 34.1 GiB | 24.6 GiB | 11.8 GiB | 100 % | 39.5 W | 47 °C | 1.3 GiB (0 / 0) |

- **Throughput is stable and cap-independent**: about 3.45 output tokens per second in both runs. Cold model load added 22.9 s to the first warmup.
- **The 256 cap truncates most answers.** 21 of 27 requests ended with `length` and 15 never produced visible text, their budget spent inside the model's `<think>` block. The six math requests that finished naturally still failed the exact checks.
- **At 2,048 the model stops on its own** after 243 to 460 tokens. "First visible" (time until non-reasoning text) is the user-facing latency: 26 s for math, 108 s for coding.
- **Quality 3/27 is an instruction-following score, not correctness.** A live reproduction of the arithmetic task returned the right answer as `\boxed{3973}` inside a LaTeX walkthrough, which fails the suite's `exact` check against `3973`. The suite's own `quality_scope` says it is not a reasoning benchmark.
- **The result reproduces.** The 2026-11-09 run used a harness-managed Ollama server instead of a hand-started one and landed within 1 % of the 2026-11-08 run on every latency and throughput figure, with the same three quality passes.
- An [earlier attempt](model-offloading/campaign-20261108T035331Z-833eafe8-offload-model-offloading-1/README.md) on 2026-11-08 03:53 failed with 36 connection-refused requests because the private Ollama process was ended by hand. It is operator error and carries no measurement.

#### Harness: KoboldCpp 1.124.2

Pinned prebuilt CUDA binary, started by the harness on loopback with `--usecublas --gpulayers 20 --threads 16`, OpenAI-compatible chat endpoint.

##### Model: `gemma4-26b-moe` (gemma-4-26B-A4B-it bf16, 50.5 GB GGUF in two parts, SHA256-locked)

Hardware configuration `raider-windows`, 11 of 31 layers on GPU (confirmed in the backend log; the placement policy stopped at 11 because a bf16 layer of this model is about 1.5 GiB), 16 CPU threads. The consumer Ollama tray app was running idle during this campaign, with no model loaded.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-11 11:02](model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 0.6 / 0.6 | 0.58 | 0.6 | 3 / 6 | 5.22 | stop 9/9 | 9/9 |
| | 2,048 | math | 9 | 0.6 / 0.6 | 0.59 | 0.6 | 2 / 4 | 3.38 | stop 9/9 | 9/9 |
| | 2,048 | reasoning | 9 | 0.6 / 1.0 | 0.57 | 0.6 | 2 / 12 | 3.53 | stop 9/9 | 3/9 |

- **21/27 in 0.6 s per answer, without reasoning.** Answers are 2 to 12 tokens. Every coding and math check passes; `reasoning-logic` and `reasoning-navigation` fail on every repeat, the same two tasks that fail for Gemma 4 31B on this harness. 3.53 tokens per second is the first-output floor of KoboldCpp divided into 2-token answers, not a decode rate.
- **19,807 MiB of GPU memory with 11 of 31 layers**, 32.6 GiB resident and 45.0 GiB peak system RAM.

##### Model: `kimi-dev-72b` (Kimi-Dev-72B Q4_K_M, 47.4 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 81 layers on GPU (confirmed in the backend log), 16 CPU threads.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 19:41](model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 153.3 / 168.3 | 0.65 | 0.6 | 361 / 397 | 2.36 | stop 9/9 | 0/9 |
| | 2,048 | math | 9 | 116.8 / 175.6 | 0.65 | 0.6 | 276 / 410 | 2.36 | stop 9/9 | 0/9 |
| | 2,048 | reasoning | 9 | 87.0 / 272.8 | 0.64 | 0.6 | 206 / 641 | 2.36 | stop 9/9 | 0/9 |

- **0/27 at 2.36 tokens per second**, the same rate as Ollama. Answers are 368 to 2,295 characters and 106 to 641 tokens, 45 to 273 s per request.

##### Model: `deepseek-r1-70b` (DeepSeek-R1-Distill-Llama-70B Q4_K_M, 42.5 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 81 layers on GPU (confirmed in the backend log), 16 CPU threads.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 14:26](model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 183.6 / 234.1 | 1.37 | 173.7 | 483 / 614 | 2.63 | stop 9/9 | 3/9 |
| | 2,048 | math | 9 | 92.4 / 131.3 | 1.37 | 36.1 | 244 / 346 | 2.64 | stop 9/9 | 0/9 |
| | 2,048 | reasoning | 9 | 180.3 / 209.8 | 1.37 | 142.5 | 474 / 551 | 2.63 | stop 9/9 | 0/9 |

- **3/27 at 2.63 tokens per second**, reasoning on every request here too. Only `coding-trace` passes, with a 4-character answer; `coding-json-read` and `reasoning-order`, which pass on the other two harnesses, return 91 and 24 characters. Answers take 242 to 614 tokens and 92 to 234 s.

##### Model: `llama3-70b` (Meta-Llama-3-70B-Instruct Q4_K_M, 42.5 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 81 layers on GPU (confirmed in the backend log), 16 CPU threads.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 13:07](model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 2.5 / 38.5 | 0.61 | 0.6 | 6 / 101 | 2.41 | stop 9/9 | 6/9 |
| | 2,048 | math | 9 | 1.0 / 16.0 | 0.61 | 0.6 | 2 / 42 | 2.05 | stop 9/9 | 6/9 |
| | 2,048 | reasoning | 9 | 1.3 / 35.2 | 0.61 | 0.6 | 3 / 93 | 2.23 | stop 9/9 | 3/9 |

- **Identical output lengths to Ollama on every task** (349, 7, 2, 101, 3, 1, 3, 207 and 1 characters), and the output hashes match on all nine tasks, so the two harnesses produced the same answers; 2.23 tokens per second.

##### Model: `llama31-70b` (Meta-Llama-3.1-70B-Instruct Q4_K_M, 42.5 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 81 layers on GPU (confirmed in the backend log), 16 CPU threads.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 12:23](model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 2.5 / 45.2 | 0.61 | 0.6 | 6 / 119 | 2.43 | stop 9/9 | 6/9 |
| | 2,048 | math | 9 | 3.2 / 14.2 | 0.61 | 0.6 | 8 / 37 | 2.49 | stop 9/9 | 3/9 |
| | 2,048 | reasoning | 9 | 1.4 / 47.0 | 0.61 | 0.6 | 3 / 124 | 2.21 | stop 9/9 | 3/9 |

- **12/27 with KoboldCpp's own prompt** (22 to 46 prompt tokens, no template system text): `coding-json-read`, `coding-trace`, `math-probability` and `reasoning-order` pass with 1- to 7-character answers in 1.0 to 2.5 s. Decode 2.43 tokens per second.

##### Model: `llama33-70b` (Llama-3.3-70B-Instruct Q4_K_M, 42.5 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 81 layers on GPU (confirmed in the backend log), 16 CPU threads.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 11:36](model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 2.5 / 41.0 | 0.61 | 0.6 | 6 / 108 | 2.38 | stop 9/9 | 6/9 |
| | 2,048 | math | 9 | 1.0 / 33.4 | 0.62 | 0.6 | 2 / 88 | 2.05 | stop 9/9 | 6/9 |
| | 2,048 | reasoning | 9 | 1.4 / 57.1 | 0.61 | 0.6 | 3 / 151 | 2.22 | stop 9/9 | 3/9 |

- **Same 15/27 with the same four failing tasks** at 2.22 tokens per second. The failing answers are longer here (`coding-boundary` 370 characters against 9 on Ollama), which lifts the p95 wall time to 33 to 57 s.

##### Model: `kimi-linear-48b` (Kimi-Linear-48B-A3B-Instruct Q6_K, 40.5 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 13 of 28 layers on GPU (confirmed in the backend log), 16 CPU threads.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 11:13](model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 0.6 / 0.6 | 0.58 | 0.6 | 2 / 6 | 3.52 | stop 9/9 | 9/9 |
| | 2,048 | math | 9 | 0.6 / 0.6 | 0.58 | 0.6 | 2 / 2 | 3.48 | stop 9/9 | 9/9 |
| | 2,048 | reasoning | 9 | 0.6 / 0.6 | 0.57 | 0.6 | 3 / 7 | 5.24 | stop 9/9 | 6/9 |

- **Same 24/27 and the same answer lengths on every task.** Each request takes 0.6 s, KoboldCpp's first-output floor seen on every short-answer model here (0.57 to 0.62 s); 3.5 tokens per second is that floor divided into 2-token answers, not a decode rate.

##### Model: `laguna-xs21` (Laguna-XS-2.1 Q8_0, 35.6 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 41 layers on GPU (confirmed in the backend log), 16 CPU threads.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 10:27](model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 0.6 / 4.0 | 0.58 | 0.6 | 6 / 115 | 10.27 | stop 9/9 | 3/9 |
| | 2,048 | math | 9 | 4.8 / 6.6 | 0.58 | 0.6 | 136 / 189 | 28.55 | stop 9/9 | 0/9 |
| | 2,048 | reasoning | 9 | 1.4 / 3.2 | 0.58 | 0.6 | 35 / 91 | 25.62 | stop 9/9 | 0/9 |

- **3/27 without reasoning**: no reasoning text is reported, answers are 6 to 136 tokens by category median, and only `coding-json-read` passes. Six of the eight failing tasks return 109 to 461 characters of text.
- **GPU utilization peaked at 24 %** and every request finished within 6.6 s.

##### Model: `qwen35-35b-moe` (Qwen3.5-35B-A3B Q8_0, 37.8 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 42 layers on GPU (confirmed in the backend log), 16 CPU threads.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 09:45](model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 0.6 / 83.8 | 0.58 | 0.6 | 7 / 2048 | 12.04 | stop 6/9, length 3/9 | 6/9 |
| | 2,048 | math | 9 | 0.7 / 0.8 | 0.58 | 0.6 | 6 / 8 | 9.42 | stop 9/9 | 9/9 |
| | 2,048 | reasoning | 9 | 0.7 / 0.9 | 0.58 | 0.6 | 6 / 16 | 9.57 | stop 9/9 | 3/9 |

- **Answers in 0.6 to 0.7 s at 6 to 7 output tokens by category median**, 18/27: `reasoning-logic` fails here in addition to the two tasks that fail on Ollama. The token rate is not meaningful at this answer length.
- **`coding-json-read` again ran to the cap with an empty visible answer** on all three repeats, which is what drags the coding p95 to 84 s.

##### Model: `mistral-small31` (Mistral-Small-3.1-24B-Instruct-2503 bf16, 47.2 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 16 of 41 layers on GPU (confirmed in the backend log), 16 CPU threads.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 08:34](model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 9.2 / 34.2 | 0.58 | 0.6 | 26 / 98 | 2.81 | stop 9/9 | 0/9 |
| | 2,048 | math | 9 | 6.1 / 43.2 | 0.58 | 0.6 | 17 / 124 | 2.79 | stop 9/9 | 3/9 |
| | 2,048 | reasoning | 9 | 1.3 / 43.9 | 0.58 | 0.6 | 3 / 126 | 2.38 | stop 9/9 | 3/9 |

- **Same 6/27 and the same two passing tasks** at 2.78 tokens per second.
- **KoboldCpp's prompt is 17 to 41 tokens against 175 to 199 on the other two harnesses** and the score does not move, so the chat template's system text is not what fails these tasks.
- **Peak GPU power 83.8 W at 100 % utilization**, the highest of any published run; the others peak at 34 to 63 W.

##### Model: `phi4-reasoning-plus` (Phi-4-reasoning-plus bf16, 29.3 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 41 layers on GPU (confirmed in the backend log), 16 CPU threads.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 01:40](model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 0.6 / 2.9 | 0.58 | 0.6 | 2 / 14 | 3.36 | stop 9/9 | 6/9 |
| | 2,048 | math | 9 | 0.6 / 1.2 | 0.58 | 0.6 | 2 / 5 | 3.35 | stop 9/9 | 6/9 |
| | 2,048 | reasoning | 9 | 392.5 / 392.6 | 0.58 | 0.6 | 2048 / 2048 | 5.22 | length 6/9, stop 3/9 | 3/9 |

- **Coding and math answered in a median of 2 tokens (at most 14)** in 0.6 s, 15/27 across the suite: without the template's system prompt the model does not reason. `coding-json-read` and `math-algebra` fail on every repeat.
- **The reasoning tasks still run away**: `reasoning-logic` and `reasoning-navigation` hit the cap on all six repeats (7,200 to 8,300 characters), while `reasoning-order` answers in one character and passes.

##### Model: `nemotron-super-49b` (Llama-3.3-Nemotron-Super-49B-v1.5 Q5_K_M, 35.4 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 81 layers on GPU (confirmed in the backend log), 16 CPU threads.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-09 18:48](model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 172.8 / 184.9 | 1.24 | 138.2 | 510 / 556 | 2.96 | stop 9/9 | 6/9 |
| | 2,048 | math | 9 | 265.3 / 419.8 | 1.24 | 247.1 | 800 / 1260 | 3.02 | stop 9/9 | 3/9 |
| | 2,048 | reasoning | 9 | 175.9 / 193.7 | 1.22 | 134.2 | 533 / 586 | 3.03 | stop 9/9 | 6/9 |

- **Reasons on KoboldCpp too**, unlike Gemma 4 31B and Nemotron 3 Nano 30B: 510 to 800 tokens per answer at 3.02 tokens per second. The longest math answer ran to 1,260 tokens and 420 s.
- **Best quality of the three at 15/27**: `math-arithmetic` passes here with 5-character answers where Ollama and LM Studio return 557 to 574 characters. The other four failing tasks match Ollama.

##### Model: `nemotron-nano-30b` (Nemotron-3-Nano-30B-A3B Q8_0, 33.6 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 53 layers on GPU (confirmed in the backend log), 16 CPU threads.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-09 17:49](model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 0.6 / 7.1 | 0.58 | 0.6 | 2 / 196 | 3.53 | stop 9/9 | 3/9 |
| | 2,048 | math | 9 | 1.1 / 2.3 | 0.58 | 0.6 | 25 / 45 | 19.73 | stop 9/9 | 0/9 |
| | 2,048 | reasoning | 9 | 2.1 / 3.6 | 0.58 | 0.6 | 53 / 88 | 25.65 | stop 9/9 | 0/9 |

- **Quality collapses to 3/27 on the same weights.** No reasoning is reported separately, and math and reasoning answers are 25 to 53 tokens of visible text where the checks expect a bare answer. KoboldCpp counted 7 fewer prompt tokens than the other two harnesses, so its own chat adapter is the likely cause; outputs are not saved, so this was not confirmed by reading them.
- **Token rate is lower on paper** (3.5 to 25.7 tokens per second) because most answers are too short to measure a rate.

##### Model: `gemma3-27b` (gemma-3-27b-it Q8_0, 28.7 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 63 layers on GPU (confirmed in the backend log), 16 CPU threads.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-09 17:14](model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 1.3 / 2.2 | 0.57 | 0.6 | 4 / 7 | 3.10 | stop 9/9 | 9/9 |
| | 2,048 | math | 9 | 1.1 / 53.9 | 0.57 | 0.6 | 3 / 194 | 2.90 | stop 9/9 | 6/9 |
| | 2,048 | reasoning | 9 | 3.8 / 10.5 | 0.58 | 0.6 | 13 / 37 | 3.39 | stop 9/9 | 3/9 |

- **Same behavior as Ollama**: same prompt token counts, same answer lengths, same three failing tasks, wall times within 0.1 s.
- **Lower GPU utilization peak** (49 % against 86 %) with the same GPU memory. The cause is not established; with answers this short the one-second sampler sees little sustained load.

##### Model: `gemma4-31b` (gemma-4-31B-it Q8_0, 32.6 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 61 layers on GPU (confirmed in the backend log), 16 CPU threads.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-09 15:43](model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 1.1 / 2.0 | 0.59 | 0.6 | 3 / 6 | 2.68 | stop 9/9 | 9/9 |
| | 2,048 | math | 9 | 0.8 / 1.4 | 0.58 | 0.6 | 2 / 4 | 2.45 | stop 9/9 | 9/9 |
| | 2,048 | reasoning | 9 | 0.8 / 3.8 | 0.58 | 0.6 | 2 / 12 | 2.63 | stop 9/9 | 3/9 |

- **The model answers without reasoning.** No reasoning text is reported and answers are 2 to 3 tokens, so each takes about one second: roughly 50 times faster than on Ollama for the same weights and the same GPU split.
- **One more task fails**: 21/27, with `reasoning-navigation` failing in addition to `reasoning-logic`.
- **Token rate is not meaningful** at this answer length. KoboldCpp counted 3 fewer prompt tokens than the other two harnesses: its chat adapter builds the prompt itself, which is the likely reason reasoning is not triggered.

##### Model: `qwen38-27b` (Qwen3.8-27B Q8_0, 29.0 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, 20 of 66 layers on GPU (confirmed in the backend log), 16 CPU threads.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-09 14:52](model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 25.9 / 31.3 | 0.59 | 25.6 | 91 / 111 | 3.54 | stop 9/9 | 9/9 |
| | 2,048 | math | 9 | 19.7 / 21.3 | 2.12 | 18.8 | 65 / 75 | 3.31 | stop 9/9 | 9/9 |
| | 2,048 | reasoning | 9 | 25.0 / 30.5 | 0.89 | 24.4 | 88 / 107 | 3.51 | stop 9/9 | 6/9 |

- **Same token rate as Ollama, longer answers.** 3.31 to 3.54 output tokens per second, but 65 to 91 tokens per answer against 57 to 67, so each answer takes 4 to 8 s longer.
- **A different prompt reaches the model.** KoboldCpp counted 33 prompt tokens where Ollama and LM Studio counted 76: its chat-completions adapter builds the prompt itself instead of using the template embedded in the GGUF. That is the likely reason for the longer reasoning.

##### Model: `deepseek-r1-32b` (same SHA256-locked GGUF)

Hardware configuration `raider-windows`, 20 of 65 layers on GPU (confirmed in the backend log), 16 CPU threads.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-09 11:12](model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 114.0 / 131.7 | 1.09 | 105.7 | 398 / 460 | 3.49 | stop 9/9 | 6/9 |
| | 2,048 | math | 9 | 72.4 / 81.6 | 1.09 | 28.4 | 252 / 285 | 3.49 | stop 9/9 | 0/9 |
| | 2,048 | reasoning | 9 | 87.0 / 111.1 | 1.09 | 82.4 | 304 / 388 | 3.49 | stop 9/9 | 0/9 |

- **Same speed as Ollama.** 3.49 output tokens per second against 3.44, a 1.5 % difference, with the same 20-layer split and the same GPU memory.
- **Reasoning is reported separately** over the OpenAI-compatible endpoint, and token counts come from backend usage, so first-visible latency and throughput are directly comparable with Ollama.

#### Harness: LM Studio 0.4.28+2

Desktop app with its bundled llama.cpp runtime, model imported by hard link and loaded by the harness through `lms`, OpenAI-compatible chat endpoint. LM Studio takes GPU placement as a ratio; each block states the ratio its run requested.

##### Model: `gemma4-26b-moe` (gemma-4-26B-A4B-it bf16, 50.5 GB GGUF in two parts, SHA256-locked)

Hardware configuration `raider-windows`, GPU offload ratio 0.355 (11 of 31 layers requested; the placed layer count is not in the log). The managed launcher imports only the first part of a split GGUF; the second part was hard-linked beside it by the operator before the campaign. The consumer Ollama tray app was running idle during this campaign, with no model loaded.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-11 11:02](model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 14.6 / 17.2 | 0.46 | 14.2 | 198 / 234 | 13.57 | stop 9/9 | 9/9 |
| | 2,048 | math | 9 | 14.7 / 29.3 | 0.46 | 14.7 | 200 / 398 | 13.59 | stop 9/9 | 9/9 |
| | 2,048 | reasoning | 9 | 13.5 / 16.2 | 0.46 | 13.4 | 183 / 220 | 13.57 | stop 9/9 | 3/9 |

- **21/27 at 13.6 tokens per second, reasoning on every request.** Answers take 103 to 398 tokens and 8 to 29 s. The same two reasoning tasks fail as on KoboldCpp, and every task returns the same number of characters on both harnesses.
- **49.0 GiB resident and 60.9 GiB peak system RAM** on the 63.4 GiB host, the highest of any published run, because LM Studio holds the whole 50.5 GB file in memory; swap in and out stayed at 0.

##### Model: `kimi-dev-72b` (Kimi-Dev-72B Q4_K_M, 47.4 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, GPU offload ratio 0.247 (20 of 81 layers requested; the placed layer count is not in the log). The campaign records this job as failed and the report as incomplete: the warm-up request of `coding-json-read` hit the 900 s request timeout. All 27 measured requests completed and are the rows below.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 19:41](model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 206.0 / 838.3 | 0.57 | 0.6 | 387 / 1542 | 1.88 | stop 9/9 | 0/9 |
| | 2,048 | math | 9 | 128.9 / 190.9 | 0.57 | 0.6 | 243 / 358 | 1.88 | stop 9/9 | 0/9 |
| | 2,048 | reasoning | 9 | 112.5 / 153.1 | 0.58 | 0.6 | 212 / 288 | 1.88 | stop 9/9 | 0/9 |

- **0/27 at 1.88 tokens per second**, a fifth slower than the other two harnesses. `coding-json-read` returns 1,542 tokens (6,607 characters) and takes about 838 s on every measured repeat, about a minute short of the 900 s request timeout that its warm-up request crossed.
- **48.6 GiB resident and 60.1 GiB peak system RAM** on the 63.4 GiB host; swap in and out stayed at 0.

##### Model: `deepseek-r1-70b` (DeepSeek-R1-Distill-Llama-70B Q4_K_M, 42.5 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, GPU offload ratio 0.247 (20 of 81 layers requested; the placed layer count is not in the log).

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 14:26](model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 237.5 / 253.2 | 1.38 | 227.6 | 535 / 570 | 2.25 | stop 9/9 | 3/9 |
| | 2,048 | math | 9 | 114.6 / 165.5 | 1.34 | 42.2 | 260 / 374 | 2.27 | stop 9/9 | 0/9 |
| | 2,048 | reasoning | 9 | 201.9 / 228.9 | 1.35 | 148.8 | 456 / 516 | 2.26 | stop 9/9 | 3/9 |

- **6/27 at 2.26 tokens per second**, the same two passing tasks as Ollama. Answers take 202 to 570 tokens and 89 to 253 s. 43.5 GiB resident and 55.3 GiB peak system RAM.

##### Model: `llama3-70b` (Meta-Llama-3-70B-Instruct Q4_K_M, 42.5 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, GPU offload ratio 0.247 (20 of 81 layers requested; the placed layer count is not in the log).

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 13:07](model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 2.6 / 43.8 | 0.46 | 0.5 | 6 / 100 | 2.27 | stop 9/9 | 6/9 |
| | 2,048 | math | 9 | 0.9 / 18.3 | 0.45 | 0.4 | 2 / 42 | 2.27 | stop 9/9 | 6/9 |
| | 2,048 | reasoning | 9 | 1.3 / 40.7 | 0.46 | 0.5 | 3 / 93 | 2.27 | stop 9/9 | 3/9 |

- **Same 15/27 and the same output lengths on eight of nine tasks** (`coding-boundary` is 358 characters here against 349; the output hashes match on the other eight); 2.27 tokens per second, 41.8 GiB resident, 53.6 GiB peak system RAM.

##### Model: `llama31-70b` (Meta-Llama-3.1-70B-Instruct Q4_K_M, 42.5 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, GPU offload ratio 0.247 (20 of 81 layers requested; the placed layer count is not in the log).

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 12:23](model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 9.7 / 14.1 | 0.89 | 0.9 | 22 / 32 | 2.28 | stop 9/9 | 0/9 |
| | 2,048 | math | 9 | 10.5 / 14.0 | 0.89 | 0.9 | 24 / 32 | 2.28 | stop 9/9 | 0/9 |
| | 2,048 | reasoning | 9 | 13.6 / 18.0 | 0.89 | 0.9 | 31 / 41 | 2.28 | stop 9/9 | 0/9 |

- **0/27 for the same reason as Ollama**: 103 to 127 prompt tokens, 20 to 41 output tokens per answer, 9 to 18 s per request. 41.7 GiB resident, 53.5 GiB peak system RAM.

##### Model: `llama33-70b` (Llama-3.3-70B-Instruct Q4_K_M, 42.5 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, GPU offload ratio 0.247 (20 of 81 layers requested; the placed layer count is not in the log).

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 11:36](model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 2.7 / 40.4 | 0.46 | 0.5 | 6 / 92 | 2.26 | stop 9/9 | 6/9 |
| | 2,048 | math | 9 | 0.9 / 23.2 | 0.45 | 0.5 | 2 / 53 | 2.26 | stop 9/9 | 6/9 |
| | 2,048 | reasoning | 9 | 1.3 / 39.9 | 0.47 | 0.5 | 3 / 91 | 2.26 | stop 9/9 | 3/9 |

- **Same 15/27 at 2.26 tokens per second**, 41.9 GiB resident and 53.7 GiB peak system RAM.

##### Model: `kimi-linear-48b` (Kimi-Linear-48B-A3B-Instruct Q6_K, 40.5 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, GPU offload ratio 0.464 (13 of 28 layers requested; the placed layer count is not in the log).

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 11:13](model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 0.1 / 0.3 | 0.09 | 0.1 | 2 / 6 | 16.45 | stop 9/9 | 9/9 |
| | 2,048 | math | 9 | 0.1 / 0.2 | 0.09 | 0.1 | 2 / 2 | 15.04 | stop 9/9 | 9/9 |
| | 2,048 | reasoning | 9 | 0.3 / 0.8 | 0.09 | 0.1 | 7 / 23 | 20.60 | stop 9/9 | 6/9 |

- **Same 24/27 in 0.1 to 0.3 s per request.** `reasoning-logic` is answered with 79 characters here against 3 on the other two harnesses and still fails. 39.7 GiB resident, 51.5 GiB peak system RAM.

##### Model: `laguna-xs21` (Laguna-XS-2.1 Q8_0, 35.6 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, GPU offload ratio 0.488 (20 of 41 layers requested; the placed layer count is not in the log).

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 10:27](model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 11.7 / 14.7 | 0.14 | 11.5 | 323 / 402 | 27.52 | stop 9/9 | 9/9 |
| | 2,048 | math | 9 | 35.0 / 50.5 | 0.15 | 34.7 | 936 / 1345 | 26.68 | stop 9/9 | 3/9 |
| | 2,048 | reasoning | 9 | 15.6 / 21.0 | 0.15 | 15.5 | 429 / 572 | 27.53 | stop 9/9 | 3/9 |

- **Same 15/27 as Ollama but not the same tasks**: `math-arithmetic` passes here and `math-algebra` on Ollama. 27 output tokens per second against 32, with 36.2 GiB resident against 19.5 GiB.

##### Model: `qwen35-35b-moe` (Qwen3.5-35B-A3B Q8_0, 37.8 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, GPU offload ratio 0.476 (20 of 42 layers requested; the placed layer count is not in the log).

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 09:45](model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 10.9 / 19.7 | 0.13 | 10.9 | 382 / 761 | 38.73 | stop 9/9 | 9/9 |
| | 2,048 | math | 9 | 7.0 / 7.2 | 0.12 | 7.0 | 261 / 312 | 43.56 | stop 9/9 | 9/9 |
| | 2,048 | reasoning | 9 | 8.6 / 9.5 | 0.12 | 8.6 | 355 / 369 | 43.06 | stop 9/9 | 6/9 |

- **Fastest token rate published so far: 43 output tokens per second**, 260 to 380 tokens per answer and 7 to 11 s per answer, against 30 tokens per second on Ollama for the same requested split.
- **Best quality of the three at 24/27**: `coding-json-read` completes here with a 7-character answer and only `reasoning-logic` fails. 38.1 GiB resident, 50.0 GiB peak system RAM.

##### Model: `mistral-small31` (Mistral-Small-3.1-24B-Instruct-2503 bf16, 47.2 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, GPU offload ratio 0.390 (16 of 41 layers requested; the placed layer count is not in the log).

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 08:34](model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 4.3 / 10.3 | 0.44 | 0.4 | 10 / 24 | 2.33 | stop 9/9 | 0/9 |
| | 2,048 | math | 9 | 7.3 / 50.2 | 0.45 | 0.5 | 17 / 117 | 2.33 | stop 9/9 | 3/9 |
| | 2,048 | reasoning | 9 | 1.3 / 74.2 | 0.45 | 0.5 | 3 / 173 | 2.31 | stop 9/9 | 3/9 |

- **Close to the host's RAM** (only Kimi-Dev 72B at 60.1 GiB and Gemma 4 26B A4B at 60.9 GiB came closer): 45.6 GiB resident backend and 57.1 GiB peak system RAM on a 63.4 GiB host, because LM Studio holds the whole 47.2 GB file in memory.
- **Same 6/27** at 2.33 tokens per second, the slowest of the three.

##### Model: `phi4-reasoning-plus` (Phi-4-reasoning-plus bf16, 29.3 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, GPU offload ratio 0.488 (20 of 41 layers requested; the placed layer count is not in the log).

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-10 01:40](model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 47.2 / 204.3 | 0.50 | 0.5 | 201 / 863 | 4.25 | stop 9/9 | 0/9 |
| | 2,048 | math | 9 | 68.2 / 68.7 | 0.49 | 0.5 | 290 / 292 | 4.26 | stop 9/9 | 0/9 |
| | 2,048 | reasoning | 9 | 413.5 / 491.1 | 0.51 | 0.5 | 1731 / 2048 | 4.19 | stop 6/9, length 3/9 | 0/9 |

- **0/27 without hitting the cap on most requests**: coding and math answers stop after 190 to 863 tokens of text, and the reasoning tasks run a median of 1,731 tokens with 3 of 9 at the cap.
- **Same 250 to 274 prompt tokens as Ollama**, so the template system prompt is applied here too; 31.3 GiB resident against 19.3 GiB on Ollama, and GPU utilization peaked at 45 %.

##### Model: `nemotron-super-49b` (Llama-3.3-Nemotron-Super-49B-v1.5 Q5_K_M, 35.4 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, GPU offload ratio 0.247 (20 of 81 layers requested; the placed layer count is not in the log).

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-09 18:48](model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 193.1 / 259.7 | 1.54 | 189.3 | 512 / 687 | 2.65 | stop 9/9 | 6/9 |
| | 2,048 | math | 9 | 303.5 / 376.9 | 1.55 | 252.7 | 801 / 992 | 2.64 | stop 9/9 | 0/9 |
| | 2,048 | reasoning | 9 | 220.3 / 283.7 | 1.53 | 219.5 | 584 / 750 | 2.65 | stop 9/9 | 6/9 |

- **Slowest of the three**: 2.65 output tokens per second against 3.07 on Ollama, so answers take 193 to 304 s by category median.
- **Quality 12/27 with the same failing tasks as Ollama**, and the largest footprint: 37.2 GiB resident backend and 48.9 GiB peak system RAM.

##### Model: `nemotron-nano-30b` (Nemotron-3-Nano-30B-A3B Q8_0, 33.6 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, GPU offload ratio 0.377 (20 of 53 layers requested; the placed layer count is not in the log).

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-09 17:49](model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 4.3 / 12.9 | 0.16 | 4.2 | 63 / 192 | 14.74 | stop 9/9 | 9/9 |
| | 2,048 | math | 9 | 4.5 / 5.8 | 0.16 | 4.3 | 66 / 85 | 14.68 | stop 9/9 | 9/9 |
| | 2,048 | reasoning | 9 | 6.8 / 9.1 | 0.16 | 6.7 | 100 / 135 | 14.69 | stop 9/9 | 6/9 |

- **Little or no GPU offload happened.** Peak GPU memory was 2,048 MiB for the whole job against 14.6 to 14.9 GiB on the other two harnesses, and the backend held 33.9 GiB of RAM, the whole model. The requested ratio of 0.377 was accepted without an error. The cause is not established.
- **Half the Ollama token rate**: 14.7 tokens per second against 29.8, consistent with running on CPU. Quality is the same 24/27.

##### Model: `gemma3-27b` (gemma-3-27b-it Q8_0, 28.7 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, GPU offload ratio 0.317 (20 of 63 layers requested; the placed layer count is not in the log).

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-09 17:14](model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 1.9 / 3.0 | 0.80 | 0.8 | 4 / 7 | 2.11 | stop 9/9 | 9/9 |
| | 2,048 | math | 9 | 1.6 / 48.3 | 0.80 | 0.8 | 3 / 133 | 1.98 | stop 9/9 | 6/9 |
| | 2,048 | reasoning | 9 | 23.8 / 34.2 | 0.79 | 0.8 | 65 / 94 | 2.73 | stop 9/9 | 3/9 |

- **Longer reasoning-category answers.** 65 tokens and 23.8 s at the median against 13 tokens and 3.9 s on the other two harnesses; coding and math match them. Quality is unchanged, so the extra text does not help.
- **About 8 GiB more host memory**: 28.9 GiB resident against 20.1 to 20.6 GiB, again roughly the whole model file.

##### Model: `gemma4-31b` (gemma-4-31B-it Q8_0, 32.6 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, GPU offload ratio 0.328 (20 of 61 layers requested; the placed layer count is not in the log).

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-09 15:43](model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 65.9 / 89.0 | 2.17 | 65.1 | 163 / 220 | 2.48 | stop 9/9 | 9/9 |
| | 2,048 | math | 9 | 52.3 / 162.3 | 2.17 | 51.9 | 129 / 401 | 2.47 | stop 9/9 | 9/9 |
| | 2,048 | reasoning | 9 | 59.7 / 73.1 | 2.15 | 59.3 | 148 / 181 | 2.48 | stop 9/9 | 6/9 |

- **Slower than Ollama**: 2.48 output tokens per second against 3.30, the same direction as DeepSeek-R1-32B and the opposite of Qwen 3.8 27B. Answers take 52 to 66 s; one math request ran to 401 tokens and 162 s.
- **About 10 GiB more host memory**: 34.8 GiB resident against 22.8 to 24.6 GiB. Quality matches Ollama at 24/27.

##### Model: `qwen38-27b` (Qwen3.8-27B Q8_0, 29.0 GB GGUF, SHA256-locked)

Hardware configuration `raider-windows`, GPU offload ratio 0.303 (20 of 66 layers requested; the placed layer count is not in the log). This is the second attempt: the first failed before any request because LM Studio had not yet indexed the freshly imported file.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-09 14:52](model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 7.7 / 18.8 | 0.54 | 7.3 | 48 / 111 | 5.93 | stop 9/9 | 9/9 |
| | 2,048 | math | 9 | 7.2 / 11.6 | 0.55 | 6.8 | 48 / 80 | 6.80 | stop 9/9 | 9/9 |
| | 2,048 | reasoning | 9 | 9.1 / 13.5 | 0.55 | 9.1 | 51 / 86 | 6.40 | stop 9/9 | 6/9 |

- **Fastest harness for this model**: 5.9 to 6.8 output tokens per second against about 3.5 on the other two, the reverse of the DeepSeek-R1-32B result. Token counts were cross-checked against output length, so the rate is real. The cause is not established.
- **Still the most host memory.** Backend 33.1 GiB resident against 20.4 to 23.4 GiB, peak system RAM 44.0 GiB, and about 0.5 GiB more GPU memory than the other two.

##### Model: `deepseek-r1-32b` (same SHA256-locked GGUF)

Hardware configuration `raider-windows`, GPU offload ratio 0.308. The layer count LM Studio actually placed is not in its log; peak GPU memory matches the other two harnesses.

| Run (UTC) | Output cap | Category | Requests | Wall s (median / p95) | First output s | First visible s | Output tokens (median / max) | Output tok/s | Finish reason | Quality |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|
| [2026-11-09 11:12](model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/README.md) | 2,048 | coding | 9 | 145.5 / 165.0 | 1.20 | 134.7 | 378 / 428 | 2.60 | stop 9/9 | 0/9 |
| | 2,048 | math | 9 | 99.5 / 115.7 | 1.18 | 36.4 | 259 / 301 | 2.60 | stop 9/9 | 0/9 |
| | 2,048 | reasoning | 9 | 139.7 / 290.0 | 1.19 | 138.9 | 363 / 749 | 2.60 | stop 9/9 | 3/9 |

- **About 25 % slower than the other two harnesses**: 2.60 output tokens per second against 3.44 to 3.49, on the same weights and the same GPU memory.
- **Much more host memory.** The backend process tree peaked at 35.7 GiB resident against 23.7 to 25.0 GiB, roughly the whole 32.4 GiB file plus runtime, and system RAM peaked at 46.9 GiB. Peak GPU utilization was 34 % against 95 to 100 %. The cause is not established; thread count and memory-mapping defaults were left at LM Studio's own values, which is the likely place to look.
- **Longer answers on reasoning tasks.** One request ran to 749 tokens and 290 s, which sets the p95.

#### `gemma4-26b-moe` across harnesses (2026-11-11, 2,048 cap, same GGUF, 11 of 31 layers requested; Ollama not measured, campaign incomplete)

| Harness | Output tok/s | Wall s (coding / math / reasoning) | Output tokens per answer (coding / math / reasoning) | Backend RSS | Peak system RAM | Peak GPU memory | Peak GPU utilization | Peak GPU power | Errors | Quality |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| KoboldCpp 1.124.2 | 3.53 | 0.6 / 0.6 / 0.6 | 3 / 2 / 2 | 32.6 GiB | 45.0 GiB | 19,807 MiB | 94 % | 39.2 W | 0/27 | 21/27 |
| LM Studio 0.4.28+2 | 13.57 | 14.6 / 14.7 / 13.5 | 198 / 200 / 183 | 49.0 GiB | 60.9 GiB | 19,553 MiB | 41 % | 37.2 W | 0/27 | 21/27 |

- **Same 21/27 on both measured harnesses**, with the same two reasoning tasks failing and the same answer length on every task. LM Studio reasons for 103 to 398 tokens first (8 to 29 s per answer); KoboldCpp answers directly in 0.6 s.
- **A mixture of experts stays usable at bf16**: 13.6 tokens per second on LM Studio with 11 of 31 layers requested on the GPU, against 2.33 for the dense bf16 Mistral Small 3.1 on the same harness. The cost is memory: 60.9 GiB of the 63.4 GiB host on LM Studio.
- **Ollama was not measured**: Ollama 0.40.15 rejects a split GGUF given only its first part, and the harness names only one file. No errors and no paging in the measured requests of the other two jobs.

#### `kimi-dev-72b` across harnesses (2026-11-10, 2,048 cap, same GGUF, 20 of 81 layers requested; campaign incomplete)

| Harness | Output tok/s | Wall s (coding / math / reasoning) | Output tokens per answer (coding / math / reasoning) | Backend RSS | Peak system RAM | Peak GPU memory | Peak GPU utilization | Peak GPU power | Errors | Quality |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ollama 0.40.15 | 2.36 | 178.5 / 93.0 / 87.5 | 420 / 220 / 206 | 36.6 GiB | 49.0 GiB | 13,669 MiB | 96 % | 61.4 W | 0/27 | 0/27 |
| KoboldCpp 1.124.2 | 2.36 | 153.3 / 116.8 / 87.0 | 361 / 276 / 206 | 34.4 GiB | 46.7 GiB | 13,689 MiB | 100 % | 55.7 W | 0/27 | 0/27 |
| LM Studio 0.4.28+2 | 1.88 | 206.0 / 128.9 / 112.5 | 387 / 243 / 212 | 48.6 GiB | 60.1 GiB | 13,654 MiB | 100 % | 38.9 W | 0/27 | 0/27 |

- **0/27 on every harness.** The model answers every smoke task with 368 to 6,607 characters of prose, so no exact check passes. Outputs are not saved, so whether the prose holds the right values cannot be checked.
- **1.9 to 2.4 tokens per second**: a dense 72B model at Q4_K_M with 61 of 81 layers on the CPU, slower on LM Studio (1.88) than on Ollama and KoboldCpp (2.36).
- **No measured request errored and no paging was recorded.** One LM Studio warm-up request timed out at 900 s, which marks that job failed and the campaign incomplete.

#### `deepseek-r1-70b` across harnesses (2026-11-10, 2,048 cap, same GGUF, 20 of 81 layers requested)

| Harness | Output tok/s | Wall s (coding / math / reasoning) | Output tokens per answer (coding / math / reasoning) | Backend RSS | Peak system RAM | Peak GPU memory | Peak GPU utilization | Peak GPU power | Errors | Quality |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ollama 0.40.15 | 2.67 | 175.3 / 91.3 / 180.7 | 467 / 244 / 481 | 33.1 GiB | 44.6 GiB | 12,299 MiB | 44 % | 55.5 W | 0/27 | 6/27 |
| KoboldCpp 1.124.2 | 2.63 | 183.6 / 92.4 / 180.3 | 483 / 244 / 474 | 31.1 GiB | 43.8 GiB | 12,342 MiB | 94 % | 52.9 W | 0/27 | 3/27 |
| LM Studio 0.4.28+2 | 2.26 | 237.5 / 114.6 / 201.9 | 535 / 260 / 456 | 43.5 GiB | 55.3 GiB | 12,319 MiB | 36 % | 33.8 W | 0/27 | 6/27 |

- **3 to 6 of 27 with reasoning on every request**: 6/27 on Ollama and LM Studio with the same two passing tasks, 3/27 on KoboldCpp with a different one. As for DeepSeek-R1-32B, the failing answers are 24 to 703 characters of text after the reasoning, so the exact checks say little about the model.
- **2.3 to 2.7 tokens per second**, as for the Llama 70B models: the 61 CPU-side layers set the rate, and at 202 to 614 tokens per answer a smoke answer takes 89 to 253 s.
- **No errors and no paging** in the measured requests of any job; the GPU holds only 12,299 to 12,342 MiB.

#### `llama3-70b` across harnesses (2026-11-10, 2,048 cap, same GGUF, 20 of 81 layers requested)

| Harness | Output tok/s | Wall s (coding / math / reasoning) | Output tokens per answer (coding / math / reasoning) | Backend RSS | Peak system RAM | Peak GPU memory | Peak GPU utilization | Peak GPU power | Errors | Quality |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ollama 0.40.15 | 2.66 | 2.4 / 0.8 / 1.1 | 6 / 2 / 3 | 31.2 GiB | 43.9 GiB | 12,238 MiB | 100 % | 58.5 W | 0/27 | 15/27 |
| KoboldCpp 1.124.2 | 2.23 | 2.5 / 1.0 / 1.3 | 6 / 2 / 3 | 31.1 GiB | 43.6 GiB | 12,258 MiB | 95 % | 57.3 W | 0/27 | 15/27 |
| LM Studio 0.4.28+2 | 2.27 | 2.6 / 0.9 / 1.3 | 6 / 2 / 3 | 41.8 GiB | 53.6 GiB | 12,227 MiB | 34 % | 38.1 W | 0/27 | 15/27 |

- **The three harnesses agree on every answer length but one**, so for this model the harness changes only speed and memory: 2.66 tokens per second and 31 GiB resident on Ollama, 2.2 to 2.3 on KoboldCpp and LM Studio, 42 GiB resident on LM Studio.
- **No gain from Llama 3.3 over Llama 3 on this suite**: both pass 15/27 with the same four tasks failing. The 0/27 of Llama 3.1 is mostly a chat-template effect: with KoboldCpp's own prompt it scores 12/27, three below Llama 3 and 3.3, because it also fails `math-arithmetic`.
- **No errors and no paging** in the measured requests of any job.

#### `llama31-70b` across harnesses (2026-11-10, 2,048 cap, same GGUF, 20 of 81 layers requested)

| Harness | Output tok/s | Wall s (coding / math / reasoning) | Output tokens per answer (coding / math / reasoning) | Backend RSS | Peak system RAM | Peak GPU memory | Peak GPU utilization | Peak GPU power | Errors | Quality |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ollama 0.40.15 | 2.67 | 8.3 / 9.0 / 12.7 | 22 / 24 / 34 | 31.0 GiB | 43.9 GiB | 12,240 MiB | 94 % | 59.7 W | 0/27 | 0/27 |
| KoboldCpp 1.124.2 | 2.43 | 2.5 / 3.2 / 1.4 | 6 / 8 / 3 | 31.1 GiB | 43.8 GiB | 12,258 MiB | 100 % | 52.5 W | 0/27 | 12/27 |
| LM Studio 0.4.28+2 | 2.28 | 9.7 / 10.5 / 13.6 | 22 / 24 / 31 | 41.7 GiB | 53.5 GiB | 12,240 MiB | 48 % | 43.3 W | 0/27 | 0/27 |

- **The chat template decides the score.** Ollama and LM Studio apply the GGUF's template and get a sentence for every task (0/27); KoboldCpp builds its own prompt and gets bare answers on four tasks (12/27). Same weights, same requested split (LM Studio's placed layer count is not logged).
- **An exact-match smoke suite cannot score this model as Ollama or LM Studio serve it.** A check tolerant of trailing prose, or a system prompt forcing terse output, is the fix, as already noted for DeepSeek-R1.
- **2.3 to 2.7 tokens per second, no errors and no paging** in the measured requests of any job.

#### `llama33-70b` across harnesses (2026-11-10, 2,048 cap, same GGUF, 20 of 81 layers requested)

| Harness | Output tok/s | Wall s (coding / math / reasoning) | Output tokens per answer (coding / math / reasoning) | Backend RSS | Peak system RAM | Peak GPU memory | Peak GPU utilization | Peak GPU power | Errors | Quality |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ollama 0.40.15 | 2.65 | 2.3 / 0.8 / 1.1 | 6 / 2 / 3 | 31.2 GiB | 43.9 GiB | 12,220 MiB | 100 % | 58.3 W | 0/27 | 15/27 |
| KoboldCpp 1.124.2 | 2.22 | 2.5 / 1.0 / 1.4 | 6 / 2 / 3 | 31.1 GiB | 43.6 GiB | 12,273 MiB | 94 % | 51.3 W | 0/27 | 15/27 |
| LM Studio 0.4.28+2 | 2.26 | 2.7 / 0.9 / 1.3 | 6 / 2 / 3 | 41.9 GiB | 53.7 GiB | 12,231 MiB | 98 % | 38.5 W | 0/27 | 15/27 |

- **Harness-independent quality**: 15/27 on all three, with the same four tasks failing.
- **2.2 to 2.7 tokens per second**, as for the other two Llama 70B models: the 61 CPU-side layers (confirmed for Ollama and KoboldCpp) set the rate, and the GPU holds only 12,220 to 12,273 MiB.
- **No errors and no paging** in the measured requests of any job.

#### `kimi-linear-48b` across harnesses (2026-11-10, 2,048 cap, same GGUF, 13 of 28 layers requested)

| Harness | Output tok/s | Wall s (coding / math / reasoning) | Output tokens per answer (coding / math / reasoning) | Backend RSS | Peak system RAM | Peak GPU memory | Peak GPU utilization | Peak GPU power | Errors | Quality |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ollama 0.40.15 | 16.56 | 0.1 / 0.1 / 0.2 | 2 / 2 / 3 | 21.8 GiB | 34.3 GiB | 19,687 MiB | 90 % | 52.1 W | 0/27 | 24/27 |
| KoboldCpp 1.124.2 | 3.52 | 0.6 / 0.6 / 0.6 | 2 / 2 / 3 | 21.2 GiB | 33.7 GiB | 19,959 MiB | 84 % | 48.0 W | 0/27 | 24/27 |
| LM Studio 0.4.28+2 | 16.45 | 0.1 / 0.1 / 0.3 | 2 / 2 / 7 | 39.7 GiB | 51.5 GiB | 19,687 MiB | 94 % | 46.7 W | 0/27 | 24/27 |

- **Ties the best published quality (24/27) at the lowest wall time of any model**: 0.1 to 0.6 s per answer on every harness, without reasoning.
- **A mixture of experts with about 3B active parameters**, like Nemotron 3 Nano 30B and Qwen3.5 35B A3B. Its answers are too short to measure whether the 15 CPU-side layers limit decode as they do for the dense 70B models.
- **No errors and no paging** in the measured requests of any job; 19,687 to 19,959 MiB of GPU memory.

#### `laguna-xs21` across harnesses (2026-11-10, 2,048 cap, same GGUF, 20 of 41 layers requested)

| Harness | Output tok/s | Wall s (coding / math / reasoning) | Output tokens per answer (coding / math / reasoning) | Backend RSS | Peak system RAM | Peak GPU memory | Peak GPU utilization | Peak GPU power | Errors | Quality |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ollama 0.40.15 | 32.01 | 10.2 / 28.5 / 14.5 | 327 / 892 / 464 | 19.5 GiB | 32.1 GiB | 18,298 MiB | 95 % | 58.4 W | 0/27 | 15/27 |
| KoboldCpp 1.124.2 | 27.05 | 0.6 / 4.8 / 1.4 | 6 / 136 / 35 | 17.7 GiB | 30.3 GiB | 18,556 MiB | 24 % | 53.1 W | 0/27 | 3/27 |
| LM Studio 0.4.28+2 | 27.30 | 11.7 / 35.0 / 15.6 | 323 / 936 / 429 | 36.2 GiB | 48.2 GiB | 18,339 MiB | 37 % | 51.1 W | 0/27 | 15/27 |

- **Reasoning helps this model**: 15/27 with reasoning on Ollama and LM Studio, 3/27 on KoboldCpp, where no reasoning text is reported (its own prompt builder is the likely reason, as with Gemma 4 31B).
- **Output tokens per second are high (27 to 32) but answers are long**, so a math answer takes 29 to 35 s by median on Ollama and LM Studio, where Kimi Linear 48B takes under a second and Nemotron 3 Nano 30B a few seconds.
- **No errors and no paging** in the measured requests of any job.

#### `qwen35-35b-moe` across harnesses (2026-11-10, 2,048 cap, same GGUF, 20 of 42 layers requested)

| Harness | Output tok/s | Wall s (coding / math / reasoning) | Output tokens per answer (coding / math / reasoning) | Backend RSS | Peak system RAM | Peak GPU memory | Peak GPU utilization | Peak GPU power | Errors | Quality |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ollama 0.40.15 | 29.97 | 13.6 / 10.4 / 10.0 | 410 / 311 / 300 | 21.0 GiB | 33.6 GiB | 17,635 MiB | 94 % | 54.8 W | 0/27 | 21/27 |
| KoboldCpp 1.124.2 | 10.26 | 0.6 / 0.7 / 0.7 | 7 / 6 / 6 | 19.9 GiB | 32.6 GiB | 18,062 MiB | 82 % | 48.1 W | 0/27 | 18/27 |
| LM Studio 0.4.28+2 | 43.06 | 10.9 / 7.0 / 8.6 | 382 / 261 / 355 | 38.1 GiB | 50.0 GiB | 18,700 MiB | 99 % | 52.2 W | 0/27 | 24/27 |

- **LM Studio is both fastest and most accurate for this model**: 43 tokens per second and 24/27, against 30 tokens per second and 21/27 on Ollama and 18/27 in 0.6 s answers on KoboldCpp.
- **Reasoning overruns the cap on `coding-json-read`** on Ollama and KoboldCpp (three of three repeats each, empty answers) but not on LM Studio.
- **No errors and no paging** in the measured requests of any job; 17,635 to 18,700 MiB of GPU memory.

#### `mistral-small31` across harnesses (2026-11-10, 2,048 cap, same GGUF, 16 of 41 layers requested)

| Harness | Output tok/s | Wall s (coding / math / reasoning) | Output tokens per answer (coding / math / reasoning) | Backend RSS | Peak system RAM | Peak GPU memory | Peak GPU utilization | Peak GPU power | Errors | Quality |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ollama 0.40.15 | 2.89 | 2.4 / 5.9 / 1.0 | 7 / 17 / 3 | 28.3 GiB | 40.4 GiB | 19,236 MiB | 47 % | 53.9 W | 0/27 | 6/27 |
| KoboldCpp 1.124.2 | 2.78 | 9.2 / 6.1 / 1.3 | 26 / 17 / 3 | 28.0 GiB | 40.1 GiB | 19,525 MiB | 100 % | 83.8 W | 0/27 | 6/27 |
| LM Studio 0.4.28+2 | 2.33 | 4.3 / 7.3 / 1.3 | 10 / 17 / 3 | 45.6 GiB | 57.1 GiB | 19,236 MiB | 78 % | 39.1 W | 0/27 | 6/27 |

- **A bf16 24B model is a poor fit for this GPU split**: only 16 layers fit the 18 GiB placement budget, decode runs at 2.3 to 2.9 tokens per second, and the 47.2 GB file pushes LM Studio to 57 GiB of system RAM.
- **Quality is 6/27 on every harness with the same two passing tasks**, so the failures belong to the model's answers, not to the harness or the prompt.
- **No errors** in any job. LM Studio finished within 6.3 GiB of the host's RAM.

#### `phi4-reasoning-plus` across harnesses (2026-11-10, 2,048 cap, same GGUF, 20 of 41 layers requested)

| Harness | Output tok/s | Wall s (coding / math / reasoning) | Output tokens per answer (coding / math / reasoning) | Backend RSS | Peak system RAM | Peak GPU memory | Peak GPU utilization | Peak GPU power | Errors | Quality |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ollama 0.40.15 | 5.20 | 394.1 / 392.1 / 393.7 | 2048 / 2048 / 2048 | 19.3 GiB | 31.3 GiB | 15,543 MiB | 100 % | 46.8 W | 0/27 | 0/27 |
| KoboldCpp 1.124.2 | 3.42 | 0.6 / 0.6 / 392.5 | 2 / 2 / 2048 | 15.2 GiB | 27.5 GiB | 15,806 MiB | 97 % | 62.8 W | 0/27 | 15/27 |
| LM Studio 0.4.28+2 | 4.25 | 47.2 / 68.2 / 413.5 | 201 / 290 / 1731 | 31.3 GiB | 42.7 GiB | 15,554 MiB | 45 % | 46.4 W | 0/27 | 0/27 |

- **Unusable on the smoke suite as configured.** With its template system prompt the model reasons inline past the 2,048 cap (Ollama) or into prose (LM Studio) and passes nothing; without it (KoboldCpp) it answers coding and math in a median of 2 tokens and passes 15/27.
- **The 399-minute campaign is mostly cap-bound requests**: 36 of the 81 measured requests ran to 2,048 tokens at 4.2 to 5.2 tokens per second.
- **No errors and no paging** in the measured requests of any job; 15,543 to 15,806 MiB of GPU memory for 20 bf16 layers.

#### `nemotron-super-49b` across harnesses (2026-11-09, 2,048 cap, same GGUF, 20 of 81 layers requested)

| Harness | Output tok/s | Wall s (coding / math / reasoning) | Output tokens per answer (coding / math / reasoning) | Backend RSS | Peak system RAM | Peak GPU memory | Peak GPU utilization | Peak GPU power | Errors | Quality |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ollama 0.40.15 | 3.07 | 131.2 / 259.8 / 158.0 | 404 / 797 / 481 | 29.5 GiB | 41.3 GiB | 8,678 MiB | 100 % | 51.6 W | 0/27 | 12/27 |
| KoboldCpp 1.124.2 | 3.02 | 172.8 / 265.3 / 175.9 | 510 / 800 / 533 | 27.5 GiB | 40.0 GiB | 8,677 MiB | 100 % | 46.2 W | 0/27 | 15/27 |
| LM Studio 0.4.28+2 | 2.65 | 193.1 / 303.5 / 220.3 | 512 / 801 / 584 | 37.2 GiB | 48.9 GiB | 8,679 MiB | 85 % | 36.8 W | 0/27 | 12/27 |

- **Too slow for the smoke suite at this split.** Every harness reasons for 400 to 800 tokens per answer at 2.6 to 3.1 tokens per second; the 81-request campaign took 403 minutes, the longest of the matrix.
- **Quality 12 to 15 of 27**, with the math category at 0 to 3 of 9. The failing answers end in text the exact check rejects; whether the reasoning reached the right value is not known, because outputs are not saved.
- **No errors and no paging** in the measured requests of any job.

#### `gemma4-31b` across harnesses (2026-11-09, 2,048 cap, same GGUF, 20 of 61 layers requested)

| Harness | Output tok/s | Wall s (coding / math / reasoning) | Output tokens per answer (coding / math / reasoning) | Backend RSS | Peak system RAM | Peak GPU memory | Peak GPU utilization | Peak GPU power | Errors | Quality |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ollama 0.40.15 | 3.30 | 53.9 / 39.8 / 48.2 | 178 / 131 / 159 | 24.6 GiB | 36.2 GiB | 12,884 MiB | 94 % | 46.5 W | 0/27 | 24/27 |
| KoboldCpp 1.124.2 | 2.63 | 1.1 / 0.8 / 0.8 | 3 / 2 / 2 | 22.8 GiB | 34.3 GiB | 13,228 MiB | 92 % | 44.1 W | 0/27 | 21/27 |
| LM Studio 0.4.28+2 | 2.48 | 65.9 / 52.3 / 59.7 | 163 / 129 / 148 | 34.8 GiB | 46.1 GiB | 12,929 MiB | 100 % | 37.0 W | 0/27 | 24/27 |

- **Whether the model reasons depends on the harness.** Ollama and LM Studio trigger reasoning and pass 24/27 in 40 to 66 s per answer; KoboldCpp does not, answers in about a second and passes 21/27.
- **For a reasoning run, Ollama is a third faster than LM Studio** and uses about 10 GiB less RAM.
- **No errors and no paging** in the measured requests of any job.

#### `nemotron-nano-30b` across harnesses (2026-11-09, 2,048 cap, same GGUF, 20 of 53 layers requested)

| Harness | Output tok/s | Wall s (coding / math / reasoning) | Output tokens per answer (coding / math / reasoning) | Backend RSS | Peak system RAM | Peak GPU memory | Peak GPU utilization | Peak GPU power | Errors | Quality |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ollama 0.40.15 | 29.82 | 2.5 / 2.1 / 3.1 | 73 / 62 / 92 | 20.7 GiB | 32.4 GiB | 14,634 MiB | 92 % | 51.6 W | 0/27 | 24/27 |
| KoboldCpp 1.124.2 | 19.73 | 0.6 / 1.1 / 2.1 | 2 / 25 / 53 | 19.9 GiB | 31.7 GiB | 14,884 MiB | 83 % | 48.3 W | 0/27 | 3/27 |
| LM Studio 0.4.28+2 | 14.71 | 4.3 / 4.5 / 6.8 | 63 / 66 / 100 | 33.9 GiB | 44.9 GiB | 2,048 MiB | 93 % | 34.2 W | 0/27 | 24/27 |

- **Fastest model measured that still passes 24/27**: 2 to 3 s per answer on Ollama.
- **Harness choice changes the result more than for any other model so far.** Ollama is fast and accurate, LM Studio is accurate but ran without the GPU, and KoboldCpp fails almost every check.
- **No errors and no paging** in any job.

#### `gemma3-27b` across harnesses (2026-11-09, 2,048 cap, same GGUF, 20 of 63 layers requested)

| Harness | Output tok/s | Wall s (coding / math / reasoning) | Output tokens per answer (coding / math / reasoning) | Backend RSS | Peak system RAM | Peak GPU memory | Peak GPU utilization | Peak GPU power | Errors | Quality |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ollama 0.40.15 | 2.83 | 1.4 / 1.2 / 3.9 | 4 / 3 / 13 | 20.6 GiB | 32.4 GiB | 11,222 MiB | 86 % | 47.6 W | 0/27 | 18/27 |
| KoboldCpp 1.124.2 | 3.18 | 1.3 / 1.1 / 3.8 | 4 / 3 / 13 | 20.1 GiB | 32.0 GiB | 11,512 MiB | 49 % | 44.2 W | 0/27 | 18/27 |
| LM Studio 0.4.28+2 | 2.11 | 1.9 / 1.6 / 23.8 | 4 / 3 / 65 | 28.9 GiB | 40.0 GiB | 11,267 MiB | 57 % | 38.1 W | 0/27 | 18/27 |

- **The fastest model to answer so far, and the least accurate of the non-DeepSeek models**: one to four seconds per answer on Ollama and KoboldCpp, 18/27 on every harness.
- **Ollama and KoboldCpp are interchangeable** for this model. LM Studio costs about 20 s on reasoning-category answers and about 8 GiB of RAM.
- **No errors and no paging** in any job.

#### `qwen38-27b` across harnesses (2026-11-09, 2,048 cap, same GGUF, 20 of 66 layers requested)

| Harness | Output tok/s | Wall s (coding / math / reasoning) | Output tokens per answer (coding / math / reasoning) | Backend RSS | Peak system RAM | Peak GPU memory | Peak GPU utilization | Peak GPU power | Errors | Quality |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ollama 0.40.15 | 3.56 | 18.7 / 16.0 / 16.8 | 67 / 57 / 60 | 23.4 GiB | 35.1 GiB | 9,849 MiB | 90 % | 47.2 W | 0/27 | 24/27 |
| KoboldCpp 1.124.2 | 3.51 | 25.9 / 19.7 / 25.0 | 91 / 65 / 88 | 20.4 GiB | 31.9 GiB | 10,152 MiB | 87 % | 44.9 W | 0/27 | 24/27 |
| LM Studio 0.4.28+2 | 6.40 | 7.7 / 7.2 / 9.1 | 48 / 48 / 51 | 33.1 GiB | 44.0 GiB | 10,581 MiB | 100 % | 38.8 W | 0/27 | 24/27 |

- **Quality is identical on all three harnesses**: 24/27, with the same task failing everywhere. Unlike DeepSeek-R1-32B, this model ends with the bare answer the `exact` check expects.
- **Harness ranking is model-dependent.** LM Studio is the slowest of the three for DeepSeek-R1-32B and the fastest for Qwen 3.8 27B, so no harness can be called faster in general from these two models.
- **No paging** in any job.

#### `deepseek-r1-32b` across harnesses (2026-11-09, 2,048 cap, same GGUF, same 20-layer split)

| Harness | Output tok/s | Wall s (coding / math / reasoning) | First visible s (coding / math / reasoning) | Backend RSS | Peak system RAM | Peak GPU memory | Peak GPU utilization | Peak GPU power | Errors | Quality |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ollama 0.40.15 | 3.44 | 119.7 / 70.4 / 88.2 | 107.8 / 25.8 / 83.3 | 25.0 GiB | 37.4 GiB | 12,063 MiB | 95 % | 43.5 W | 0/27 | 3/27 |
| KoboldCpp 1.124.2 | 3.49 | 114.0 / 72.4 / 87.0 | 105.7 / 28.4 / 82.4 | 23.7 GiB | 36.3 GiB | 12,161 MiB | 100 % | 44.8 W | 0/27 | 6/27 |
| LM Studio 0.4.28+2 | 2.60 | 145.5 / 99.5 / 139.7 | 134.7 / 36.4 / 138.9 | 35.7 GiB | 46.9 GiB | 12,103 MiB | 34 % | 36.2 W | 0/27 | 3/27 |

- **All three harnesses serve the over-VRAM model without errors or paging.** No swap-in or swap-out was recorded in any job.
- **Ollama and KoboldCpp are interchangeable on speed and memory** for this model. LM Studio at its defaults costs a quarter of the throughput and about 11 GiB more RAM.
- **Quality differences between harnesses are formatting, not capability.** Passes come in whole tasks: Ollama passes one coding task, KoboldCpp passes two, LM Studio passes one reasoning task, each on all three repeats. The weights are identical, so the spread reflects how each harness's template and sampling defaults shape the final line that the `exact` check reads.

## Known tooling issues observed

- `scripts/readiness.ps1` reports Python as MISSING under Windows PowerShell 5.1 even when 3.12 is installed, because the embedded double quotes in its probe string are stripped. Running `py -3.12 scripts/readiness.py` directly works. The `model-downloader` readiness check likewise reports MISSING with `huggingface-hub==2.4.0` installed.
- Report bundles are written with CRLF line endings on Windows while `.gitattributes` normalizes them to LF, so `manifest.json` SHA256 values do not match the committed files.
- The managed LM Studio launcher imports a GGUF and loads it immediately. LM Studio indexes new files asynchronously, so the first load of a freshly imported model can fail with "Model not found"; a retry succeeds. Importing ahead of the campaign avoids it.
- Until 2026-11-09 the request client limited every socket read to 30 s. Ollama loads the model on the first request, and the 29 s load of Gemma 4 31B made the warmup request time out, which marked that job failed although its measured requests succeeded. The limit now applies to the connect only, and the job was rerun.
- LM Studio does not report how many layers it placed on the GPU. For Nemotron 3 Nano 30B it accepted a ratio of 0.377 and used almost no GPU memory, so a requested ratio is not evidence of placement; compare peak GPU memory instead.
- Ending any `ollama.exe` while a campaign runs, including the consumer tray app, can take the private pinned server with it and fails every outstanding request with connection refused.
- The Ollama command line starts the consumer tray app when it cannot reach a server. The tray app inherits `OLLAMA_HOST` and keeps a server of its own on that port, so the next managed Ollama job fails its port check ("Selected port is already in use"). It also inherits the caller's output pipes: the operator's cleanup step after the Kimi-Dev 72B campaign waited on them until it was stopped by hand the next morning. The first Gemma 4 26B A4B campaign lost its Ollama job to the port check and the model was rerun with Ollama on another port.
- A GGUF split into parts does not run through the managed Ollama or LM Studio recipes as written. The Ollama Modelfile names only `launch.model_file`, and Ollama 0.40.15 rejects it (`invalid split GGUF`, "has 1 shards, expected 2"). The launcher was changed afterwards to name the directory of the parts, which Ollama 0.40.16 imports with each part unchanged (pull request 95); the Gemma 4 26B A4B job ran that way in WSL2, see the [WSL2 section](#wsl2-measurement-of-2026-11-17-and-2026-11-18), and was not tried on Windows. The LM Studio launcher imports only that file, and the load fails with `failed to load GGUF split` until the other parts are placed beside it; for Gemma 4 26B A4B the second part was hard-linked by hand. KoboldCpp loads the parts from the artifact directory unaided.
- A warm-up request that times out marks the job failed and the campaign incomplete even when every measured request completes: Kimi-Dev 72B on LM Studio, where one answer of 1,542 tokens takes 838 s against the 900 s request timeout.
- On Ollama in WSL2, a warm-up request that reached the 900 s request deadline was recorded as `AttributeError` instead of `TimeoutError` in two of the three Kimi-Dev 72B jobs, which marked the job failed and the campaign incomplete although all 27 measured requests completed; the third job succeeded with the deadline raised to 1800 s. See the [WSL2 section](#wsl2-measurement-of-2026-11-17-and-2026-11-18).
- The matrix runs do not save model outputs (`save_outputs` is off), so a failed exact check cannot be told apart from a right answer wrapped in prose. Llama 3.1 70B scored 0 of 27 on Ollama and LM Studio with sentence-length answers on every task, and Nemotron Super 49B, Laguna XS 2.1 and the Llama 70B models fail several tasks with 50 to 930 characters of text, and a few with under 10 characters. Saving outputs, or a check tolerant of trailing prose, is needed before those scores say anything about the models.
- Models that return their thinking inline (Phi-4-reasoning-plus) report no reasoning field, so the harness counts the whole stream as the answer: on Ollama every request ran to the 2,048-token cap and scored nothing. The reasoning detection only sees a separate field.
- On Windows, KoboldCpp never delivers a first token in under about 0.6 s (0.57 to 0.62 s on every short-answer model; in WSL whole requests take from 0.52 s), so for fast models with 2- to 7-token answers its wall time and token rate are set by that floor rather than by decode speed: Kimi Linear 48B answers in 0.6 s on KoboldCpp and in 0.1 to 0.3 s on Ollama and LM Studio.
- Stopping a campaign leaves its reservations behind. The coordinator and the worker each reserve the host with a directory under the lock root, and nothing treats a reservation as expired. After the processes of a campaign were stopped on 2026-11-24, every job of the next campaign ended within a second as `blocked` with the reason `reservation_recovered` (`BlockingIOError`). By the code, `llm-eval resume` also keeps the reservation of an attempt whose worker left no result. The two reservation directories of the stopped attempt were removed by hand, after a check that no campaign process was running.
- A WSL2 campaign that reads many large files can make the Windows host page. File reads leave page cache in the guest, which grows to the guest's memory limit (52 GB here, on a 63.4 GiB host). A decision-models campaign that loaded ten models with 72.8 GiB of files had about 13 GiB written to the Windows page file in two minutes. Running a campaign in a systemd scope with a soft memory limit (`memory.high` of 32 GiB) kept the page cache bounded and cut the host's paging to between none and about 0.17 GiB per campaign, against about 13 GiB without it; see the [decision models of 2026-11-24](#decision-models-in-wsl2-of-2026-11-24).
- A hardware-fit job whose engine cannot load the model ends with the verdict `not_in_vram` and the reason `gpu_use_below_weights`, the wording of a model that loaded elsewhere. Request records keep the type of an error and not its message, so the bundle of such a job shows only `RuntimeError`; the cause is in the backend log, which is not exported (Inkling 2 Mini on Ollama 0.40.17: `unknown model architecture: 'inkling2_loop'`).
- On Windows, the memory assessment of a run cannot report paging. It compares psutil's swap-in and swap-out counters, and psutil sets both to zero on Windows, so `paging_observed: false` in a Windows bundle is not evidence that the host did not page. The telemetry's page-file use (`swap_used_gib`, from psutil's `swap_memory().used`) is real on Windows and shows growth of the page file. The LM Studio jobs of [2026-12-05](#model-offloading-of-three-large-models-on-windows-2026-12-05) left as little as 0.4 GiB of host memory available.

## All published reports

<!-- results-list:start -->

| Experiment | Publication time UTC | Status | Synthetic flag or execution kinds | Results |
|---|---|---|---|---|
| visual-analysis | 2026-12-10T18:17:30.872907+00:00 | complete | False | [Report](visual-analysis/campaign-20261210T181730Z-1e49ad16-visualanalysis-visual-analysis-1/README.md) |
| visual-analysis | 2026-12-10T18:15:52.929493+00:00 | complete | False | [Report](visual-analysis/campaign-20261210T181552Z-741584bb-visualanalysis-visual-analysis-1/README.md) |
| visual-analysis | 2026-12-10T18:14:33.502878+00:00 | complete | False | [Report](visual-analysis/campaign-20261210T181433Z-76f6865f-visualanalysis-visual-analysis-1/README.md) |
| visual-analysis | 2026-12-10T18:13:35.571352+00:00 | complete | False | [Report](visual-analysis/campaign-20261210T181335Z-61216fa3-visualanalysis-visual-analysis-1/README.md) |
| visual-analysis | 2026-12-10T18:12:44.674861+00:00 | complete | False | [Report](visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/README.md) |
| summarization | 2026-12-10T17:22:30.853822+00:00 | incomplete | False | [Report](summarization/campaign-20261210T172230Z-98edbf19-summarization-summarization-1/README.md) |
| summarization | 2026-12-10T16:34:17.744665+00:00 | incomplete | False | [Report](summarization/campaign-20261210T163417Z-51df458c-summarization-summarization-1/README.md) |
| summarization | 2026-12-10T15:52:55.728782+00:00 | complete | False | [Report](summarization/campaign-20261210T155255Z-3d94135c-summarization-summarization-1/README.md) |
| summarization | 2026-12-10T15:49:59.717545+00:00 | incomplete | False | [Report](summarization/campaign-20261210T154959Z-515e9d85-summarization-summarization-1/README.md) |
| summarization | 2026-12-10T15:47:14.714515+00:00 | incomplete | False | [Report](summarization/campaign-20261210T154714Z-ddce9b39-summarization-summarization-1/README.md) |
| categorization | 2026-12-10T15:43:02.223701+00:00 | incomplete | False | [Report](categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-2/README.md) |
| categorization | 2026-12-10T15:43:02.223701+00:00 | incomplete | False | [Report](categorization/campaign-20261210T154302Z-65d28566-categorization-categorization-1/README.md) |
| categorization | 2026-12-10T15:18:24.182474+00:00 | complete | False | [Report](categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-2/README.md) |
| categorization | 2026-12-10T15:18:24.182474+00:00 | complete | False | [Report](categorization/campaign-20261210T151824Z-602f5690-categorization-categorization-1/README.md) |
| categorization | 2026-12-10T14:57:36.193938+00:00 | complete | False | [Report](categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-2/README.md) |
| categorization | 2026-12-10T14:57:36.193938+00:00 | complete | False | [Report](categorization/campaign-20261210T145736Z-b9fefe06-categorization-categorization-1/README.md) |
| categorization | 2026-12-10T14:54:47.483591+00:00 | incomplete | False | [Report](categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/README.md) |
| categorization | 2026-12-10T14:54:47.483591+00:00 | complete | False | [Report](categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-1/README.md) |
| categorization | 2026-12-10T14:52:29.549436+00:00 | incomplete | False | [Report](categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-2/README.md) |
| categorization | 2026-12-10T14:52:29.549436+00:00 | complete | False | [Report](categorization/campaign-20261210T145229Z-16f8c88f-categorization-categorization-1/README.md) |
| legal-models | 2026-12-10T14:13:54.432166+00:00 | complete | score-only | [Report](legal-models/campaign-20261210T141354Z-db613e41-score-legal-models-1/README.md) |
| legal-models | 2026-12-10T13:28:37.044221+00:00 | complete | model-run | [Report](legal-models/campaign-20261210T132837Z-7ddc1b77-workflow-legal-models-1/README.md) |
| legal-models | 2026-12-10T13:28:37.044221+00:00 | complete | model-run | [Report](legal-models/campaign-20261210T132837Z-7ddc1b77-generation-legal-models-1/README.md) |
| legal-models | 2026-12-10T06:03:01.887195+00:00 | complete | score-only | [Report](legal-models/campaign-20261210T060301Z-ef825547-score-legal-models-1/README.md) |
| legal-models | 2026-12-10T02:58:57.896993+00:00 | complete | model-run | [Report](legal-models/campaign-20261210T025857Z-98b220c9-workflow-legal-models-1/README.md) |
| legal-models | 2026-12-10T02:58:57.896993+00:00 | complete | model-run | [Report](legal-models/campaign-20261210T025857Z-98b220c9-generation-legal-models-1/README.md) |
| legal-models | 2026-12-10T02:58:33.017284+00:00 | complete | score-only | [Report](legal-models/campaign-20261210T025833Z-c99683be-score-legal-models-1/README.md) |
| legal-models | 2026-12-10T01:34:25.178769+00:00 | complete | model-run | [Report](legal-models/campaign-20261210T013425Z-a8d6fdec-workflow-legal-models-1/README.md) |
| legal-models | 2026-12-10T01:34:25.178769+00:00 | complete | model-run | [Report](legal-models/campaign-20261210T013425Z-a8d6fdec-generation-legal-models-1/README.md) |
| legal-models | 2026-12-10T01:33:57.261247+00:00 | complete | score-only | [Report](legal-models/campaign-20261210T013357Z-256937bf-score-legal-models-1/README.md) |
| legal-models | 2026-12-10T01:14:55.209586+00:00 | complete | model-run | [Report](legal-models/campaign-20261210T011455Z-2f788ddb-workflow-legal-models-1/README.md) |
| legal-models | 2026-12-10T01:14:55.209586+00:00 | complete | model-run | [Report](legal-models/campaign-20261210T011455Z-2f788ddb-generation-legal-models-1/README.md) |
| legal-models | 2026-12-10T01:14:32.317157+00:00 | complete | score-only | [Report](legal-models/campaign-20261210T011432Z-2dc3e66d-score-legal-models-1/README.md) |
| legal-models | 2026-12-10T01:03:53.756083+00:00 | complete | model-run | [Report](legal-models/campaign-20261210T010353Z-49b13123-workflow-legal-models-1/README.md) |
| legal-models | 2026-12-10T01:03:53.756083+00:00 | complete | model-run | [Report](legal-models/campaign-20261210T010353Z-49b13123-generation-legal-models-1/README.md) |
| legal-models | 2026-12-10T01:02:16.777441+00:00 | complete | score-only | [Report](legal-models/campaign-20261210T010216Z-b2a208b7-score-legal-models-1/README.md) |
| legal-models | 2026-12-09T20:17:12.990994+00:00 | complete | model-run | [Report](legal-models/campaign-20261209T201712Z-61e5ac06-workflow-legal-models-1/README.md) |
| legal-models | 2026-12-09T20:17:12.990994+00:00 | complete | model-run | [Report](legal-models/campaign-20261209T201712Z-61e5ac06-generation-legal-models-1/README.md) |
| legal-models | 2026-12-09T05:41:19.283689+00:00 | complete | score-only | [Report](legal-models/campaign-20261209T054119Z-393ca398-score-legal-models-1/README.md) |
| legal-models | 2026-12-09T04:12:26.238023+00:00 | complete | model-run | [Report](legal-models/campaign-20261209T041226Z-26e4ec87-workflow-legal-models-1/README.md) |
| legal-models | 2026-12-09T04:12:26.238023+00:00 | complete | model-run | [Report](legal-models/campaign-20261209T041226Z-26e4ec87-generation-legal-models-1/README.md) |
| legal-models | 2026-12-08T11:17:45.005757+00:00 | complete | score-only | [Report](legal-models/campaign-20261208T111745Z-4b96594c-score-legal-models-1/README.md) |
| legal-models | 2026-12-08T06:29:55.555589+00:00 | complete | model-run | [Report](legal-models/campaign-20261208T062955Z-08b0a5ef-workflow-legal-models-1/README.md) |
| legal-models | 2026-12-08T06:29:55.555589+00:00 | complete | model-run | [Report](legal-models/campaign-20261208T062955Z-08b0a5ef-generation-legal-models-1/README.md) |
| legal-models | 2026-12-08T03:39:40.287432+00:00 | complete | score-only | [Report](legal-models/campaign-20261208T033940Z-b428e5ac-score-legal-models-1/README.md) |
| legal-models | 2026-12-08T02:59:36.224015+00:00 | complete | model-run | [Report](legal-models/campaign-20261208T025936Z-32edacf9-workflow-legal-models-1/README.md) |
| legal-models | 2026-12-08T02:59:36.224015+00:00 | complete | model-run | [Report](legal-models/campaign-20261208T025936Z-32edacf9-generation-legal-models-1/README.md) |
| legal-models | 2026-12-08T01:58:59.317782+00:00 | complete | score-only | [Report](legal-models/campaign-20261208T015859Z-e23b604b-score-legal-models-1/README.md) |
| legal-models | 2026-12-08T01:24:29.276115+00:00 | complete | model-run | [Report](legal-models/campaign-20261208T012429Z-4a817079-workflow-legal-models-1/README.md) |
| legal-models | 2026-12-08T01:24:29.276115+00:00 | complete | model-run | [Report](legal-models/campaign-20261208T012429Z-4a817079-generation-legal-models-1/README.md) |
| legal-models | 2026-12-08T01:23:07.800014+00:00 | complete | score-only | [Report](legal-models/campaign-20261208T012307Z-ee65e112-score-legal-models-1/README.md) |
| legal-models | 2026-12-08T01:00:17.292020+00:00 | complete | model-run | [Report](legal-models/campaign-20261208T010017Z-b10e190d-workflow-legal-models-1/README.md) |
| legal-models | 2026-12-08T01:00:17.292020+00:00 | complete | model-run | [Report](legal-models/campaign-20261208T010017Z-b10e190d-generation-legal-models-1/README.md) |
| legal-models | 2026-12-07T22:01:46.236527+00:00 | complete | score-only | [Report](legal-models/campaign-20261207T220146Z-50666e52-score-legal-models-1/README.md) |
| legal-models | 2026-12-07T19:13:20.424107+00:00 | complete | model-run | [Report](legal-models/campaign-20261207T191320Z-2d0adb91-workflow-legal-models-1/README.md) |
| legal-models | 2026-12-07T19:13:20.424107+00:00 | complete | model-run | [Report](legal-models/campaign-20261207T191320Z-2d0adb91-generation-legal-models-1/README.md) |
| legal-models | 2026-12-07T17:52:17.303760+00:00 | complete | score-only | [Report](legal-models/campaign-20261207T175217Z-8e349a56-score-legal-models-1/README.md) |
| legal-models | 2026-12-07T17:29:26.166135+00:00 | complete | model-run | [Report](legal-models/campaign-20261207T172926Z-e6ad4ebe-workflow-legal-models-1/README.md) |
| legal-models | 2026-12-07T17:29:26.166135+00:00 | complete | model-run | [Report](legal-models/campaign-20261207T172926Z-e6ad4ebe-generation-legal-models-1/README.md) |
| legal-models | 2026-12-07T17:19:59.832766+00:00 | complete | score-only | [Report](legal-models/campaign-20261207T171959Z-4b4cfe34-score-legal-models-1/README.md) |
| legal-models | 2026-12-07T17:01:44.545311+00:00 | complete | model-run | [Report](legal-models/campaign-20261207T170144Z-3beb2bb4-workflow-legal-models-1/README.md) |
| legal-models | 2026-12-07T17:01:44.545311+00:00 | complete | model-run | [Report](legal-models/campaign-20261207T170144Z-3beb2bb4-generation-legal-models-1/README.md) |
| legal-models | 2026-12-07T14:39:01.779472+00:00 | complete | score-only | [Report](legal-models/campaign-20261207T143901Z-59d3a838-score-legal-models-1/README.md) |
| legal-models | 2026-12-07T14:21:01.331196+00:00 | complete | model-run | [Report](legal-models/campaign-20261207T142101Z-aacfc33c-workflow-legal-models-1/README.md) |
| legal-models | 2026-12-07T14:21:01.331196+00:00 | complete | model-run | [Report](legal-models/campaign-20261207T142101Z-aacfc33c-generation-legal-models-1/README.md) |
| legal-models | 2026-12-07T14:15:50.252004+00:00 | complete | score-only | [Report](legal-models/campaign-20261207T141550Z-3ab60495-score-legal-models-1/README.md) |
| legal-models | 2026-12-07T13:57:38.613610+00:00 | complete | model-run | [Report](legal-models/campaign-20261207T135738Z-c3ed9e80-workflow-legal-models-1/README.md) |
| legal-models | 2026-12-07T13:57:38.613610+00:00 | complete | model-run | [Report](legal-models/campaign-20261207T135738Z-c3ed9e80-generation-legal-models-1/README.md) |
| legal-models | 2026-12-07T13:56:53.576892+00:00 | complete | score-only | [Report](legal-models/campaign-20261207T135653Z-141b6d2e-score-legal-models-1/README.md) |
| legal-models | 2026-12-07T13:47:22.216727+00:00 | complete | model-run | [Report](legal-models/campaign-20261207T134722Z-47beb582-workflow-legal-models-1/README.md) |
| legal-models | 2026-12-07T13:47:22.216727+00:00 | complete | model-run | [Report](legal-models/campaign-20261207T134722Z-47beb582-generation-legal-models-1/README.md) |
| legal-models | 2026-12-07T13:18:12.188332+00:00 | complete | score-only | [Report](legal-models/campaign-20261207T131812Z-9d305c94-score-legal-models-1/README.md) |
| legal-models | 2026-12-07T13:11:54.206559+00:00 | complete | model-run | [Report](legal-models/campaign-20261207T131154Z-9012fab1-workflow-legal-models-1/README.md) |
| legal-models | 2026-12-07T13:11:54.206559+00:00 | complete | model-run | [Report](legal-models/campaign-20261207T131154Z-9012fab1-generation-legal-models-1/README.md) |
| legal-models | 2026-12-07T12:56:06.169536+00:00 | complete | score-only | [Report](legal-models/campaign-20261207T125606Z-a649cb66-score-legal-models-1/README.md) |
| legal-models | 2026-12-07T12:49:52.547832+00:00 | complete | model-run | [Report](legal-models/campaign-20261207T124952Z-d65249d5-workflow-legal-models-1/README.md) |
| legal-models | 2026-12-07T12:49:52.547832+00:00 | complete | model-run | [Report](legal-models/campaign-20261207T124952Z-d65249d5-generation-legal-models-1/README.md) |
| legal-models | 2026-12-07T12:49:30.423784+00:00 | complete | score-only | [Report](legal-models/campaign-20261207T124930Z-7782ec3e-score-legal-models-1/README.md) |
| legal-models | 2026-12-07T12:42:57.300869+00:00 | complete | model-run | [Report](legal-models/campaign-20261207T124257Z-1d771b60-workflow-legal-models-1/README.md) |
| legal-models | 2026-12-07T12:42:57.300869+00:00 | complete | model-run | [Report](legal-models/campaign-20261207T124257Z-1d771b60-generation-legal-models-1/README.md) |
| visual-analysis | 2026-12-06T21:48:43.483614+00:00 | complete | False | [Report](visual-analysis/campaign-20261206T214843Z-0827cc34-visualanalysis-visual-analysis-1/README.md) |
| visual-analysis | 2026-12-06T21:47:02.194874+00:00 | complete | False | [Report](visual-analysis/campaign-20261206T214702Z-c9987d16-visualanalysis-visual-analysis-1/README.md) |
| visual-analysis | 2026-12-06T21:42:27.678745+00:00 | complete | False | [Report](visual-analysis/campaign-20261206T214227Z-f8c021be-visualanalysis-visual-analysis-1/README.md) |
| visual-analysis | 2026-12-06T21:41:27.022788+00:00 | complete | False | [Report](visual-analysis/campaign-20261206T214127Z-afd8fbf2-visualanalysis-visual-analysis-1/README.md) |
| visual-analysis | 2026-12-06T21:40:31.988641+00:00 | complete | False | [Report](visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/README.md) |
| summarization | 2026-12-06T21:25:43.448733+00:00 | incomplete | False | [Report](summarization/campaign-20261206T212543Z-00c6af3b-summarization-summarization-1/README.md) |
| categorization | 2026-12-06T21:20:45.087141+00:00 | incomplete | False | [Report](categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-2/README.md) |
| categorization | 2026-12-06T21:20:45.087141+00:00 | incomplete | False | [Report](categorization/campaign-20261206T212045Z-a1db2a18-categorization-categorization-1/README.md) |
| summarization | 2026-12-06T21:15:56.972364+00:00 | incomplete | False | [Report](summarization/campaign-20261206T211556Z-289ef8c4-summarization-summarization-1/README.md) |
| summarization | 2026-12-06T21:12:39.002704+00:00 | complete | False | [Report](summarization/campaign-20261206T211239Z-5aa66d5d-summarization-summarization-1/README.md) |
| summarization | 2026-12-06T21:11:08.347985+00:00 | incomplete | False | [Report](summarization/campaign-20261206T211108Z-472651a2-summarization-summarization-1/README.md) |
| summarization | 2026-12-06T21:07:01.878212+00:00 | incomplete | False | [Report](summarization/campaign-20261206T210701Z-d8fd577f-summarization-summarization-1/README.md) |
| categorization | 2026-12-06T21:04:19.154292+00:00 | complete | False | [Report](categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/README.md) |
| categorization | 2026-12-06T21:04:19.154292+00:00 | complete | False | [Report](categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-1/README.md) |
| categorization | 2026-12-06T21:01:57.237676+00:00 | complete | False | [Report](categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-2/README.md) |
| categorization | 2026-12-06T21:01:57.237676+00:00 | complete | False | [Report](categorization/campaign-20261206T210157Z-2da3a192-categorization-categorization-1/README.md) |
| categorization | 2026-12-06T21:00:27.496514+00:00 | incomplete | False | [Report](categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-2/README.md) |
| categorization | 2026-12-06T21:00:27.496514+00:00 | complete | False | [Report](categorization/campaign-20261206T210027Z-06b11e91-categorization-categorization-1/README.md) |
| categorization | 2026-12-06T20:57:03.211056+00:00 | incomplete | False | [Report](categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-2/README.md) |
| categorization | 2026-12-06T20:57:03.211056+00:00 | complete | False | [Report](categorization/campaign-20261206T205703Z-d6ac5e30-categorization-categorization-1/README.md) |
| embedding-models | 2026-12-06T00:29:45.068290+00:00 | complete | False | [Report](embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/README.md) |
| embedding-models | 2026-12-06T00:02:33.880046+00:00 | complete | False | [Report](embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/README.md) |
| embedding-models | 2026-12-05T23:52:29.183568+00:00 | complete | False | [Report](embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/README.md) |
| embedding-models | 2026-12-05T23:41:45.504642+00:00 | complete | False | [Report](embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/README.md) |
| embedding-models | 2026-12-05T23:35:40.825426+00:00 | complete | False | [Report](embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/README.md) |
| embedding-models | 2026-12-05T23:26:14.109919+00:00 | complete | False | [Report](embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/README.md) |
| embedding-models | 2026-12-05T21:42:10.245386+00:00 | complete | False | [Report](embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/README.md) |
| embedding-models | 2026-12-05T20:10:53.634809+00:00 | complete | False | [Report](embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/README.md) |
| embedding-models | 2026-12-05T19:53:30.238690+00:00 | complete | False | [Report](embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/README.md) |
| embedding-models | 2026-12-05T18:30:22.761130+00:00 | complete | False | [Report](embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/README.md) |
| embedding-models | 2026-12-05T18:21:28.350049+00:00 | complete | False | [Report](embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/README.md) |
| embedding-models | 2026-12-05T18:13:27.704194+00:00 | complete | False | [Report](embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/README.md) |
| embedding-models | 2026-12-05T17:41:32.837882+00:00 | complete | False | [Report](embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/README.md) |
| embedding-models | 2026-12-05T17:26:28.857903+00:00 | complete | False | [Report](embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/README.md) |
| embedding-models | 2026-12-05T17:17:25.631904+00:00 | complete | False | [Report](embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/README.md) |
| embedding-models | 2026-12-05T14:21:54.897739+00:00 | incomplete | False | [Report](embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) |
| embedding-models | 2026-12-05T14:14:53.647338+00:00 | complete | False | [Report](embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/README.md) |
| embedding-models | 2026-12-05T14:07:05.358455+00:00 | complete | False | [Report](embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/README.md) |
| embedding-models | 2026-12-05T13:58:52.473234+00:00 | complete | False | [Report](embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/README.md) |
| decision-models | 2026-12-05T12:16:06.637772+00:00 | complete | False | [Report](decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) |
| model-offloading | 2026-12-05T08:14:29.822537+00:00 | complete | False | [Report](model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/README.md) |
| model-offloading | 2026-12-05T06:39:37.233351+00:00 | complete | False | [Report](model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/README.md) |
| model-offloading | 2026-12-05T06:02:48.925489+00:00 | complete | False | [Report](model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/README.md) |
| model-offloading | 2026-12-04T17:39:15.830608+00:00 | incomplete | False | [Report](model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/README.md) |
| model-offloading | 2026-12-04T16:28:33.876245+00:00 | complete | False | [Report](model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/README.md) |
| model-offloading | 2026-12-04T14:25:52.903589+00:00 | complete | False | [Report](model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/README.md) |
| model-offloading | 2026-12-04T14:03:52.221545+00:00 | complete | False | [Report](model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/README.md) |
| hardware-fit | 2026-12-04T13:45:49.012279+00:00 | incomplete | False | [Report](hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/README.md) |
| hardware-fit | 2026-12-04T13:36:48.124308+00:00 | complete | False | [Report](hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md) |
| transcription | 2026-12-03T10:41:13.668796+00:00 | complete | False | [Report](transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/README.md) |
| visual-analysis | 2026-12-03T10:20:06.514845+00:00 | complete | False | [Report](visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/README.md) |
| visual-analysis | 2026-12-03T10:19:08.547429+00:00 | complete | False | [Report](visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/README.md) |
| categorization | 2026-12-03T04:01:24.353106+00:00 | incomplete | False | [Report](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/README.md) |
| categorization | 2026-12-03T04:01:24.353106+00:00 | complete | False | [Report](categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/README.md) |
| summarization | 2026-12-03T03:58:09.771320+00:00 | incomplete | False | [Report](summarization/campaign-20261203T035809Z-5e044a3c-summarization-summarization-1/README.md) |
| visual-analysis | 2026-12-03T03:57:04.954349+00:00 | complete | False | [Report](visual-analysis/campaign-20261203T035704Z-e2784aeb-visualanalysis-visual-analysis-1/README.md) |
| transcription | 2026-12-02T20:45:12.177427+00:00 | complete | False | [Report](transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/README.md) |
| categorization | 2026-12-02T16:53:37.821670+00:00 | incomplete | False | [Report](categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/README.md) |
| categorization | 2026-12-02T16:53:37.821670+00:00 | complete | False | [Report](categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/README.md) |
| summarization | 2026-12-02T04:07:47.388328+00:00 | incomplete | False | [Report](summarization/campaign-20261202T040747Z-a6df8590-summarization-summarization-1/README.md) |
| visual-analysis | 2026-12-02T03:53:32.567934+00:00 | complete | False | [Report](visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/README.md) |
| hardware-fit | 2026-11-24T23:22:44.997235+00:00 | complete | False | [Report](hardware-fit/campaign-20261124T232244Z-86c68e03-fit-hardware-fit-1/README.md) |
| hardware-fit | 2026-11-24T23:08:11.066043+00:00 | incomplete | False | [Report](hardware-fit/campaign-20261124T230811Z-0fa376ca-fit-hardware-fit-1/README.md) |
| hardware-fit | 2026-11-24T22:52:10.518917+00:00 | complete | False | [Report](hardware-fit/campaign-20261124T225210Z-e801df32-fit-hardware-fit-1/README.md) |
| decision-models | 2026-11-24T22:46:34.923711+00:00 | complete | False | [Report](decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md) |
| decision-models | 2026-11-24T22:41:17.740366+00:00 | complete | False | [Report](decision-models/campaign-20261124T224117Z-ce08f5a6-routing-decision-models-1/README.md) |
| hardware-fit | 2026-11-23T12:06:32.733902+00:00 | complete | False | [Report](hardware-fit/campaign-20261123T120632Z-53d7833d-fit-hardware-fit-1/README.md) |
| model-offloading | 2026-11-23T10:47:21.531863+00:00 | complete | False | [Report](model-offloading/campaign-20261123T104721Z-e2a3aa26-offload-model-offloading-1/README.md) |
| hardware-fit | 2026-11-23T06:04:54.502356+00:00 | complete | False | [Report](hardware-fit/campaign-20261123T060454Z-d3e0de27-fit-hardware-fit-1/README.md) |
| hardware-fit | 2026-11-23T06:01:20.669483+00:00 | complete | False | [Report](hardware-fit/campaign-20261123T060120Z-252fece8-fit-hardware-fit-1/README.md) |
| model-offloading | 2026-11-22T14:37:02.810790+00:00 | complete | False | [Report](model-offloading/campaign-20261122T143702Z-f61498fb-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-22T12:48:04.925010+00:00 | complete | False | [Report](model-offloading/campaign-20261122T124804Z-80069b0a-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-22T12:21:21.407264+00:00 | complete | False | [Report](model-offloading/campaign-20261122T122121Z-ad75034c-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-22T10:10:18.265305+00:00 | complete | False | [Report](model-offloading/campaign-20261122T101018Z-e2ea6a6f-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-22T09:47:09.688631+00:00 | complete | False | [Report](model-offloading/campaign-20261122T094709Z-cbbdfa68-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-22T09:24:00.424942+00:00 | complete | False | [Report](model-offloading/campaign-20261122T092400Z-30894afc-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-22T09:00:27.097149+00:00 | complete | False | [Report](model-offloading/campaign-20261122T090027Z-2fbb4fe0-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-22T08:39:21.689539+00:00 | complete | False | [Report](model-offloading/campaign-20261122T083921Z-1f20982a-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-22T08:09:15.198976+00:00 | complete | False | [Report](model-offloading/campaign-20261122T080915Z-a8f825b0-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-22T05:19:19.283193+00:00 | complete | False | [Report](model-offloading/campaign-20261122T051919Z-18802dd7-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-22T03:52:37.115669+00:00 | complete | False | [Report](model-offloading/campaign-20261122T035237Z-c1de26ec-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-22T03:01:32.201045+00:00 | complete | False | [Report](model-offloading/campaign-20261122T030132Z-4cfa054c-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-22T01:22:51.901483+00:00 | complete | False | [Report](model-offloading/campaign-20261122T012251Z-02ce34e6-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-22T01:07:25.413237+00:00 | complete | False | [Report](model-offloading/campaign-20261122T010725Z-569a049b-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-22T00:48:54.495143+00:00 | complete | False | [Report](model-offloading/campaign-20261122T004854Z-df06d9cb-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-22T00:33:48.737507+00:00 | complete | False | [Report](model-offloading/campaign-20261122T003348Z-8d8d894b-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-22T00:17:56.525316+00:00 | complete | False | [Report](model-offloading/campaign-20261122T001756Z-e1adff6b-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-18T12:06:58.177136+00:00 | complete | False | [Report](model-offloading/campaign-20261118T120658Z-2f4fa5af-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-18T09:18:47.453461+00:00 | complete | False | [Report](model-offloading/campaign-20261118T091847Z-e5ed63b4-offload-model-offloading-1/README.md) |
| legal-models | 2026-11-18T07:17:04.491102+00:00 | complete | score-only | [Report](legal-benchmark/campaign-20261118T071704Z-9ee36cc3-score-legal-benchmark-1/README.md) |
| legal-models | 2026-11-18T06:48:54.008458+00:00 | complete | model-run | [Report](legal-benchmark/campaign-20261118T064854Z-6746b621-workflow-legal-benchmark-1/README.md) |
| legal-models | 2026-11-18T06:48:54.008458+00:00 | complete | model-run | [Report](legal-benchmark/campaign-20261118T064854Z-6746b621-generation-legal-benchmark-1/README.md) |
| legal-models | 2026-11-18T06:48:54.008458+00:00 | complete | fixture | [Report](legal-benchmark/campaign-20261118T064854Z-6746b621-retrieval-legal-benchmark-1/README.md) |
| decision-models | 2026-11-18T05:10:19.056084+00:00 | complete | False | [Report](llm-routing/campaign-20261118T051019Z-d72bad77-routing-llm-routing-1/README.md) |
| model-offloading | 2026-11-18T05:04:51.044818+00:00 | incomplete | False | [Report](model-offloading/campaign-20261118T050451Z-60d1fe39-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-18T01:48:08.266672+00:00 | incomplete | False | [Report](model-offloading/campaign-20261118T014808Z-cc8eec8c-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-17T22:09:44.960621+00:00 | complete | False | [Report](model-offloading/campaign-20261117T220944Z-fb65881a-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-17T21:37:17.798254+00:00 | complete | False | [Report](model-offloading/campaign-20261117T213717Z-0797f5e5-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-17T21:03:08.664966+00:00 | complete | False | [Report](model-offloading/campaign-20261117T210308Z-f839a69f-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-17T20:27:20.288013+00:00 | complete | False | [Report](model-offloading/campaign-20261117T202720Z-89dcd579-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-17T19:50:01.642107+00:00 | complete | False | [Report](model-offloading/campaign-20261117T195001Z-d94a644a-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-17T15:25:29.656314+00:00 | complete | False | [Report](model-offloading/campaign-20261117T152529Z-a4c8f742-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-17T10:16:36.611138+00:00 | complete | False | [Report](model-offloading/campaign-20261117T101636Z-6ef57688-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-17T08:03:18.282801+00:00 | complete | False | [Report](model-offloading/campaign-20261117T080318Z-29021cec-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-17T07:37:53.627878+00:00 | complete | False | [Report](model-offloading/campaign-20261117T073753Z-bee9d8ce-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-17T07:05:52.741538+00:00 | complete | False | [Report](model-offloading/campaign-20261117T070552Z-eb1d47f8-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-17T06:46:06.438005+00:00 | complete | False | [Report](model-offloading/campaign-20261117T064606Z-ca04bbea-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-17T06:17:20.323277+00:00 | complete | False | [Report](model-offloading/campaign-20261117T061720Z-22ef705a-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-17T05:29:08.767878+00:00 | complete | False | [Report](model-offloading/campaign-20261117T052908Z-16a250ab-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-17T04:47:26.017294+00:00 | complete | False | [Report](model-offloading/campaign-20261117T044726Z-01d2a5a1-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-17T04:38:57.176908+00:00 | complete | False | [Report](model-offloading/campaign-20261117T043857Z-d2cbbd81-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-16T20:10:01.097584+00:00 | complete | False | [Report](model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-16T13:32:13.817510+00:00 | complete | False | [Report](model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-16T08:06:05.272633+00:00 | incomplete | False | [Report](model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-16T02:50:21.753757+00:00 | complete | False | [Report](model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-15T23:02:00.194999+00:00 | complete | False | [Report](model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-15T22:24:22.141203+00:00 | complete | False | [Report](model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-15T21:52:31.111711+00:00 | complete | False | [Report](model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-15T21:05:03.224807+00:00 | complete | False | [Report](model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-15T20:15:25.393388+00:00 | complete | False | [Report](model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-15T19:38:35.149051+00:00 | complete | False | [Report](model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-15T18:49:31.853876+00:00 | complete | False | [Report](model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-15T18:00:32.957722+00:00 | complete | False | [Report](model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-15T17:29:56.449469+00:00 | complete | False | [Report](model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-15T16:40:43.760423+00:00 | complete | False | [Report](model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-15T16:11:12.164523+00:00 | incomplete | False | [Report](model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-15T14:36:06.640631+00:00 | complete | False | [Report](model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-15T14:02:13.970774+00:00 | complete | False | [Report](model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1/README.md) |
| legal-models | 2026-11-15T14:00:33.662753+00:00 | complete | score-only | [Report](legal-benchmark/campaign-20261115T140033Z-ed2177f1-score-legal-benchmark-1/README.md) |
| legal-models | 2026-11-15T13:37:29.207211+00:00 | complete | model-run | [Report](legal-benchmark/campaign-20261115T133729Z-ff84f63f-workflow-legal-benchmark-1/README.md) |
| legal-models | 2026-11-15T13:37:29.207211+00:00 | complete | model-run | [Report](legal-benchmark/campaign-20261115T133729Z-ff84f63f-generation-legal-benchmark-1/README.md) |
| legal-models | 2026-11-15T13:37:29.207211+00:00 | complete | fixture | [Report](legal-benchmark/campaign-20261115T133729Z-ff84f63f-retrieval-legal-benchmark-1/README.md) |
| decision-models | 2026-11-15T13:04:20.975155+00:00 | complete | False | [Report](llm-routing/campaign-20261115T130420Z-a4e6c761-routing-llm-routing-1/README.md) |
| model-offloading | 2026-11-11T11:02:34.257275+00:00 | incomplete | False | [Report](model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-10T19:41:47.897604+00:00 | incomplete | False | [Report](model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-10T14:26:45.241321+00:00 | complete | False | [Report](model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-10T13:07:29.736928+00:00 | complete | False | [Report](model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-10T12:23:14.550777+00:00 | complete | False | [Report](model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-10T11:36:59.213334+00:00 | complete | False | [Report](model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-10T11:13:00.463564+00:00 | complete | False | [Report](model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-10T10:27:03.750807+00:00 | complete | False | [Report](model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-10T09:45:56.493890+00:00 | complete | False | [Report](model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-10T08:34:34.409387+00:00 | complete | False | [Report](model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-10T01:40:22.002998+00:00 | complete | False | [Report](model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-09T18:48:09.860085+00:00 | complete | False | [Report](model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-09T18:02:47.256496+00:00 | complete | False | [Report](model-offloading/campaign-20261109T180247Z-c38f462b-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-09T17:49:15.300387+00:00 | complete | False | [Report](model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-09T17:14:30.068263+00:00 | complete | False | [Report](model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-09T15:43:41.594209+00:00 | incomplete | False | [Report](model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-09T14:52:55.092230+00:00 | complete | False | [Report](model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-09T11:12:25.555879+00:00 | complete | False | [Report](model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-08T14:06:51.610167+00:00 | complete | False | [Report](model-offloading/campaign-20261108T140651Z-a0b0cfdf-offload-model-offloading-1/README.md) |
| model-offloading | 2026-11-08T03:57:38.117849+00:00 | complete | False | [Report](model-offloading/campaign-20261108T035738Z-332b0246-offload-model-offloading-1/README.md) |
| decision-models | 2026-11-08T03:57:38.117849+00:00 | complete | False | [Report](llm-routing/campaign-20261108T035738Z-332b0246-routing-llm-routing-1/README.md) |
| model-offloading | 2026-11-08T03:53:31.395544+00:00 | incomplete | False | [Report](model-offloading/campaign-20261108T035331Z-833eafe8-offload-model-offloading-1/README.md) |
| decision-models | 2026-11-08T01:38:14.202071+00:00 | complete | True | [Report](llm-routing/campaign-20261108T013814Z-7ff2610d-routing-llm-routing-1/README.md) |

<!-- results-list:end -->
