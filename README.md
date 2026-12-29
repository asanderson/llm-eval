# llm-eval

## Overview

`llm-eval` helps you choose a **self-hosted model, inference server and settings** for your workload, hardware and operating system. Compare answer quality first. Among setups that meet your accuracy target, compare response time, throughput and memory use. Each published report includes the configuration, scores and measurements needed to reproduce the comparison.

The reference machine is an MSI Raider 18 HX AI with an NVIDIA RTX 5090 Laptop GPU (24 GiB of VRAM) and 64 GiB of system RAM. You can run the same experiments on another machine using its own hardware profile. [Run an experiment](docs/RUN_AN_EXPERIMENT.md) · [Contribute hardware results](docs/HARDWARE_PARTICIPATION.md)

<!-- overview-status:start -->

**Latest published results (2026-12-24 UTC).** The archive contains 2245 jobs across 9 experiments in 1115 reports. [Latest report](docs/results/visual-analysis/campaign-20261224T032414Z-aa1b3092-visualanalysis-visual-analysis-1/README.md)

**Raider coverage** · [Native Windows (1316 jobs)](#runs-raider-windows) · [WSL2 (924 jobs)](#runs-raider-wsl) · [Native Ubuntu (1 synthetic fixture)](#runs-raider-ubuntu)

<!-- overview-status:end -->

[![Two ways to use llm-eval. Run a fixture to check the workflow, or compare answers on your hardware and measure speed once a setup meets your quality target.](diagrams/reader-guide/choose-a-path.png)](docs/VISUAL_GUIDE.md)

## Contents

| README section | Related guides |
|---|---|
| [Overview](#overview) | [How to compare setups](docs/METHODOLOGY.md) · [Hardware configurations](docs/HARDWARE.md) · [NVIDIA GPU research](docs/research/nvidia/README.md) · [Model catalog](docs/MODELS.md) · [Server compatibility](docs/PLATFORMS.md) |
| [Experiment summaries](#experiments) | [Test data and scoring](docs/TEST_DATA.md) · [Visual guide](docs/VISUAL_GUIDE.md) · [Add an experiment](docs/NEW_EXPERIMENT.md) |
| [Measured results](#measured-results) | [Top five by experiment and hardware](docs/RANKINGS.md) · [Settings and evidence](docs/results/index/recommended/README.md) · [Results index](docs/results/index/README.md) |
| [Hardware research](docs/research/) | [NVIDIA vs. Apple GPU research](docs/research/nvidia-vs-apple/README.md) · Model size, throughput, cost and availability |
| [Start here](#start-here) | [Run an experiment](docs/RUN_AN_EXPERIMENT.md) · [Check readiness](docs/READINESS.md) · [Run or resume a campaign](docs/CAMPAIGNS.md) · [Reproduce a run](docs/REPRODUCE.md) |
| [Experiment results](#experiment-results) | [Report archive](docs/results/README.md) · [Generate and publish reports](docs/RESULTS.md) · [Contribute hardware results](docs/HARDWARE_PARTICIPATION.md) |
| [Documentation](#documentation) | [Validation](docs/VALIDATION.md) · [Security](docs/SECURITY.md) · [Workflows](docs/WORKFLOWS.md) · [Documentation roadmap](docs/DOCUMENTATION_REVIEW.md) · [Apple GPU research](docs/research/apple/README.md) |

<details><summary>Individual experiments, models, servers and operating systems</summary>

| Topic | Documents |
|---|---|
| [Experiments](#experiments) | [Categorization](experiments/categorization/README.md) · [Code generation](experiments/code-generation/README.md) · [Decision models](experiments/decision-models/README.md) · [Embedding models](experiments/embedding-models/README.md) · [Entity recognition](experiments/entity-recognition/README.md) · [Financial analysis](experiments/financial-analysis/README.md) · [Hardware fit](experiments/hardware-fit/README.md) · [Legal models](experiments/legal-models/README.md) ([walkthrough](docs/LEGAL_MODELS_WALKTHROUGH.md)) · [Model offloading](experiments/model-offloading/README.md) · [Summarization](experiments/summarization/README.md) · [Tool use](experiments/tool-use/README.md) · [Transcription](experiments/transcription/README.md) · [Visual analysis](experiments/visual-analysis/README.md) · [Add a new experiment](docs/NEW_EXPERIMENT.md) |
| Models | [Model catalog](docs/MODELS.md) · [Model origins and US models](docs/MODELS.md#model-origins) · [Candidate models from Ollama, Hugging Face and LM Studio](docs/MODEL_CANDIDATES.md) · [LiveBench integration](docs/LIVEBENCH.md) · [Nightly model discovery](docs/MODEL_DISCOVERY.md) · catalogs: [models](catalog/models.json), [artifact pins](catalog/model-artifacts.json), [origins](catalog/model-origins.json) |
| Model platforms | [Setup and compatibility of every platform](docs/PLATFORMS.md): [Ollama](docs/PLATFORMS.md#ollama) · [LM Studio](docs/PLATFORMS.md#lm-studio) · [KoboldCpp](docs/PLATFORMS.md#koboldcpp) · [llama.cpp and ik_llama.cpp](docs/PLATFORMS.md#llamacpp-and-ik_llamacpp) · [KTransformers](docs/PLATFORMS.md#ktransformers) · [vLLM](docs/PLATFORMS.md#vllm) · [SGLang](docs/PLATFORMS.md#sglang) · [Hugging Face Accelerate](docs/PLATFORMS.md#hugging-face-accelerate) · [AirLLM](docs/PLATFORMS.md#airllm) · [Strata](docs/PLATFORMS.md#strata) |
| Hardware configurations | [Hardware configurations](docs/HARDWARE.md): [raider-windows](docs/HARDWARE.md#raider-windows) · [raider-wsl](docs/HARDWARE.md#raider-wsl) · [raider-ubuntu](docs/HARDWARE.md#raider-ubuntu) |
| Walkthroughs | [Native Windows 11](docs/WINDOWS_RAIDER_WALKTHROUGH.md) · [WSL2 with Ubuntu](docs/WSL_RAIDER_WALKTHROUGH.md) · [Native Ubuntu](docs/UBUNTU_RAIDER_WALKTHROUGH.md) |

</details>

## Experiments

Choose an experiment to read its protocol. Select a count under **Published jobs** to see the run history, including failures. **Top 5** opens the rankings for each tested environment or explains why a ranking is unavailable.

<!-- experiment-guide:start -->

| Experiment | Summary | Published jobs | Rankings |
|---|---|---|---|
| [Categorization](experiments/categorization/README.md) | Does the model assign the right labels? Exact accuracy checks the entire label set. Macro-F1 gives each class equal weight. | [874 runs](docs/results/index/experiment/categorization.md) | [Top 5](docs/RANKINGS.md#categorization) |
| [Code generation](experiments/code-generation/README.md) | Does the program pass its hidden tests? Models in each size tier write Python functions for static checks and testing in isolated containers. | No published jobs | [Top 5](docs/RANKINGS.md#code-generation) |
| [Decision models](experiments/decision-models/README.md) | Which model should handle a request? Decision runs score the router’s choice. Live runs also assess the final answer, latency and cost. | [1 fixture, 76 runs](docs/results/index/experiment/decision-models.md) | [Top 5](docs/RANKINGS.md#decision-models) |
| [Embedding models](experiments/embedding-models/README.md) | Does a search return relevant passages near the top? The test scores the first ten results and measures query embedding time and indexing speed. | [147 runs](docs/results/index/experiment/embedding-models.md) | [Top 5](docs/RANKINGS.md#embedding-models) |
| [Entity recognition](experiments/entity-recognition/README.md) | Does the model find every named entity and give it the right type? A mention counts only when its text and its type are right. Micro-F1 pools the mentions of all texts. | No published jobs | [Top 5](docs/RANKINGS.md#entity-recognition) |
| [Financial analysis](experiments/financial-analysis/README.md) | Does the model answer questions about a report’s tables and text correctly? The test covers numbers, yes-or-no answers, text answers and questions that the report cannot answer. | No published jobs | [Top 5](docs/RANKINGS.md#financial-analysis) |
| [Hardware fit](experiments/hardware-fit/README.md) | Can the model stay in GPU memory? The test checks placement, free GPU memory and answer quality at each input length tested. | [4 projections, 85 runs](docs/results/index/experiment/hardware-fit.md) | [Top 5](docs/RANKINGS.md#hardware-fit) |
| [Legal models](experiments/legal-models/README.md) | Can the model draft a supported memo from fictional case files? Automated checks flag critical errors and citation problems for human review. | [2 fixtures, 74 measured runs, 37 rescores](docs/results/index/experiment/legal-models.md) | [Top 5](docs/RANKINGS.md#legal-models) |
| [Model offloading](experiments/model-offloading/README.md) | How well do models larger than GPU memory run? Compare answer quality, speed and memory use as the server splits weights between GPU and system RAM. | [311 runs](docs/results/index/experiment/model-offloading.md) | [Top 5](docs/RANKINGS.md#model-offloading) |
| [Summarization](experiments/summarization/README.md) | Does the summary preserve key facts? Checks cover key phrases, citation IDs and length. Human review catches errors these checks can miss. | [401 runs](docs/results/index/experiment/summarization.md) | [Top 5](docs/RANKINGS.md#summarization) |
| [Tool use](experiments/tool-use/README.md) | Does the model call the right tool and finish the task? Scripted tasks on simulated tools score the final state and the answer. Server protocol checks are reported apart from model scores. | No published jobs | [Top 5](docs/RANKINGS.md#tool-use) |
| [Transcription](experiments/transcription/README.md) | How accurately and quickly does the model transcribe speech? Compare word error rate and processing time relative to the recording length. | [11 runs](docs/results/index/experiment/transcription.md) | [Top 5](docs/RANKINGS.md#transcription) |
| [Visual analysis](experiments/visual-analysis/README.md) | Can the model read images and follow a sequence of frames? The test scores complete answers, individual fields and response format separately. | [222 runs](docs/results/index/experiment/visual-analysis.md) | [Top 5](docs/RANKINGS.md#visual-analysis) |

<!-- experiment-guide:end -->

A fixture checks that the software works. For evidence that a model ran on a particular machine, see its measured runs and the [hardware validation criteria](docs/VALIDATION.md).

<a id="executive-summary"></a>

## Measured results

<!-- summary-recommended:start -->

### What ran on this hardware?

Choose an experiment for its **top five**, or a cell for the settings and reports on that host. Fractions count **successful model jobs / attempted model jobs**, including reruns. Success means the job ran. Check the task scores before choosing a setup. The parentheses after a fraction give the cause of each failed job, by its measured requests: `cap` for replies cut at the output cap (invalid, finish reason `length`), `invalid` for complete replies in the wrong format, `cap+invalid` for both, `errors` for at least one request that ended in an error or is missing, and `other` for a job whose published request rows show no cause: it failed outside its measured requests, or its report publishes no request rows. Each failed job counts once, and one with a request error counts under `errors` whatever its other replies were. A dash means no publication. Other evidence is counted separately.

| Experiment | <a id="runs-raider-ubuntu"></a>[raider-ubuntu](docs/results/index/hardware/raider-ubuntu.md) | <a id="runs-raider-windows"></a>[raider-windows](docs/results/index/hardware/raider-windows.md) | <a id="runs-raider-windows-20-layers"></a>[raider-windows-20-layers](docs/results/index/hardware/raider-windows-20-layers.md) | <a id="runs-raider-windows-32-layers"></a>[raider-windows-32-layers](docs/results/index/hardware/raider-windows-32-layers.md) | <a id="runs-raider-wsl"></a>[raider-wsl](docs/results/index/hardware/raider-wsl.md) | <a id="runs-raider-wsl-20-layers"></a>[raider-wsl-20-layers](docs/results/index/hardware/raider-wsl-20-layers.md) | <a id="runs-raider-wsl-32-layers"></a>[raider-wsl-32-layers](docs/results/index/hardware/raider-wsl-32-layers.md) |
|---|---|---|---|---|---|---|---|
| [Categorization](docs/RANKINGS.md#categorization) | — | <a id="runs-raider-windows-categorization"></a>[269/456 (117 cap · 48 invalid · 18 cap+invalid · 4 other)](docs/results/index/recommended/raider-windows/categorization.md) | — | — | <a id="runs-raider-wsl-categorization"></a>[239/418 (107 cap · 41 invalid · 16 cap+invalid · 8 errors · 7 other)](docs/results/index/recommended/raider-wsl/categorization.md) | — | — |
| [Code generation](docs/RANKINGS.md#code-generation) | — | — | — | — | — | — | — |
| [Decision models](docs/RANKINGS.md#decision-models) | <a id="runs-raider-ubuntu-decision-models"></a>[1 fixture](docs/results/index/recommended/raider-ubuntu/decision-models.md) | <a id="runs-raider-windows-decision-models"></a>[34/34](docs/results/index/recommended/raider-windows/decision-models.md) | — | — | <a id="runs-raider-wsl-decision-models"></a>[42/42](docs/results/index/recommended/raider-wsl/decision-models.md) | — | — |
| [Embedding models](docs/RANKINGS.md#embedding-models) | — | <a id="runs-raider-windows-embedding-models"></a>[146/147 (1 other)](docs/results/index/recommended/raider-windows/embedding-models.md) | — | — | — | — | — |
| [Entity recognition](docs/RANKINGS.md#entity-recognition) | — | — | — | — | — | — | — |
| [Financial analysis](docs/RANKINGS.md#financial-analysis) | — | — | — | — | — | — | — |
| [Hardware fit](docs/RANKINGS.md#hardware-fit) | — | <a id="runs-raider-windows-hardware-fit"></a>[35/41 (6 other) · 1 projection](docs/results/index/recommended/raider-windows/hardware-fit.md) | — | — | <a id="runs-raider-wsl-hardware-fit"></a>[40/44 (1 errors · 3 other) · 3 projections](docs/results/index/recommended/raider-wsl/hardware-fit.md) | — | — |
| [Legal models](docs/RANKINGS.md#legal-models) | — | <a id="runs-raider-windows-legal-models"></a>[72/72 · 1 fixture · 36 rescores](docs/results/index/recommended/raider-windows/legal-models.md) | — | — | <a id="runs-raider-wsl-legal-models"></a>[2/2 · 1 fixture · 1 rescore](docs/results/index/recommended/raider-wsl/legal-models.md) | — | — |
| [Model offloading](docs/RANKINGS.md#model-offloading) | — | <a id="runs-raider-windows-model-offloading"></a>[186/193 (1 errors · 6 other)](docs/results/index/recommended/raider-windows/model-offloading.md) | <a id="runs-raider-windows-20-layers-model-offloading"></a>[1/1](docs/results/index/recommended/raider-windows-20-layers/model-offloading.md) | <a id="runs-raider-windows-32-layers-model-offloading"></a>[1/1](docs/results/index/recommended/raider-windows-32-layers/model-offloading.md) | <a id="runs-raider-wsl-model-offloading"></a>[112/114 (2 other)](docs/results/index/recommended/raider-wsl/model-offloading.md) | <a id="runs-raider-wsl-20-layers-model-offloading"></a>[1/1](docs/results/index/recommended/raider-wsl-20-layers/model-offloading.md) | <a id="runs-raider-wsl-32-layers-model-offloading"></a>[1/1](docs/results/index/recommended/raider-wsl-32-layers/model-offloading.md) |
| [Summarization](docs/RANKINGS.md#summarization) | — | <a id="runs-raider-windows-summarization"></a>[119/210 (24 cap · 50 invalid · 15 cap+invalid · 1 errors · 1 other)](docs/results/index/recommended/raider-windows/summarization.md) | — | — | <a id="runs-raider-wsl-summarization"></a>[107/191 (22 cap · 42 invalid · 18 cap+invalid · 2 other)](docs/results/index/recommended/raider-wsl/summarization.md) | — | — |
| [Tool use](docs/RANKINGS.md#tool-use) | — | — | — | — | — | — | — |
| [Transcription](docs/RANKINGS.md#transcription) | — | <a id="runs-raider-windows-transcription"></a>[6/6](docs/results/index/recommended/raider-windows/transcription.md) | — | — | <a id="runs-raider-wsl-transcription"></a>[5/5](docs/results/index/recommended/raider-wsl/transcription.md) | — | — |
| [Visual analysis](docs/RANKINGS.md#visual-analysis) | — | <a id="runs-raider-windows-visual-analysis"></a>[119/119](docs/results/index/recommended/raider-windows/visual-analysis.md) | — | — | <a id="runs-raider-wsl-visual-analysis"></a>[102/103 (1 errors)](docs/results/index/recommended/raider-wsl/visual-analysis.md) | — | — |

**Human review is pending** in 111 published legal jobs on fictional matters. See the [review denominators](docs/results/index/recommended/raider-windows/legal-models.md#legal-evaluation).

[Every job, including failures](docs/results/README.md#what-ran-on-this-hardware) · [Evidence and reproduction](docs/results/index/recommended/README.md) · [Browse by model or server](docs/results/index/README.md)

<!-- summary-recommended:end -->

## Start here

- **Choosing a local model?** Start with the [measured results](#measured-results) and check which runtime, prompt length and hardware were tested.
- **Running a test?** [Reproduce a published run](docs/REPRODUCE.md) or [contribute a result on another machine](docs/HARDWARE_PARTICIPATION.md).
- **Comparing results?** Open the [matched settings and download links](docs/results/index/recommended/README.md), or browse [individual runs by model or date](docs/results/index/README.md).

Run the [readiness checker](docs/READINESS.md) on the test host to find missing tools/libraries and install supported prerequisites after prompting: `powershell -NoProfile -File .\scripts\readiness.ps1` on native Windows, or `bash scripts/readiness.sh` on Ubuntu/WSL. Use `--check-only` for an audit or `--campaign FILE` to derive requirements from your experiments.

For a complete combined model-offloading and decision-models campaign on the MSI Raider, choose your OS. Each walkthrough covers installation, model preparation, plan, setup, run, status, resume, reports and results PRs, with labeled example output.

| Platform | Walkthrough | Campaign files |
|---|---|---|
| Native Windows 11 | [PowerShell](docs/WINDOWS_RAIDER_WALKTHROUGH.md) | [raider-windows](configs/examples/raider-windows/) |
| WSL2 / Ubuntu 26.04 | [Bash with Windows host preparation](docs/WSL_RAIDER_WALKTHROUGH.md) | [raider-wsl](configs/examples/raider-wsl/) |
| Native Ubuntu 26.04 | [Bash](docs/UBUNTU_RAIDER_WALKTHROUGH.md) | [raider-ubuntu](configs/examples/raider-ubuntu/) |

```bash
python -m pip install -e ".[telemetry,reporting]"
python -m llm_eval experiments list
python -m llm_eval plan --campaign campaigns/routing-smoke.json
python -m llm_eval run --campaign campaigns/routing-smoke.json
```

The smoke campaign is a labeled synthetic decision-models fixture: a keyword category router, no model. It runs without model downloads or paid API calls and generates a local report. It does not publish a PR.

For the campaign wizard:

```bash
python scripts/setup.py --interactive
python scripts/run.py --interactive
```

For real experiments, copy and complete the [combined campaign example](campaigns/offload-and-routing.example.json), hardware inventory and experiment cases in `configs/local/`. The example enables automatic results PRs. For a local trial, set `reporting.publish.mode` to `none` and check the plan before running it.

```bash
llm-eval plan --campaign configs/local/campaign.json
llm-eval setup --campaign configs/local/campaign.json
llm-eval run --campaign configs/local/campaign.json --max-parallel-jobs 1
llm-eval status --campaign-dir results/campaign-EXAMPLE
# Only after an interruption, using the directory printed by run
llm-eval resume --campaign-dir results/campaign-EXAMPLE
```

For separate machines you can choose `--max-parallel-jobs 2` in the run command. Windows and WSL on the same laptop share one resource identity, so isolated measurements run serially. Separate boot environments are resumed in their respective OS sessions. The harness does not reboot machines.

![Campaign architecture](diagrams/campaign-architecture.png)

## Experiment results

The [results documentation](docs/results/README.md) contains reviewed experiment reports, raw measurement exports, JSON/CSV summaries and embedded PNG charts. For a local run with automatic publication disabled, first inspect the report and preview the proposed files. [Publication and review](docs/RESULTS.md) covers the separate authorization requirements for legal results.

```bash
llm-eval publish-results --input results/campaign-EXAMPLE/experiments/EXPERIMENT_RUN/report --dry-run
```

Check the preview for sensitive inputs, licensing restrictions and missing jobs. Follow the [results PR instructions](docs/RESULTS.md#automatic-publication) for eligible runs.

## Documentation

Use [Contents](#contents) for the main guides and [the visual guide](docs/VISUAL_GUIDE.md) for worked examples. The [legal models walkthrough](docs/LEGAL_MODELS_WALKTHROUGH.md) covers offload calibration, the locked serving profile, routing calibration and replay, the frozen legal evaluation and the local report.

Existing `llm-eval run --config FILE`, `scripts/run.py --config FILE`, and platform/OS wrappers remain supported. Their original installation and local-inference defaults remain in place. Source, workloads and experiment settings must be pinned for meaningful comparisons.
