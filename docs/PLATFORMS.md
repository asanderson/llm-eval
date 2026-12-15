# Platform setup and compatibility

Use the [interactive/CLI installers and run scripts](WORKFLOWS.md) for the pinned recipes. This page explains compatibility and manual tuning. Install one pinned engine at a time in a separate checkout/environment. Keep a working driver before experimenting with model packages. Upstream OS support does not establish support for Ubuntu 26.04, Blackwell sm_120, every listed model, or every quantization kernel.

## OS matrix

| Platform | Ubuntu 26.04 native | Windows 11 native | Windows + WSL2 Ubuntu |
|---|---|---|---|
| llama.cpp | CUDA build path; validate selected model | CUDA build path | Conditional: WSL memory/IO |
| ik_llama.cpp | CPU/CUDA build path | CPU/CUDA build path | Conditional |
| KTransformers | Conditional model recipe and CPU kernels | **Upstream temporarily deprecated; skipped** | Conditional |
| Ollama | Native service | Native application/service | Conditional |
| KoboldCpp | Linux executable or build | Windows executable or build | Conditional |
| Accelerate | Conditional on Torch/model/quantization | Conditional on Torch/model/quantization | Conditional |
| AirLLM | Experimental, loader review required | Unverified, not claimed supported | Experimental |
| vLLM | Linux build/wheel path; validate Blackwell offload | **Unsupported upstream; skipped** | Conditional, pinned-memory path must be checked |
| SGLang | Linux wheel path; needs a CUDA 13 environment; validate Blackwell offload | **Unsupported upstream (Linux wheels only); skipped** | Conditional; pinned offload memory is capped near half of RAM, check it |
| Strata | Prebuilt path or manually prepared compatible toolkit | Native engine path | Conditional; reviewed installer disables KV streaming |
| LM Studio | Operator-installed AppImage or llmster daemon; `lms` CLI | Operator-installed app (pinned WinGet build offered) | Conditional: llmster in the guest on the Windows driver |

Primary evidence: [llama.cpp](https://github.com/ggml-org/llama.cpp), [ik_llama.cpp](https://github.com/ikawrakow/ik_llama.cpp), [KTransformers installation](https://github.com/kvcache-ai/ktransformers/blob/main/doc/en/install.md), [Ollama FAQ](https://docs.ollama.com/faq), [KoboldCpp](https://github.com/LostRuins/koboldcpp), [Accelerate offloading](https://huggingface.co/docs/accelerate/main/en/concept_guides/big_model_inference), [AirLLM](https://github.com/lyogavin/airllm), [vLLM GPU installation](https://docs.vllm.ai/en/latest/getting_started/installation/gpu/), [SGLang installation](https://github.com/sgl-project/sglang/blob/v1.0.0/docs/docs/get-started/install.mdx), [Strata reviewed setup](https://github.com/Niko1221/Strata/blob/d2f096475817d4666c364c820b0ca830f751cfc5/setup.py), [LM Studio headless mode](https://github.com/lmstudio-ai/docs/blob/main/1_developer/0_core/headless.md) and [`lms load` reference](https://github.com/lmstudio-ai/docs/blob/main/3_cli/0_local-models/load.md).

## NVIDIA and filesystem setup

Native Linux Blackwell uses NVIDIA's **open kernel modules**, plus its CUDA userspace stack. Ubuntu 26.04 is in NVIDIA's current qualification documentation. Use a coherent supported package-managed stack and retain signed-module/Secure Boot support. WSL uses the **Windows NVIDIA driver**: do not install a Linux NVIDIA kernel/display driver inside WSL. Toolkit/runtime requirements differ by backend; a toolkit qualified for Ubuntu 26.04 is not proof that a particular engine has been validated with it.

Sources: [NVIDIA open modules](https://download.nvidia.com/XFree86/Linux-x86_64/610.43.02/README/kernel_open.html), [CUDA Linux guide](https://docs.nvidia.com/cuda/cuda-installation-guide-linux/), [CUDA WSL guide](https://docs.nvidia.com/cuda/wsl-user-guide/). No driver installer is included in this project.

Use native Linux ext4/XFS or native Windows NTFS on the SN7100. For WSL, put models in its ext4 filesystem, with VHDX storage on the SN7100. Record the exact mount. Do not compare an ext4 run against `/mnt/c` without identifying the extra filesystem variable. Keep enough free space for the selected weights, converted artifacts, and temporary layer shards.

## llama.cpp and ik_llama.cpp

Clone the selected upstream, check out a **full commit**, and build with its documented CUDA option. For a current llama.cpp-style CMake build:

```bash
cmake -S . -B build -DGGML_CUDA=ON -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release -j 8
```

Use the matching host compiler/toolkit; Windows generally uses Visual Studio build tools. Executable placement differs on Windows. Verify the pinned binary's `--help`: fork flags can differ.

Illustrative llama.cpp start, from its checkout, with an already selected GGUF:

```bash
./build/bin/llama-server -m /path/to/model.gguf \
  --host 127.0.0.1 --port 8100 --ctx-size 8192 --parallel 1 \
  --gpu-layers auto --fit-target 2048 --threads 15 --jinja
```

`--jinja` makes llama-server render the chat template stored in the GGUF with its Jinja engine. Checked at llama.cpp 1579b0254527 and ik_llama.cpp 0af42f7cc83f, it is llama.cpp's default but not ik_llama.cpp's, which otherwise formats the prompt with its built-in versions of known templates. The managed launcher starts both with `--jinja`, and `launch.extra_args` may not pass `--jinja`, `--no-jinja`, `--chat-template` or `--chat-template-file`, written with `-` or `_`.

llama.cpp, checked at 1579b0254527, logs the library's informational messages only from verbosity 4: it files them there, above its default threshold of 3. Its model-load lines are among them: `load_tensors: offloaded N/M layers to GPU` and the model, KV and compute buffer sizes. Hardware fit and model offloading read placement from those lines, so the managed launcher starts llama.cpp with `-lv 4`, and `launch.extra_args` may not pass `-lv`, `--verbosity`, `--log-verbosity` or `--log-disable`. ik_llama.cpp prints the same lines at its default.

The categorization, summarization and visual analysis experiments use the `/v1/chat/completions` endpoint of a `llama-server` that the operator starts, with `--mmproj FILE` for images. Their [first runs on both servers](results/README.md#categorization-summarization-and-visual-analysis-on-llamacpp-and-ik_llamacpp-windows-2026-12-15), on 2026-12-15, found these limits of ik_llama.cpp `40d4ad0`:

- It allocates the cache of sliding-window layers for the whole context unless `--swa-compress` is given. At `-ngl 999` Gemma 4 31B Q4_K_M then needs more than 24 GiB even at 8,192 tokens, and the log still reports every layer on the GPU. The option was not tried.
- It has no parser for Muse Glimmer's reply format, so the reasoning arrives in `delta.content` with the answer.
- It has no `nemotron_v2_vl` or `muse-glimmer` projector. llama.cpp `1579b02` has both.
- Granite Vision 3.2 2B returned only dots; the cause is not established.

Two other sources can set llama-server options, the template included. Both servers read `LLAMA_ARG_*` environment variables, such as `LLAMA_ARG_CHAT_TEMPLATE`; ik_llama.cpp applies them after its command line, so they can also replace the model, context, GPU layers, threads, host or port. The managed launcher removes every inherited variable whose name starts with `LLAMA_ARG_` from the server's environment, for Ollama too, which starts a llama-server per model with the environment it inherits. llama.cpp also applies a system-wide and a user `config.ini` to every start, before its environment and command line, and nothing turns them off: `/etc/llama.cpp/config.ini` and `$XDG_CONFIG_HOME/llama.cpp/config.ini` (`~/.config/llama.cpp/config.ini` without `XDG_CONFIG_HOME`), or on Windows `%PROGRAMDATA%\llama.cpp\config.ini` and `%APPDATA%\llama.cpp\config.ini`. Such a file can set any option, including the chat template and the sampling defaults, so the managed launcher refuses to start llama.cpp while one exists and names it; move it away for the run. ik_llama.cpp reads no such file.

Confirm the context and placement actually selected by automatic fitting. For supported MoE architectures, compare `--cpu-moe` / `--n-cpu-moe` to automatic placement; these are not dense-model tuning flags. For ik_llama.cpp, consult its own `--fit` and tensor-placement documentation. Do not blindly enable repacking (`-rtr`) on a CPU/GPU hybrid run: the project warns that some formats then cannot use CUDA for those tensors.

Set `endpoint` to the full `/v1/chat/completions` URL and fill `backend_pid`, `backend_version`, `placement_notes`, and actual active template hash. Record the startup log's loaded GGUF and offloaded layers. The harness does not trust a server-reported name as proof of identity.

## Ollama

Disable cloud features for this local benchmark (`OLLAMA_NO_CLOUD=1`) and keep the service local. For controlled GGUF comparisons, import the **same file**, rather than assuming a similarly named registry tag has the same weights. An illustrative Modelfile:

```text
FROM /absolute/path/to/model.gguf
PARAMETER num_ctx 8192
PARAMETER num_predict 256
PARAMETER temperature 0
```

Create the model with `ollama create eval-model -f Modelfile`, record its digest and actual template (`ollama show eval-model --modelfile`), then set `served_model` to `eval-model`. Templates/default system prompts can differ from other engines; compare and align them. `ollama ps` reports CPU/GPU placement. Use the native `http://127.0.0.1:11434/api/chat` endpoint so the harness can capture prompt/eval counts and durations.

A GGUF split into parts (`name-00001-of-00002.gguf`, `name-00002-of-00002.gguf`) cannot be imported by naming its first part: Ollama fails with `invalid split GGUF ... has 1 shards, expected 2`. The managed launcher writes `FROM <directory of the parts>` instead, which Ollama 0.40.16 imported with each part unchanged in WSL2, the Linux build (each part kept the SHA-256 of the locked file); it has not been tried on native Windows. The directory must hold every part and no other `.gguf` file; the launcher refuses a missing part or an extra file. LM Studio has no such support yet: its launcher imports only the named part.

## KoboldCpp

Use a pinned official release or source build appropriate to your OS/GPU. Select the exact GGUF, CUDA backend, context 8192, and explicit GPU-layer/CPU-thread placement in its launcher. Bind to loopback, disable optional agents/tools, record all launcher options, and use its OpenAI-compatible `/v1/chat/completions` endpoint. Some versions do not provide streaming usage; `request_usage=false` is the example default. Missing usage stays unknown, not a fabricated token rate. Check actual endpoint behavior before running a full suite.

## KTransformers

Use the upstream **model-specific** Linux/WSL recipe and serving mode; recent source separates `kt-kernel` capabilities and integrations. Select an AVX2-capable path for the 285HX. AMX or AVX-512 server results do not predict this laptop's behavior. Check whether the exact architecture and CPU quantization are supported before selecting a checkpoint.

Expose the recipe's OpenAI-compatible endpoint, enter its full URL in the example, and record the kernel/serving integration versions separately in `placement_notes`. The managed launcher uses the SGLang KT integration and requires a model-specific method and CPU weight path; it does not claim every catalog model works. Native Windows is excluded under the documented upstream status, rather than silently substituted with WSL.

## vLLM

Use an upstream-supported Linux/WSL environment and PyTorch/CUDA build appropriate to sm_120. Native Windows is skipped. CPU offload does not imply CPU execution of those weights: it can involve GPU access/transfers each forward pass. Current upstream documentation describes both UVA and asynchronous prefetch approaches; use the pinned version's actual flags and quantization support.

Start the local server with the selected model, loopback host, one active sequence, explicit context, and reviewed CPU-offload settings. Typical controls to inspect are `--max-model-len`, `--max-num-seqs`, `--gpu-memory-utilization`, and `--cpu-offload-gb`. Do not turn `--cpu-offload-gb` into an assertion that the laptop has that much extra VRAM. Native quantized kernels and CPU-side storage must be verified for each model; dequantization can destroy the memory budget.

On WSL, consult the pinned version's `VLLM_WSL2_ENABLE_PIN_MEMORY` behavior before using UVA/offload. Do not automatically turn it on based solely on a generic recipe. Sources: [engine arguments](https://docs.vllm.ai/en/latest/configuration/engine_args/), [environment variables](https://docs.vllm.ai/en/latest/configuration/env_vars/).

## SGLang

[SGLang](https://github.com/sgl-project/sglang) here is the upstream server in its own environment. It is not the `sglang-kt` fork that the KTransformers recipe installs: both import as `sglang`, so they must never share an environment, and a result from one says nothing about the other. The recipe was reviewed statically on 2026-12-01 against the v1.0.0 [install guide](https://github.com/sgl-project/sglang/blob/v1.0.0/docs/docs/get-started/install.mdx), [server arguments](https://github.com/sgl-project/sglang/blob/v1.0.0/docs/docs/advanced_features/server_arguments.mdx) and source. Nothing was installed or run, and the install pin in `catalog/installers.json` follows PyPI and can be ahead of that review. A release does not support models published after it: v1.0.0 has no code for Amazon Ergo (2026-12-01), which upstream serves from a dedicated build.

PyPI lists Linux wheels only for sglang 1.0.0 ([files](https://pypi.org/project/sglang/1.0.0/#files): `manylinux_2_34`, x86_64 and aarch64, CPython 3.11 to 3.13, no source distribution), so native Windows is skipped. Upstream's guide asks for Python 3.11 or higher and a CUDA 13 environment (its CUDA 12 builds ended with 0.5.19) and installs with `uv pip install --prerelease=allow sglang`, while this harness runs plain `pip install` of the exact pin. A static read of the PyPI metadata (2026-12-01, each requirement judged on its own, nothing installed) found 206 packages for Linux x86_64, none that needs a pre-release flag, and a wheel for every one on CPython 3.11 and 3.12. On 3.13 `outlines_core==0.1.26` (pinned by `outlines` 0.1.11) has no wheel and needs a source build, so create the SGLang environment with Python 3.11 or 3.12. Whether pip resolves the whole set is untested: if it fails, record a setup failure and do not loosen the pin. Upstream's troubleshooting expects a CUDA toolkit (`CUDA_HOME`) when a kernel package builds at install time, and the wheels depend on `ninja` and `build`; readiness checks neither a toolkit nor the NUMA packages that vLLM and KTransformers need (upstream documents no NUMA requirement), so install a CUDA 13 toolkit if setup or the first start stops with `CUDA_HOME environment variable is not set`.

The managed launcher starts `python -m sglang.launch_server` with `--model-path` (a local checkpoint directory inside the artifact root), `--served-model-name` (it must not contain `:`), loopback `--host`/`--port`, `--context-length`, `--max-running-requests 1`, `--mem-fraction-static` and `--cpu-offload-gb`; `--trust-remote-code` is added only when `reviewed_model_code` is set. Upstream's module entry point prints a warning that recommends `sglang serve`: it is expected. `context_tokens` may be smaller than the context SGLang derives from the checkpoint, but a larger value stops the server at startup, which the harness reports as a backend that exited during startup. `--mem-fraction-static` is the config's `gpu_budget_gib` as a fraction of the profile's GPU memory (22 of 24 GiB is 0.917). SGLang counts only the weights that stay on the GPU plus the KV-cache pool in it, so activations, CUDA-graph buffers and the staging of offloaded layers come on top, and upstream's own automatic value on a 24 GiB card is near 0.72. Read `gpu_budget_gib` as the static budget, not as a cap on GPU use: after an out-of-memory error at prefill or graph capture, lower it, or pass `--chunked-prefill-size` or `--max-total-tokens` in `launch.extra_args`, and record the change in `placement_notes`.

`launch.cpu_offload_gb` is a whole number of GiB (the code multiplies it by 1024³, although upstream's help text says GB). Its default is 0, as upstream's: every weight stays on the GPU. Any value above 0 selects upstream's first offloader (`layers/offloader.py`): it parks that many GiB of the first decoder layers' parameters (not the embeddings, head or final norm) in pinned host memory **whether or not the model fits in VRAM**, and copies each offloaded layer to the GPU on every forward pass. A run with a positive value is therefore a host-backed measurement, even for a model that fits, and is not comparable with an in-VRAM run; record the value in `placement_notes`. Execution stays on the GPU, as at vLLM, although upstream's paged-experts page says `--cpu-offload-gb` moves the computation to the CPU; the code is what was read. The pinned memory comes out of host RAM, and upstream documents that pinned memory under WSL2 is capped at about half of system RAM, so on the WSL2 driver choose a value well below that and record the guest memory size. `configs/runs/sglang.example.json` sets 32 explicitly, as the offload lane of an oversized model.

Other upstream controls go through `launch.extra_args` and belong in `placement_notes`: `--quantization`; the group offloader (`--offload-group-size`, `--offload-num-in-group`, `--offload-prefetch-step`, `--offload-mode`), which upstream ignores while `--cpu-offload-gb` is above 0 and which needs a model class that supports it (DeepSeek-V2 among the code read, not Llama-class models); and for MoE models `--enable-paged-experts`, which keeps a number of routed experts per layer on the GPU and pages the rest from pinned host memory (single GPU; triton or Marlin MoE runner), and which upstream does not guard against `--cpu-offload-gb`. The launcher therefore rejects the group offloader and paged experts unless `cpu_offload_gb` is 0. It also rejects `--kt-*` (upstream SGLang has its own KTransformers options: that is the `ktransformers` platform), the options it sets itself (`--cpu-offload-gb`, `--max-running-requests`, `--mem-fraction-static`), `--delete-ckpt-after-loading` (it deletes the checkpoint once the model is loaded) and any abbreviation of a protected option, because SGLang's parser is argparse: it accepts every unambiguous prefix (`--trust-remote` is `--trust-remote-code`), and the last occurrence wins. The launcher targets a safetensors checkpoint directory. Upstream also lists a `gguf` load format; a GGUF served through SGLang is a separate, unverified cohort and is not comparable with the llama.cpp-family runs by name alone. Upstream's quantization list includes NVFP4 methods, but no catalog model, including the Nemotron NVFP4 build, has been loaded with this engine.

Use the OpenAI-compatible `/v1/chat/completions` endpoint; the example requests streaming usage, and the pinned version must be checked to return it before a full suite. Readiness is polled on `/ready`, not on `/v1/models`: SGLang serves `/v1/models` as soon as its HTTP app is up, then sends itself an 8-token warmup generation (600 s timeout; a failed warmup ends the server), and `/ready` is 200 only after that, so `load_timeout_s` covers the warmup. Four upstream defaults decide what is measured and must be recorded:

- The radix prefix cache is on, so repeats of an identical prompt measure cached prefill. Add `--disable-radix-cache` for uncached prefill and `--enable-cache-report` to see `cached_tokens` in the usage; record the choice in `cache_condition`.
- A reasoning model's thinking arrives in `delta.content`, not `reasoning_content`, unless `--reasoning-parser` (the model's parser name, or `auto`) is passed; without it the first-visible-text timing includes the thinking. Model families served through a chat-encoding adapter (Inkling, Kimi K3, DeepSeek V4) take another path that was not checked.
- Unset `top_p`, `top_k`, `min_p` and `repetition_penalty` come from the checkpoint's `generation_config.json`; `--sampling-defaults openai` removes that dependency. At temperature 0 upstream forces `top_k` to 1, so only a repetition penalty could still differ.
- Telemetry sums the memory of the server's whole process tree (a main process with a scheduler and a detokenizer child), but whether page-locked offload memory shows in that RSS is unconfirmed: compare `backend_tree_rss_gib_peak` with `system_used_gib_peak` on the first real offload run before quoting a host-RAM cost. CPU use is system-wide.

A gpt-oss checkpoint also loads a harmony vocabulary at startup that the offline environment variables may not cover: look for the `/v1/responses disabled` warning in `backend.log`.

## Hugging Face Accelerate

Install the project, a Blackwell-compatible PyTorch build, Transformers, and Accelerate in a dedicated environment; record exact installed versions. Point `worker_python` at that environment's Python executable and `artifact_root` at a complete local snapshot. The worker sets offline modes, loads with `device_map="auto"`, supplies explicit memory budgets, and uses local files only.

Choose `loader_class` appropriate to the model: `AutoModelForCausalLM`, `AutoModelForImageTextToText`, or `AutoModelForMultimodalLM`, if available in the pinned Transformers release. Text input is the initial scope; multimodal templates may require additional model-specific adaptation. `reviewed_model_code` defaults false. A model requiring custom code will fail until a pinned source review has been performed and the opt-in recorded.

Do not load unquantized 70B/120B weights into this machine while expecting the loader budget to make them small. Use a supported quantized checkpoint whose CPU-offload representation remains compact, or a feasible BF16 model such as the 26B/16B precision controls. A GGUF selected for llama.cpp is not interchangeable with this loader's native checkpoint.

The worker measures nonstreaming generation, including prefill. TTFT and pure decode throughput are null. The parent separately records process load time and end-to-end request wall time. `allow_disk_offload=true` requires `lane="disk"`.

## AirLLM

Use a separate environment containing the pinned AirLLM implementation, its required Transformers/PyTorch versions, and this harness. Review the loader and set `reviewed_airllm_source=true` only after that review. Set `worker_python`, complete local `artifact_root`, and a dedicated writable `offload_dir`. The worker calls AirLLM's `AutoModel.from_pretrained` and its ordinary `generate` API. This integration is implemented but **not GPU-tested** in this repository; library/API/model compatibility must pass the smoke gate.

AirLLM can create layer shards and requires additional disk capacity. Its example uses the disk lane. Do not treat a successful tiny-VRAM load as evidence of interactive speed or memory-only residency. Results have no TTFT because the ordinary call does not expose streamed timing to this adapter. Offline environment flags are not a security boundary; loader review and OS isolation still matter.

## Strata

The reviewed engine commit is `d2f096475817d4666c364c820b0ca830f751cfc5` (release v0.2.13). The review on 2026-11-09 was static and partial. Read: the top-level `CMakeLists.txt`, `cmake/backends/cuda.cmake`, `cmake/strata_geometry.cmake`, `cmake/strata_ggml.cmake`, `cmake/strata_gpu_engine.cmake`, `requirements.txt`, `requirements-build.txt`, the CUDA Toolkit and WSL rules in `setup.py`, the `serve/server.py` options and `docs/MODELS.md`. Not read: `cmake/backends/cpu.cmake`, `cmake/backends/hip.cmake`, `cmake/hip_backend.cmake`, the `sycl` and `src/split` build files, and the contents of the vendored `third_party/strata-ggml` tree. Nothing was built or run. The harness configures without `STRATA_GGML_DIR`, so the engine builds against that vendored ggml tree, which is upstream's default; upstream's own installer passes a llama.cpp checkout instead. The install pin in `catalog/installers.json` follows upstream's newest release and can be ahead of this commit, so re-read those files before relying on a newer pin. The harness uses the engine only for Qwen3.8-Flash-Next and related prepared variants. The matrix skips other model families, including DeepSeek V4.1-Flash and Qwen3.6-35B-A3B, which upstream's model guide covers at this commit. Use the project's own setup for **IQ2_XS**, initially 8192 context, int8 KV, one request, 2048 MiB VRAM reserve, no vision/MCP, and loopback plus authentication. Verify option names against the pinned `setup.py --help`; record final `config.json` settings and all converted artifact hashes.

Ubuntu 26.04's official NVIDIA support does not fix this reviewed installer's automatic CUDA Toolkit allowlist (Ubuntu 22.04/24.04 and Debian 12/13 only). A prebuilt engine can avoid needing a full toolkit; source builds need separately installed, compatible development tools. WSL KV streaming is disabled in the reviewed code. Start with short context and compare speculation on/off as separate lanes.

Strata uses a prepared model representation and an SSD-backed PLE lookup. Record original weights, conversion version, precision, pruned/retained experts, PLE layout, and MTP settings. The Coder variant with removed experts is not the same model as the full variant. A throughput comparison without these distinctions would be misleading.

## LM Studio

[LM Studio](https://lmstudio.ai/) is a closed-source desktop application (free for personal and work use under its [app terms](https://lmstudio.ai/terms) since July 2025) whose engine can also run as the `llmster` headless daemon. Its [`lms` CLI](https://github.com/lmstudio-ai/lms) and SDKs are MIT. It bundles its own llama.cpp-based runtime (CUDA, Vulkan or CPU), so results are a measurement of LM Studio's packaged runtime and settings, not of upstream llama.cpp at a known commit. The catalog pins app version `0.4.31+1`.

**Installation is an operator step.** The vendor publishes no checksum for the Linux AppImage and its headless install scripts are rolling, so the harness never downloads or runs them. Install the pinned version yourself: on native Windows, readiness offers the exact [WinGet build](https://github.com/microsoft/winget-pkgs/tree/master/manifests/e/ElementLabs/LMStudio) `ElementLabs.LMStudio --version 0.4.31+1` after consent (its installer hash is recorded in `catalog/installers.json`); on Ubuntu or WSL, download the AppImage or run the documented `llmster` installer, record the observed file hash in `placement_notes`, and run the app or `lms daemon up` once. Setup then locates `~/.lmstudio/bin/lms` (or `lms` on `PATH`), records the CLI commit, and writes installation state. The running app or daemon version is compared with the pin every time a managed server starts; a mismatch aborts before any model is loaded.

The managed launcher is a small supervisor around `lms`: it imports the locked GGUF into a content-addressed `llm-eval/<hash>/` model folder (`launch.import_mode`: `symbolic-link` by default on Linux/WSL, `hard-link` on Windows, or `copy`; a link keeps the verified artifact as the only weight copy), waits until `lms ls --json` lists the import (at most five minutes, and never longer than `load_timeout_s`), loads it with `--identifier served_model --context-length N --gpu <ratio> --parallel 1`, starts the server on `127.0.0.1` at the configured port (default 1234), and keeps the model loaded until the run ends. GPU placement is a **ratio** (`launch.gpu_offload`: `off`, `max`, or `0`–`1`), not a layer count; record the layer split LM Studio actually chose from its load log or `lms ps`. CPU thread count is an app setting, not a load flag: set it in the app before measuring and record it. `launch.extra_args` are appended to `lms load` (for example `--flash-attention`); controlled network, identity, context and TTL options are rejected. LM Studio indexes a new import asynchronously, and a load run as soon as `lms import` returned has failed with no model found at that path (on Windows on 2026-11-09 and in WSL2 on 2026-11-23); the wait removes the need to import the model by hand before a campaign. Cleanup unloads the model, stops the server, and stops the daemon only if the supervisor started it; an existing GUI session is left running, and an already running LM Studio server blocks a managed run.

Use the OpenAI-compatible `/v1/chat/completions` endpoint. Streaming usage via `stream_options.include_usage` is requested by default (`request_usage=true`); confirm the pinned version returns it, otherwise token counts stay unknown. The native `/api/v0/chat/completions` endpoint reports `tokens_per_second` and `time_to_first_token`; the adapter records an explicit `tokens_per_second` when present. Disable JIT model loading and Auto-Evict in the app's server settings so a request can only reach the explicitly loaded model, keep authentication enabled with `api_key_env` if the server is shared, and disable MCP/plugins for benchmark runs. LiveBench uses the same `/v1` base. Telemetry samples the daemon process tree reported by `lms daemon up`; the GUI's renderer processes are excluded.

## Embedding endpoints

The [embedding models experiment](../experiments/embedding-models/README.md) uses Ollama's `/api/embed` and the OpenAI-compatible `/v1/embeddings` of LM Studio, KoboldCpp, llama.cpp and ik_llama.cpp. The servers treat an over-long input and an unknown model name differently, and some of those differences raise no error. The experiment guide has the [table measured on 2026-12-04](../experiments/embedding-models/README.md#what-the-pinned-servers-do) for Ollama 0.40.21, LM Studio 0.4.31+1 and KoboldCpp 1.126 (1.125.1 that day, rechecked at 1.126 on 2026-12-05), with llama.cpp `1579b02` and ik_llama.cpp `40d4ad0` added on 2026-12-15, and the [commands that serve one GGUF file on each of the first three](../configs/examples/embedding-models/README.md#serve-one-model-file-on-each-server).

- **Ollama.** Use `/api/embed`. Its `/v1/embeddings` route forwards only `model`, `input` and `dimensions`, so `truncate` and the context length cannot be set there. The experiment sends `num_ctx` and `num_batch` with every request, and Ollama answers HTTP 400 to an input that does not fit.
- **LM Studio.** Load the model with `lms load KEY --identifier NAME --context-length N --gpu max`. LM Studio ignores `truncate`: it embeds the first tokens of an over-long input without an error. It reports zero tokens, which the experiment records as unavailable. It answers a request for any model name with the loaded model.
- **KoboldCpp.** Start it with `--embeddingsmodel FILE --embeddingsgpu --embeddingsmaxctx N`; no text model is needed. Without `--embeddingsgpu` the embedding model runs on the CPU. It ignores the `model` field and names the loaded file in its reply. With `truncate: false` it answers an over-long input with an empty vector and HTTP 200.
- **llama.cpp.** Start `llama-server` with `--embedding --pooling TYPE -c N -b N -ub N -ngl 999`, with TYPE as the GGUF declares it. An input longer than the physical batch (`-ub`) gets HTTP 500, with or without `truncate`. The server answers a request for any model name with the loaded model and repeats the requested name, so the reply does not show which model is loaded. It ignores `dimensions` and reports token counts. Twelve of the fourteen models [tried on 2026-12-15](results/README.md#embedding-models-on-llamacpp-and-ik_llamacpp-windows-2026-12-15) loaded.
- **ik_llama.cpp.** The same flags and the same behaviour. Add `--attention non-causal` for a model whose GGUF declares `attention.causal` false, because ik_llama.cpp does not read that key, or the pooling type, for every architecture. At `40d4ad0` it has no `gemma-embedding2`, `modern-bert` or `nomic-bert-moe`, refuses LFM2 embedding models, and cannot load a file with a projection tensor such as `voyage-4-nano`; six of the ten models tried loaded.

## Code generation tiers

The [code generation experiment](../experiments/code-generation/README.md) starts its own server for every job, through the managed launcher that hardware fit and model offloading use, on llama.cpp, ik_llama.cpp, KoboldCpp, LM Studio and Ollama. It does not measure vLLM, SGLang, KTransformers, Accelerate, AirLLM or Strata in this version: a case that names one of them is refused, and the [experiment guide](../experiments/code-generation/README.md) says why. It needs the installation state that `llm-eval setup --campaign FILE` writes under `.platforms/OS_ID/PLATFORM/`.

| Harness | Every layer on the GPU (small, medium, large) | Split (xlarge, 2xlarge) | Port of the generated cases |
|---|---|---|---|
| llama.cpp, ik_llama.cpp | `launch.gpu_layers` 999 (`-ngl 999`) | `launch.gpu_layers` 0 to 998 | 8120, 8121 |
| KoboldCpp | `launch.gpu_layers` 999 (`--gpulayers 999`) | `launch.gpu_layers` 0 to 998 | 8122 |
| Ollama | `launch.gpu_layers` 999 (`PARAMETER num_gpu 999` in the generated Modelfile) | `launch.gpu_layers` 0 to 998 | 11435, with a model store of its own under the installation prefix |
| LM Studio | `launch.gpu_offload` `max` (`lms load --gpu max`) | `launch.gpu_offload` from 0 to below 1 | 1234 |

- **One file on every harness.** A case names the locked GGUF file, and every harness loads that file: Ollama through a generated Modelfile, LM Studio through an import of the locked file. A library tag of the same name can be another build of another size, and so another tier.
- **Split GGUF files.** llama.cpp, ik_llama.cpp and KoboldCpp load a GGUF split into parts by its first part, and the Ollama launcher imports the directory of the parts. The LM Studio launcher imports only the named part, so a split file ends an LM Studio job with `load_failed`. Files above 50 GB are usually split; for the `2xlarge` tier prefer a publisher's single file where one exists.
- **Ollama imports by copying.** `ollama create` copies the weights into its store, so an Ollama job needs free disk space of the size of the model again, and the import of a large file takes minutes before the first request. Ollama loads a model on its first request, so the job asks for the load before the suite starts: the load is then no part of a measured request, as on the other harnesses, and a refusal ends the job with `load_failed` before any task is sent.
- **Reasoning.** Ollama takes `think` with a request; the OpenAI-compatible endpoints of the other harnesses take no such field from these cases. The generated cases send it only for a model whose matrix entry sets `think`, and none does, so a model that thinks by default thinks on every harness, inside the output cap. Until 2026-12-09 the Ollama cases switched reasoning off, which no other harness did. KoboldCpp builds its own chat prompt, which has skipped a model's reasoning and changed scores in published runs. Compare a model across harnesses with that in mind.
- **Files larger than memory.** What each harness does with a `2xlarge` file has not been measured here. llama.cpp maps the file and reads pages as it needs them; a harness that checks free memory before loading may refuse the file. A refusal, an out-of-memory error or a load that outlasts `load_timeout_s` is recorded as `load_failed` with the line the backend logged. A run that completes has `disk_streamed` when the system read more bytes from the drive during the run than the weights hold, and `disk_read_once` when it did not, which is what a file that fits in the installed memory can give.
