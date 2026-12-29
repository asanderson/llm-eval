# Interactive setup and evaluation workflows

Start with the [readiness checker](READINESS.md) to inspect and, after consent, install missing host tools, harness libraries and selected runtime dependencies. It accepts a campaign or one or more platforms and runs locally on native Windows, WSL2 or Ubuntu 26.04.

The MSI Raider walkthroughs for [native Windows](WINDOWS_RAIDER_WALKTHROUGH.md), [WSL2 / Ubuntu 26.04](WSL_RAIDER_WALKTHROUGH.md), and [native Ubuntu 26.04](UBUNTU_RAIDER_WALKTHROUGH.md) follow a combined model-offloading and decision-routing campaign from installation through results PRs, including example terminal output and resume behavior.

With no legacy platform/config selection, `--interactive` opens the experiment campaign wizard. It selects experiments, cases, hardware configurations, phase ordering, concurrency and report publication. `--campaign FILE` runs a saved campaign through either script. Explicit legacy platform/config selections retain the workflows below. See [CAMPAIGNS.md](CAMPAIGNS.md) for local/SSH workers and [RESULTS.md](RESULTS.md) for automatic report PRs.

Use `python scripts/setup.py` and `python scripts/run.py` from the repository root. In a terminal they prompt for missing selections; use `--interactive` to force the wizard or `--non-interactive` for automation. **Every exposed option has a CLI argument**; run `--help` for the full list. Platform-specific setup/run wrappers supply platform and OS defaults and forward all remaining arguments. These are implementation-tested recipes, **not GPU-qualified installations**.

## Prerequisites and scope

Install [Python 3.11–3.13](https://www.python.org/downloads/) and the harness first, in a virtual environment:

```bash
python -m venv .venv
# Ubuntu / WSL: source .venv/bin/activate
# PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -e ".[telemetry]"
```

Use that interpreter for the scripts. `--python /path/to/python3.12` selects the interpreter used for the separate backend environments. Ubuntu's default interpreter may be newer than a backend's supported wheels; the scripts enforce 3.11–3.13 for those environments instead of modifying system Python. The shell wrappers honor `LLM_EVAL_PYTHON` as the path to the harness interpreter.

All engines need a working [NVIDIA driver](https://www.nvidia.com/en-us/drivers/) for the RTX 5090 **Laptop**. Source recipes also require [Git](https://git-scm.com/downloads/), [CMake](https://cmake.org/download/), a [CUDA toolkit](https://developer.nvidia.com/cuda-toolkit-archive) with `sm_120` support, and a compatible C++ compiler. Native Windows source builds should run in an x64 [Visual Studio Build Tools](https://visualstudio.microsoft.com/downloads/#build-tools-for-visual-studio-2022) developer shell. Linux needs the development compiler/toolchain and Python's venv support. LiveBench source installation additionally requires Git; grading image builds require Docker. `--dry-run` can preview another OS; actual installation rejects a mismatched host OS.

No script installs a driver/OS, requests administrator privileges, changes Secure Boot, edits firmware, partitions disks, changes the WSL memory cap, or modifies power settings. Follow [PLATFORMS.md](PLATFORMS.md) for driver and filesystem preparation. WSL wrappers run **inside the Ubuntu 26.04 guest** and use the Windows NVIDIA host driver. Keep model/offload data on the SN7100; within WSL prefer its ext4 filesystem over `/mnt/c`.

## Scripts for all platforms and operating systems

Each linked directory contains both setup and run scripts (`.sh` for Linux/WSL, `.ps1` for native Windows). The three unsupported Windows pairs have wrappers that fail with a clear explanation; they do not silently launch WSL. Script presence does not certify every catalog model or format.

| Platform | Ubuntu 26.04 native | Windows 11 native | Windows + WSL2 Ubuntu 26.04 |
|---|---|---|---|
| llama.cpp | [setup](../scripts/platforms/ubuntu-26.04-native/llama.cpp/setup.sh) · [run](../scripts/platforms/ubuntu-26.04-native/llama.cpp/run.sh) | [setup](../scripts/platforms/windows-11-native/llama.cpp/setup.ps1) · [run](../scripts/platforms/windows-11-native/llama.cpp/run.ps1) | [setup](../scripts/platforms/windows-11-wsl2-ubuntu-26.04/llama.cpp/setup.sh) · [run](../scripts/platforms/windows-11-wsl2-ubuntu-26.04/llama.cpp/run.sh) |
| ik_llama.cpp | [setup](../scripts/platforms/ubuntu-26.04-native/ik_llama.cpp/setup.sh) · [run](../scripts/platforms/ubuntu-26.04-native/ik_llama.cpp/run.sh) | [setup](../scripts/platforms/windows-11-native/ik_llama.cpp/setup.ps1) · [run](../scripts/platforms/windows-11-native/ik_llama.cpp/run.ps1) | [setup](../scripts/platforms/windows-11-wsl2-ubuntu-26.04/ik_llama.cpp/setup.sh) · [run](../scripts/platforms/windows-11-wsl2-ubuntu-26.04/ik_llama.cpp/run.sh) |
| ktransformers | [setup](../scripts/platforms/ubuntu-26.04-native/ktransformers/setup.sh) · [run](../scripts/platforms/ubuntu-26.04-native/ktransformers/run.sh) | [setup](../scripts/platforms/windows-11-native/ktransformers/setup.ps1) · [run](../scripts/platforms/windows-11-native/ktransformers/run.ps1) — unsupported | [setup](../scripts/platforms/windows-11-wsl2-ubuntu-26.04/ktransformers/setup.sh) · [run](../scripts/platforms/windows-11-wsl2-ubuntu-26.04/ktransformers/run.sh) |
| ollama | [setup](../scripts/platforms/ubuntu-26.04-native/ollama/setup.sh) · [run](../scripts/platforms/ubuntu-26.04-native/ollama/run.sh) | [setup](../scripts/platforms/windows-11-native/ollama/setup.ps1) · [run](../scripts/platforms/windows-11-native/ollama/run.ps1) | [setup](../scripts/platforms/windows-11-wsl2-ubuntu-26.04/ollama/setup.sh) · [run](../scripts/platforms/windows-11-wsl2-ubuntu-26.04/ollama/run.sh) |
| koboldcpp | [setup](../scripts/platforms/ubuntu-26.04-native/koboldcpp/setup.sh) · [run](../scripts/platforms/ubuntu-26.04-native/koboldcpp/run.sh) | [setup](../scripts/platforms/windows-11-native/koboldcpp/setup.ps1) · [run](../scripts/platforms/windows-11-native/koboldcpp/run.ps1) | [setup](../scripts/platforms/windows-11-wsl2-ubuntu-26.04/koboldcpp/setup.sh) · [run](../scripts/platforms/windows-11-wsl2-ubuntu-26.04/koboldcpp/run.sh) |
| accelerate | [setup](../scripts/platforms/ubuntu-26.04-native/accelerate/setup.sh) · [run](../scripts/platforms/ubuntu-26.04-native/accelerate/run.sh) | [setup](../scripts/platforms/windows-11-native/accelerate/setup.ps1) · [run](../scripts/platforms/windows-11-native/accelerate/run.ps1) | [setup](../scripts/platforms/windows-11-wsl2-ubuntu-26.04/accelerate/setup.sh) · [run](../scripts/platforms/windows-11-wsl2-ubuntu-26.04/accelerate/run.sh) |
| airllm | [setup](../scripts/platforms/ubuntu-26.04-native/airllm/setup.sh) · [run](../scripts/platforms/ubuntu-26.04-native/airllm/run.sh) | [setup](../scripts/platforms/windows-11-native/airllm/setup.ps1) · [run](../scripts/platforms/windows-11-native/airllm/run.ps1) | [setup](../scripts/platforms/windows-11-wsl2-ubuntu-26.04/airllm/setup.sh) · [run](../scripts/platforms/windows-11-wsl2-ubuntu-26.04/airllm/run.sh) |
| vllm | [setup](../scripts/platforms/ubuntu-26.04-native/vllm/setup.sh) · [run](../scripts/platforms/ubuntu-26.04-native/vllm/run.sh) | [setup](../scripts/platforms/windows-11-native/vllm/setup.ps1) · [run](../scripts/platforms/windows-11-native/vllm/run.ps1) — unsupported | [setup](../scripts/platforms/windows-11-wsl2-ubuntu-26.04/vllm/setup.sh) · [run](../scripts/platforms/windows-11-wsl2-ubuntu-26.04/vllm/run.sh) |
| sglang | [setup](../scripts/platforms/ubuntu-26.04-native/sglang/setup.sh) · [run](../scripts/platforms/ubuntu-26.04-native/sglang/run.sh) | [setup](../scripts/platforms/windows-11-native/sglang/setup.ps1) · [run](../scripts/platforms/windows-11-native/sglang/run.ps1) — unsupported | [setup](../scripts/platforms/windows-11-wsl2-ubuntu-26.04/sglang/setup.sh) · [run](../scripts/platforms/windows-11-wsl2-ubuntu-26.04/sglang/run.sh) |
| strata | [setup](../scripts/platforms/ubuntu-26.04-native/strata/setup.sh) · [run](../scripts/platforms/ubuntu-26.04-native/strata/run.sh) | [setup](../scripts/platforms/windows-11-native/strata/setup.ps1) · [run](../scripts/platforms/windows-11-native/strata/run.ps1) | [setup](../scripts/platforms/windows-11-wsl2-ubuntu-26.04/strata/setup.sh) · [run](../scripts/platforms/windows-11-wsl2-ubuntu-26.04/strata/run.sh) |
| lmstudio | [setup](../scripts/platforms/ubuntu-26.04-native/lmstudio/setup.sh) · [run](../scripts/platforms/ubuntu-26.04-native/lmstudio/run.sh) | [setup](../scripts/platforms/windows-11-native/lmstudio/setup.ps1) · [run](../scripts/platforms/windows-11-native/lmstudio/run.ps1) | [setup](../scripts/platforms/windows-11-wsl2-ubuntu-26.04/lmstudio/setup.sh) · [run](../scripts/platforms/windows-11-wsl2-ubuntu-26.04/lmstudio/run.sh) |

### Interactive examples

```bash
python scripts/setup.py --interactive
python scripts/run.py --interactive
# Or preselect the platform and OS:
./scripts/platforms/ubuntu-26.04-native/llama.cpp/setup.sh --interactive
./scripts/platforms/ubuntu-26.04-native/llama.cpp/run.sh --interactive
```

```powershell
.\scripts\platforms\windows-11-native\llama.cpp\setup.ps1 --interactive
.\scripts\platforms\windows-11-native\llama.cpp\run.ps1 --interactive
```

The setup wizard selects a platform, OS, prefix, model IDs, category IDs, Python, build jobs, optional LiveBench support/image, and optional download manifest, then displays the installation plan. Model/category selections are saved as run defaults; **selecting a model alone does not download its weights**. A download requires an explicit manifest naming revision, files, destination, and license acknowledgement.

The run wizard selects models, category-smoke versus upstream LiveBench, categories, managed/external server mode, context/output limits, repetitions, threads, GPU layers, and output retention. With no config it asks for artifact provenance and hardware observations too. A model selector accepts comma-separated IDs printed by the wizard. Categories accept comma-separated IDs or `all`. For repeatability, keep completed per-model configurations in ignored `configs/local/` and pass them with `--config`; values can be overridden with flags. Interactive tuning defaults come from each selected model's own config (or its example/catalog defaults when creating one). Pressing Enter preserves that value, including context, repetitions, thread/layer placement and output retention. Explicit CLI options override those defaults for every selected model.

### Non-interactive examples

Preview setup without any writes/downloads:

```bash
python scripts/setup.py --non-interactive --dry-run \
  --platform llama.cpp --os ubuntu-26.04-native \
  --models deepseek-r1-32b,deepseek-r1-70b --categories reasoning,coding,math --jobs 8
```

Remove `--dry-run` to execute. This builds the pinned engine, creates its environment, and writes state under `.platforms/OS/PLATFORM/`. Source builds use CUDA architecture 120. Native Windows example:

```powershell
python scripts/setup.py --non-interactive --platform koboldcpp --os windows-11-native --models deepseek-r1-32b --categories all
```

Run one prepared model:

```bash
python scripts/run.py --non-interactive --config configs/local/deepseek-32b.json \
  --benchmark category-smoke --categories reasoning,coding,math \
  --context 8192 --max-tokens 512 --repeats 3 --warmups 1 \
  --threads 16 --gpu-layers 20 --output results
```

Run multiple prepared models **sequentially**, unloading the managed server between models:

```bash
python scripts/run.py --non-interactive \
  --config configs/local/deepseek-32b.json --config configs/local/deepseek-70b.json \
  --models deepseek-r1-32b,deepseek-r1-70b --categories all --continue-on-error
```

One invocation selects one platform and OS. Each config must match those selections and its model; configurations contain different artifact roots, locks, and placement. Shared artifact overrides are rejected for multiple models. Run separate sessions to compare platforms or OSes. Reuse the same eligible artifact, template and benchmark settings where possible.

`--non-interactive` never reads stdin. Missing required provenance/configuration fails with an actionable error. `--dry-run` prints a plan without installing, downloading, starting a server, or evaluating. It permits placeholder provenance for reviewing examples, so dry-run success does not imply a usable model. `--continue-on-error` continues after execution failures and returns a failing status if any fail; invalid global configuration still fails immediately. Exit codes: 0 success/plan/skips, 1 completed session with failed evaluations, 2 configuration/setup error or an evaluation stopped on failure, 130 cancellation.

## Installer recipes and state

Exact source revisions, package pins and release-asset SHA256 values live in [catalog/installers.json](../catalog/installers.json). They were selected on 2026-10-05 and must pass the target-laptop gate.

### Dependency updates

Four nightly jobs keep the pins and the model shortlist current without touching `main` directly:

* **Upstream pin check** (`.github/workflows/upstream-pins.yml`, 06:17 UTC) runs `scripts/upstream_pins.py --apply`, which compares every entry in `catalog/installers.json` with upstream and opens or refreshes one `auto/upstream-pins` pull request. It moves exact PyPI pins (only to releases whose requires-python still admits 3.11), torch (to the newest final release the recipe's own `download.pytorch.org` wheel index serves for Python 3.11 on both Windows and Linux x86_64; PyPI is not consulted and the index, which fixes the CUDA variant, is never changed), ollama and koboldcpp release assets (new URLs, byte counts and SHA256), the commit behind the newest llama.cpp and Strata release tags (except a pin that `held_pins` of the catalog names, with a date and a reason: the owner set it by hand to a later commit than the newest release, so it is reported as held and stays until a release passes it, which also removes its entry; a held pin on another line of history than the newest release, or one that upstream no longer knows, is a manual decision), the ik_llama.cpp default-branch HEAD (upstream publishes no release to follow), and the LM Studio version with its winget-published installer hash; `checked_on` moves with them, and so does the pinned LM Studio version in the two docs that name it (the version that a dated run or check used stays as written). LiveBench stays on its reviewed v1 commit and dataset. The checker compares that commit with upstream `v1-final`, not LiveBench 2.0's default branch. A different tag commit is only reported: in the PR body, and in the "Upstream pins needing a manual decision" issue, which a run refreshes while a pin waits on a decision and closes once nothing needs one; a run with a failed upstream lookup never closes it. A torch pin newer than anything its index serves, and a release-tag pin whose repository has no release, are held and reported there too. Strata's review evidence is not rewritten by the check: `reviewed_commit` in `catalog/platforms.json`, the source link in `catalog/models.json`, and the links in these docs and in `experiments/model-offloading/README.md` stay at the reviewed commit until someone re-reviews and refreshes them by hand. The check gives one reminder: the bump PR that moves the install pin off the reviewed commit lists the scanned files (`README.md`, `docs/*.md`, tests, source and scripts) that still spell it. Later bump PRs replace a commit no file spells and list nothing, and `catalog/` and `experiments/` are never scanned. The bump PR runs `harness-tests` like any other; the target-laptop gate above still decides whether a bump is usable.
* **Dependabot** (`.github/dependabot.yml`, same cadence) covers what lives in ecosystem manifests: `pyproject.toml` optional dependencies, the base images of `containers/livebench` and `containers/code-generation`, and the SHA-pinned GitHub Actions.
* **Model discovery** (`.github/workflows/model-discovery.yml`, 06:47 UTC) runs `scripts/model_discovery.py`, a report only: it reads the newest LiveBench release from livebench.ai and keeps its own "LiveBench models needing a catalog decision" issue up to date with the high-scoring self-hostable open-weight models the catalog has not reviewed, and closes it once nothing needs a decision. It never edits the repository and needs no PAT (the default `GITHUB_TOKEN` edits the issue). See [MODEL_DISCOVERY.md](MODEL_DISCOVERY.md).
* **Model pin check** (`.github/workflows/model-pins.yml`, 07:17 UTC, after the other three) runs `scripts/model_pins.py --apply`, which compares the artifact pins in `catalog/model-artifacts.json` with Hugging Face and opens or refreshes one `auto/model-pins` pull request. A pin is the quantized artifact a measured catalog model loads in the next run: repository, full commit, precision and files. The check moves a pin to the head commit of its repository when every pinned file is still listed there with a Git LFS SHA-256, and records the listed sizes and hashes; `checked_on` moves with it. A pinned model's publisher repository that moved past the catalog `source_revision` is followed the same way, without a manual decision (catalog models without a pin are not checked): `source_revision`, `upstream_metadata` and `checked_on` in `catalog/models.json`, and the model's row in the revision table of [MODELS.md](MODELS.md#licenses-and-revisions) where it has one, move to the new commit; the PR body says when the parameter counts or the license changed. Everything else is only reported, in the PR body and in the "Model versions needing a manual decision" issue: a pinned file that is gone or has no Git LFS SHA-256, a moved publisher repository whose answer the catalog cannot record (renamed or replaced, no `safetensors` counts, an unknown `gated` value), a repository Hugging Face does not serve, a model that the published results measured without a pin, a pin whose base model is not the catalog repository, and repositories that the pinned models' publishers created since `new_models_since` and that are neither catalogued nor covered by an `hf:` decision. The published results are never rewritten. A run refreshes the issue while something waits on a decision and closes it once nothing does; a run with a failed lookup never closes it. A moved artifact pin makes the next run a new cohort. See [MODELS.md](MODELS.md#artifact-pins).

Run `python3 scripts/upstream_pins.py` or `python3 scripts/model_pins.py` locally for a report without writing anything. Pull requests opened with the default `GITHUB_TOKEN` do not trigger CI, so both pin workflows expect a fine-grained PAT (contents, pull requests, issues: write) in the `UPSTREAM_BUMP_TOKEN` secret.

| Platform | Setup implementation | Managed run |
|---|---|---|
| llama.cpp / ik_llama.cpp | Clean immutable Git checkout, submodules, CMake CUDA build | `llama-server` with a locked GGUF, explicit context/layers/threads, loopback and `--jinja` (the GGUF's own chat template); llama.cpp also with `-lv 4` (its model-load log) |
| KTransformers | Dedicated `kt-kernel` + `sglang-kt` environment; AVX2 selection and runtime check | SGLang's KT server with explicit method, CPU weight path, expert count and thread count |
| Ollama | SHA256-verified official archive extracted into the prefix | Private local service; import the selected GGUF through a generated Modelfile; cloud features disabled |
| KoboldCpp | SHA256-verified official executable | CUDA executable, explicit model/layers/context, no launcher UI |
| Accelerate | Pinned CUDA PyTorch, Transformers and Accelerate | Existing isolated worker, offline local model load and memory budgets |
| AirLLM | Pinned CUDA PyTorch, Transformers, Accelerate and AirLLM | Existing layer-streaming worker; explicit loader review and disk lane |
| vLLM | Dedicated pinned vLLM environment with its resolved PyTorch requirements | Local OpenAI server, one sequence, explicit CPU offload/context/VRAM fraction |
| SGLang | Dedicated pinned upstream SGLang environment (not `sglang-kt`) with its resolved PyTorch requirements | Local OpenAI server, one running request, explicit CPU offload/context/static memory fraction |
| Strata | Pinned source, pinned upstream requirements, portable AVX2/CUDA build | Local Python server started with `--engine strata` (upstream's default is a scripted mock engine), using a reviewed prepared configuration and this prefix's engine executable |
| LM Studio | Operator-installed pinned app or llmster (no vendor Linux checksum; rolling install scripts never run); setup records the `lms` CLI commit | Supervisor imports the locked GGUF, loads it with explicit context/GPU ratio through `lms`, serves on loopback, and verifies the running app version against the pin |

Each prefix stores `installation-plan.json`, `state.json`, dependency freeze, optional LiveBench source/environment/freeze, and selection preferences. A repeated identical successful plan is reused. A different plan requires a new `--prefix`; existing source modifications are not discarded. Failed engine installs leave diagnostic state. Optional downloads/image builds can be retried; engine state can already be installed while an optional step has failed. No global services or login startup entries are registered. The Ollama artifact cache is private to the prefix and may require an additional copy of the model. LM Studio keeps its own models directory; the launcher links the locked GGUF into it by default so only one weight copy exists.

Python direct dependencies are version-pinned where the recipe controls them, and installed dependencies are captured. This is **not a fully hash-locked transitive supply chain**: package builds, wheels, source submodules and Docker base/dependency resolution require review. `--revision FULL_40_HEX_SHA` overrides a source recipe; repeated `--package name==version` replaces a Python recipe's package list. Use a fresh prefix and record why. Broad ranges/branches are rejected. A successful CUDA import does not validate every sm_120 quantization kernel; perform a real inference smoke test.

## Models, conversion, and run configuration

Copy a [run example](../configs/runs/) to `configs/local/`, fill all `REPLACE_...` values, and set the OS-specific RAM budget. The existing core command can prepare a starting configuration:

```bash
python -m llm_eval prepare --platform llama.cpp --model deepseek-r1-32b \
  --os ubuntu-26.04-native --output configs/local/deepseek-32b.json
```

Relative `artifact_root`, `artifact_lock`, `offload_dir` and `suite` paths resolve **relative to the config file**. Use absolute paths when moving an example. `launch.model_file`, model directories and prepared Strata configuration resolve inside the locked artifact root. Record the exact loaded tokenizer revision, template hash, backend version, placement, and hardware observations; examples intentionally fail real-run preflight.

To download explicitly during setup, copy [download.example.json](../configs/workflows/download.example.json), choose one immutable artifact repository/revision and its needed files, review its license, set `accept_license=true`, and use:

```bash
python scripts/setup.py --non-interactive --platform accelerate --os ubuntu-26.04-native \
  --models phi4-reasoning-plus --download-spec configs/local/download.json
```

Download destinations in that manifest resolve relative to the **current working directory**. A separate environment runs Hugging Face's pinned downloader, then hashes the artifact. Use `HF_TOKEN` in your local environment for gated access; never put it in JSON or CLI arguments. The manifest rejects mutable revisions, blanket repository globs, overlapping model directories, unacknowledged licenses, and locks placed inside the model directory. Select all GGUF shards or all required native checkpoint/config/tokenizer files for **one representation**; narrow patterns such as `*Q8_0*.gguf` or `*.safetensors` are supported. Downloads can be large; inspect total bytes and disk space first. The manifest does not perform quantization/conversion. Reuse existing artifacts with `llm_eval lock` instead if preferred.

For a model with a tracked artifact pin, `python scripts/model_pins.py --download-spec configs/local/download.json --models MODEL_ID` writes this manifest from `catalog/model-artifacts.json`, with `accept_license` still false; see [MODELS.md](MODELS.md#artifact-pins).

GGUF runtimes and native Transformers runtimes require different representations; a GGUF is not a native checkpoint. Native BF16 70B weights do not meet a RAM-resident 64 GiB plan just because the config asks for offload. Lower-bit variants must actually remain compact in the selected CPU/GPU path.

### Platform launch fields

Use `--launch-options path.json` or a `launch` object in the run config. Examples are in [configs/workflows/](../configs/workflows/).

| Platform | Required launch fields / meaningful controls |
|---|---|
| llama.cpp, ik_llama.cpp, KoboldCpp, Ollama | `model_file` relative to artifact root; `threads` (1–24), `gpu_layers` (use explicit placement initially) |
| KTransformers | `model_dir`, `kt_weight_path` inside the artifact root; `kt_method` matching prepared weights (`BF16`, `FP8`, `GPTQ_INT4`, `RAWINT4`, or model-specific `LLAMAFILE`); `gpu_experts`, `threads`, `attention_backend` |
| vLLM | `model_dir` (default `.`), `cpu_offload_gb`; config `gpu_budget_gib` drives a fraction of the 24 GiB GPU |
| SGLang | `model_dir` (default `.`), `cpu_offload_gb` (whole GiB, default 0: any positive value always parks that many GiB of layers in pinned host memory); config `gpu_budget_gib` drives `--mem-fraction-static` |
| Strata | `strata_config`, plus config `reviewed_strata_config=true`; prepared file's absolute `exe` must equal installation state's `executable` |
| LM Studio | `model_file` relative to artifact root; `gpu_offload` (`off`, `max`, or ratio `0`–`1`; no layer count); `import_mode` (`symbolic-link`, `hard-link`, `copy`); `extra_args` go to `lms load`; thread count is an app setting |
| Accelerate / AirLLM | Worker `launch.threads` sets PyTorch/OMP/MKL thread counts; no HTTP server; use worker `dtype`, `loader_class`, reviewed-code/loader flags, and `allow_disk_offload` with `lane="disk"` where required |

KT's AVX2 path is supported by its [current tutorial](https://github.com/kvcache-ai/ktransformers/blob/a5d7ad90479c9e8bdee491c16bfd563fa9d70262/doc/en/kt-kernel/AVX2-Tutorial.md); it does not establish support for all models or wheels. The launcher forces AVX2 and disables AMX. Do not borrow AMX/AVX-512 server tuning for the 285HX. Thread count is configurable; test P-core-aware and mixed-core placement separately using the measured topology.

**Strata preparation remains model-specific.** Its setup wrapper builds the engine and dependencies. Prepare Qwen3.8-Flash-Next IQ2_XS using the [reviewed upstream model guide](https://github.com/Niko1221/Strata/blob/d2f096475817d4666c364c820b0ca830f751cfc5/docs/MODELS.md) and reviewed conversion tools; when the install pin has moved past that commit, read the same file at the pinned commit first. This project does not run upstream's broad installer/download/update hooks automatically. Put the prepared files and reviewed server JSON within the artifact root; make `exe`, `cwd`, tokenizer and engine file paths absolute, point `exe` to this build, disable vision/MCP, record PLE and speculation settings, then hash the complete artifact directory. Engine arguments and referenced files are operator-reviewed, not automatically constrained by generic `--context`/`--threads` flags; configure those in the prepared JSON and keep the run metadata consistent. Only the catalog's Strata reference is eligible. Set `api_key_env` to a local secret variable and use loopback.

Managed servers use `127.0.0.1`; occupied ports cause an error. Startup waits for the backend HTTP readiness endpoint, preserves logs, and terminates the process it owns after a run or failure. Local worker environments come from installation state. Workers reload for each category run, and their load time is separate from inference time. On Windows, normal cleanup terminates the observed process tree; abrupt parent/system termination can leave children that require manual cleanup. Never kill unrelated inference processes.

`--server-mode external` uses a server you started and never stops it. Set its exact endpoint and PID in the config; verify loaded model, template and placement independently. `launch.extra_args` accepts an argument array for reviewed engine tuning, not a shell command; controlled network/model/execution options cannot be overridden there. This filter is not a general sandbox for untrusted engine flags.

## Results and memory limits

Sessions are placed under `results/session-TIMESTAMP-ID/`, with per-model/category run configs, metadata, request/telemetry files, backend logs with the managed server's command line beside them (`launch.json`, local paths reduced to names), `session.json`, and `report/summary.*` plus `report/category-summary.*`. Warmups are excluded; category summaries aggregate raw measured requests and retain failed checks in their denominator. They keep incompatible settings/artifacts/benchmarks in separate cohorts. The README report card remains a manually reviewed summary, not an automatically published leaderboard.

Start at 4K/8K context, one request, a 22 GiB VRAM planning ceiling, and CPU-weight budgets of 52 GiB native / 46 GiB WSL (52 GiB guest cap). These are controls/attestations, **not universal hard process limits**; third-party servers may exceed them during loading or execution. Inspect real startup placement and telemetry. Stop on uncontrolled paging/OOM; record failed fits rather than claiming the SSD solved them. LiveBench agent containers add another working set; see [LIVEBENCH.md](LIVEBENCH.md). Real runs verify artifact hashes, selected OS, target NVIDIA GPU, telemetry availability and AC power before managed server startup. Native/WSL sensor limits and unknown AC state still require operator observations.

See [SECURITY.md](SECURITY.md), [METHODOLOGY.md](METHODOLOGY.md), and [VALIDATION.md](VALIDATION.md) for interpretation and remaining target-hardware gates.

## Nightly experiment rankings

[Refresh experiment rankings](../.github/workflows/experiment-rankings.yml) runs at **08:17 UTC**. It waits up to 30 minutes for that UTC day's scheduled upstream pin check (06:17), model discovery (06:47) and model pin check (07:17) to finish. Those jobs can finish with any conclusion. A missing or unfinished run at the deadline stops the refresh and leaves the guide untouched.

After the wait, the workflow checks out the default branch, verifies the archive and runs `llm-eval rank-results` over all published measurements. A result can land while an earlier guide PR awaits review. Rebuilding each night catches that result even if the commit that merged the guide already contained it. The comparison covers ranked pairs, order, workload, eligibility, ties, displayed measurements, the count of pairs that are not ranked and missing evidence. An equivalent rerun with only a new date or link leaves the guide alone while its existing source is available. The run summary identifies the affected experiments and environments.

**Review and recovery**

1. Open **Actions → Refresh experiment rankings → Run workflow** on the default branch. A manual run skips the overnight wait and defaults to a dry run. Inspect the summary and guide diff.
2. To publish a pending change, clear **dry_run**. The final step uses the existing `UPSTREAM_BUMP_TOKEN` repository secret with contents and pull requests write access. The built-in token has read access only. The workflow can check results without that secret.
3. Review the PR from `auto/experiment-rankings`. Its only changed file is `docs/RANKINGS.md`. Subsequent changes refresh the same branch during review. If the guide already matches the proposed update, the workflow skips the push. Merge through the usual review process. If the base moves during generation, rerun the workflow.

A result PR that leaves the rankings unchanged may be checked again on later nights. The job writes no timestamp or state file and does not launch models, edit published bundles or merge PRs.
