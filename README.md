# llm-eval

## Overview

`llm-eval` helps you choose which language model to self-host on your hardware and which inference engine and settings to use. Start with how accurately each setup handles your workload. Among the setups that meet your quality target, compare response time, throughput, and memory use. Published reports include the configuration, scores, and raw measurements so you can reproduce the comparison.

The reference machine is an MSI Raider 18 HX AI with an NVIDIA RTX 5090 Laptop GPU (24 GiB of VRAM) and 64 GiB of system RAM. You can run the same experiments on another machine using its own hardware profile. [Run an experiment](docs/RUN_AN_EXPERIMENT.md) · [Contribute hardware results](docs/HARDWARE_PARTICIPATION.md)

<!-- overview-status:start -->

**Latest published results (2026-12-10 UTC).** The archive contains 752 jobs across 9 experiments in 359 reports. [Latest report](docs/results/summarization/campaign-20261210T235810Z-dd2a93c4-summarization-summarization-1/README.md)

**Raider coverage** · [Native Windows (658 jobs)](#runs-raider-windows) · [WSL2 (93 jobs)](#runs-raider-wsl) · [Native Ubuntu (1 synthetic fixture)](#runs-raider-ubuntu)

<!-- overview-status:end -->

[![Two ways to use llm-eval. Run a fixture to check the workflow, or compare answers on your hardware and measure speed once a setup meets your quality target.](diagrams/reader-guide/choose-a-path.png)](docs/VISUAL_GUIDE.md)

## Contents

[Choose a setup](#measured-results) · [Reproduce a run](docs/REPRODUCE.md) · [Understand the method](docs/METHODOLOGY.md) · [Run an experiment](#start-here)

<details><summary>All guides, platforms and reference material</summary>

| Topic | Documents |
|---|---|
| [Experiments](#experiments) | [Categorization](experiments/categorization/README.md) · [Code generation](experiments/code-generation/README.md) · [Decision models](experiments/decision-models/README.md) · [Embedding models](experiments/embedding-models/README.md) · [Hardware fit](experiments/hardware-fit/README.md) · [Legal models](experiments/legal-models/README.md) ([walkthrough](docs/LEGAL_MODELS_WALKTHROUGH.md)) · [Model offloading](experiments/model-offloading/README.md) · [Summarization](experiments/summarization/README.md) · [Transcription](experiments/transcription/README.md) · [Visual analysis](experiments/visual-analysis/README.md) · [Add a new experiment](docs/NEW_EXPERIMENT.md) |
| Summary | [Measured results](#measured-results) by hardware, workload and runtime |
| Models | [Model catalog](docs/MODELS.md) · [Model origins and US models](docs/MODELS.md#model-origins) · [Candidate models from Ollama, Hugging Face and LM Studio](docs/MODEL_CANDIDATES.md) · [LiveBench integration](docs/LIVEBENCH.md) · [Nightly model discovery](docs/MODEL_DISCOVERY.md) · catalogs: [models](catalog/models.json), [artifact pins](catalog/model-artifacts.json), [origins](catalog/model-origins.json) |
| Model platforms | [Setup and compatibility of every platform](docs/PLATFORMS.md): [Ollama](docs/PLATFORMS.md#ollama) · [LM Studio](docs/PLATFORMS.md#lm-studio) · [KoboldCpp](docs/PLATFORMS.md#koboldcpp) · [llama.cpp and ik_llama.cpp](docs/PLATFORMS.md#llamacpp-and-ik_llamacpp) · [KTransformers](docs/PLATFORMS.md#ktransformers) · [vLLM](docs/PLATFORMS.md#vllm) · [SGLang](docs/PLATFORMS.md#sglang) · [Hugging Face Accelerate](docs/PLATFORMS.md#hugging-face-accelerate) · [AirLLM](docs/PLATFORMS.md#airllm) · [Strata](docs/PLATFORMS.md#strata) |
| Hardware configurations | [Hardware configurations](docs/HARDWARE.md): [raider-windows](docs/HARDWARE.md#raider-windows) · [raider-wsl](docs/HARDWARE.md#raider-wsl) · [raider-ubuntu](docs/HARDWARE.md#raider-ubuntu) |
| [Running experiments](#start-here) | [Readiness checker](docs/READINESS.md) · [Campaigns, inventories, SSH and recovery](docs/CAMPAIGNS.md) · walkthroughs for [native Windows 11](docs/WINDOWS_RAIDER_WALKTHROUGH.md), [WSL2 / Ubuntu 26.04](docs/WSL_RAIDER_WALKTHROUGH.md) and [native Ubuntu 26.04](docs/UBUNTU_RAIDER_WALKTHROUGH.md) · [Original platform workflows](docs/WORKFLOWS.md) |
| Results | [Top 5 by experiment and hardware](docs/RANKINGS.md) · [Experiment results](docs/results/README.md) · [Results index](docs/results/index/README.md) · [Setup evidence](docs/results/index/recommended/README.md) · [Report generation and results pull requests](docs/RESULTS.md) |
| Reference | [Methodology](docs/METHODOLOGY.md) · [Validation record](docs/VALIDATION.md) · [Security](docs/SECURITY.md) |

</details>

## Experiments

[Read the charts](docs/VISUAL_GUIDE.md) · [Compare model and server rankings](docs/RANKINGS.md) · [Documentation review and roadmap](docs/DOCUMENTATION_REVIEW.md)

<!-- experiment-guide:start -->

| Experiment | Question | Quality or fit evidence | Published coverage | Rankings |
|---|---|---|---|---|
| [Categorization](experiments/categorization/README.md) | Does the model assign the right labels? | Macro-F1, exact labels and accepted coverage | [206 runs](docs/results/index/experiment/categorization.md) | [Top 5](docs/RANKINGS.md#categorization) |
| [Code generation](experiments/code-generation/README.md) | Does the program pass its hidden tests, and at what size tier? | Tests passed in an isolated container, static checks, tier placement | No published jobs | [Top 5](docs/RANKINGS.md#code-generation) |
| [Decision models](experiments/decision-models/README.md) | Does routing improve the final answer? | Decision accuracy, then downstream quality in live runs | [1 fixture, 40 runs](docs/results/index/experiment/decision-models.md) | [Top 5](docs/RANKINGS.md#decision-models) |
| [Embedding models](experiments/embedding-models/README.md) | Does the model retrieve the right passage, and how fast? | nDCG@10, recall and MRR on judged queries | [93 runs](docs/results/index/experiment/embedding-models.md) | [Top 5](docs/RANKINGS.md#embedding-models) |
| [Hardware fit](experiments/hardware-fit/README.md) | How much context fits with usable GPU headroom? | Placement, observed tokens and correct answers | [2 projections, 17 runs](docs/results/index/experiment/hardware-fit.md) | [Top 5](docs/RANKINGS.md#hardware-fit) |
| [Legal models](experiments/legal-models/README.md) | Does the memo reach a supported disposition? | Retrieval and human-reviewed matter outcomes | [2 fixtures, 44 measured runs, 22 rescores](docs/results/index/experiment/legal-models.md) | [Top 5](docs/RANKINGS.md#legal-models) |
| [Model offloading](experiments/model-offloading/README.md) | Which memory split preserves answer quality? | Task checks or pinned benchmark score | [181 runs](docs/results/index/experiment/model-offloading.md) | [Top 5](docs/RANKINGS.md#model-offloading) |
| [Summarization](experiments/summarization/README.md) | Does the summary retain the important facts? | Fact and citation proxies, human factuality review | [91 runs](docs/results/index/experiment/summarization.md) | [Top 5](docs/RANKINGS.md#summarization) |
| [Transcription](experiments/transcription/README.md) | How accurately does it transcribe local audio? | Word-error rate (lower is better) | [5 runs](docs/results/index/experiment/transcription.md) | [Top 5](docs/RANKINGS.md#transcription) |
| [Visual analysis](experiments/visual-analysis/README.md) | Does the model read the image or ordered frames correctly? | Exact tasks, fields and valid format | [48 runs](docs/results/index/experiment/visual-analysis.md) | [Top 5](docs/RANKINGS.md#visual-analysis) |

<!-- experiment-guide:end -->

A fixture checks that the software works. For evidence that a model ran on a particular machine, see its measured runs and the [hardware validation criteria](docs/VALIDATION.md).

<a id="executive-summary"></a>

## Measured results

<!-- summary-recommended:start -->

### What ran on this hardware?

Choose an experiment for its **top five**, or a cell for the settings and reports on that host. Fractions count **successful model jobs / attempted model jobs**, including reruns. Success means the job ran. Check the task scores before choosing a setup. A dash means no publication. Other evidence is counted separately.

| Experiment | <a id="runs-raider-ubuntu"></a>[raider-ubuntu](docs/results/index/hardware/raider-ubuntu.md) | <a id="runs-raider-windows"></a>[raider-windows](docs/results/index/hardware/raider-windows.md) | <a id="runs-raider-wsl"></a>[raider-wsl](docs/results/index/hardware/raider-wsl.md) |
|---|---|---|---|
| [Categorization](docs/RANKINGS.md#categorization) | — | <a id="runs-raider-windows-categorization"></a>[134/206](docs/results/index/recommended/raider-windows/categorization.md) | — |
| [Code generation](docs/RANKINGS.md#code-generation) | — | — | — |
| [Decision models](docs/RANKINGS.md#decision-models) | <a id="runs-raider-ubuntu-decision-models"></a>[1 fixture](docs/results/index/recommended/raider-ubuntu/decision-models.md) | <a id="runs-raider-windows-decision-models"></a>[18/18](docs/results/index/recommended/raider-windows/decision-models.md) | <a id="runs-raider-wsl-decision-models"></a>[22/22](docs/results/index/recommended/raider-wsl/decision-models.md) |
| [Embedding models](docs/RANKINGS.md#embedding-models) | — | <a id="runs-raider-windows-embedding-models"></a>[92/93](docs/results/index/recommended/raider-windows/embedding-models.md) | — |
| [Hardware fit](docs/RANKINGS.md#hardware-fit) | — | <a id="runs-raider-windows-hardware-fit"></a>[3/6](docs/results/index/recommended/raider-windows/hardware-fit.md) | <a id="runs-raider-wsl-hardware-fit"></a>[10/11 · 2 projections](docs/results/index/recommended/raider-wsl/hardware-fit.md) |
| [Legal models](docs/RANKINGS.md#legal-models) | — | <a id="runs-raider-windows-legal-models"></a>[42/42 · 1 fixture · 21 rescores](docs/results/index/recommended/raider-windows/legal-models.md) | <a id="runs-raider-wsl-legal-models"></a>[2/2 · 1 fixture · 1 rescore](docs/results/index/recommended/raider-wsl/legal-models.md) |
| [Model offloading](docs/RANKINGS.md#model-offloading) | — | <a id="runs-raider-windows-model-offloading"></a>[120/127](docs/results/index/recommended/raider-windows/model-offloading.md) | <a id="runs-raider-wsl-model-offloading"></a>[52/54](docs/results/index/recommended/raider-wsl/model-offloading.md) |
| [Summarization](docs/RANKINGS.md#summarization) | — | <a id="runs-raider-windows-summarization"></a>[53/91](docs/results/index/recommended/raider-windows/summarization.md) | — |
| [Transcription](docs/RANKINGS.md#transcription) | — | <a id="runs-raider-windows-transcription"></a>[5/5](docs/results/index/recommended/raider-windows/transcription.md) | — |
| [Visual analysis](docs/RANKINGS.md#visual-analysis) | — | <a id="runs-raider-windows-visual-analysis"></a>[48/48](docs/results/index/recommended/raider-windows/visual-analysis.md) | — |

**Human review is pending** in 66 published legal jobs on fictional matters. See the [review denominators](docs/results/index/recommended/raider-windows/legal-models.md#legal-evaluation).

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
