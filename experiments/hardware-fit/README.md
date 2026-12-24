# Hardware fit: the best model artifact that stays inside GPU VRAM

[Top 5 model and server combinations by hardware and OS](../../docs/RANKINGS.md#hardware-fit)

`hardware-fit` answers one question for one hardware configuration: which model artifact (a model at one quantization) is the best fit when every layer, the key and value cache and the compute buffers must stay inside GPU VRAM. The weights must stay there too, except the input embedding tables that llama.cpp and the engines built on it keep in host memory by design. For most models these tables are a few percent of the weights; for a model with per-layer embeddings they are close to half (see the rise basis under [Measured](#measured)).

It is the counterpart of [model offloading](../model-offloading/README.md). That experiment requires weights larger than VRAM and measures the split between GPU and RAM. This one refuses that regime: a run that leaves VRAM fails.

| Mode | Needs | What it produces |
|---|---|---|
| `projection` (default) | No GPU and no model files | For every candidate artifact: the VRAM, RAM and disk it needs, the limits it exceeds, and a shortlist. A projection, never a measurement. |
| `measured` | The GPU of the hardware profile, a locked artifact, an installed harness | One artifact served with every layer requested on the GPU, the category suites of model offloading, and the evidence that the run stayed inside VRAM. |

Read each measured run alongside its placement evidence, the input lengths the runtime served, and the checks its answers passed. Projection rows estimate capacity without running a model. [Browse hardware-fit results](../../docs/results/index/experiment/hardware-fit.md).

## Test data

The measured WSL example used nine short prompts from reasoning, coding and math, each three times. The context sweep separately generates token-length probes. Projections have zero prompts.

Pair actual 2K, 4K and near-8K inputs with an output reserve. Hide different facts near the beginning, middle and end, plus unanswerable controls. Grade retrieved facts and sustained residency separately. Freeze the memory forecast before measurement. [Test-data reporting guide](../../docs/TEST_DATA.md).

## The hardware configuration

A job is bound to a hardware configuration of the campaign inventory, which names a hardware profile under `configs/hardware/` and an OS. The experiment reads these values from it:

| Resource | Source |
|---|---|
| GPU and VRAM | `gpu.name`, `gpu.vram_gib` and `gpu.initial_reserve_gib` of the profile. The reserve is VRAM that must stay free. |
| CPU | `cpu.threads` of the profile. |
| RAM | The RAM budget of the profile for the OS: `os_limits.<os>.ram_budget_gib`, else `ram.installed_gib` minus `host_reserve_gib`. |
| Disk | `disk_free_gib` of the case. Without it, the free space of the volume that holds `artifact_root`, measured when the job runs. |

A hardware profile carries storage capacity, not free space, so free disk space comes from the case. Another machine needs its own profile file and an inventory entry; the experiment has no hardware constants of its own.

## Projection

For every candidate artifact, with `GIB` = 2^30 bytes:

```text
kv_bytes       = kv_elements_per_token * context_tokens * kv_bytes_per_element
vram_required  = weight_bytes + kv_bytes + compute_buffer_gib * GIB
vram_available = (vram_gib - vram_reserve_gib - gpu_baseline_gib) * GIB
ram_required   = host_ram_overhead_gib * GIB + host_ram_weight_fraction * weight_bytes
disk_required  = weight_bytes * disk_copies + disk_headroom_gib * GIB
bits_per_weight = weight_bytes * 8 / parameters
```

An artifact exceeds `vram` when `vram_required` is above `vram_available`, `ram` when `ram_required` is above the RAM budget, `disk` when `disk_required` is above the free disk space, `cpu` when the launch threads are above the profile's threads, and `context` when `context_tokens` is above the context the model was trained with. It fits when it exceeds nothing. The verdict of a row is `fits` or `exceeds-` followed by the first exceeded limit in that order.

The policy values are planning assumptions. A case overrides any of them under `policy`:

| Policy key | Default | Meaning |
|---|---:|---|
| `kv_bytes_per_element` | 2 | Precision of the key and value cache. 2 is f16, the engines' default. |
| `compute_buffer_gib` | 1.0 | Allowance for the engine's compute and scratch buffers on the GPU. |
| `gpu_baseline_gib` | 0.0 | VRAM that other programs hold, on top of the profile reserve. Add the difference when `gpu.vram_gib` of the profile is larger than the total the card reports. |
| `host_ram_overhead_gib` | 8.0 | RAM for the OS, the harness and the engine process. |
| `host_ram_weight_fraction` | 0.0 | Share of the weights a loader stages in RAM. 1.0 for a loader that reads all weights into RAM first. |
| `disk_copies` | 2 | The artifact plus one import copy. Ollama imports a copy; a harness that links the file needs 1. |
| `disk_headroom_gib` | 10.0 | Free space that must remain after the copies. |
| `threads` | unset | Launch threads. Unset is the launch default, the smaller of 16 and the profile's threads. |
| `min_bits_per_weight` | 4.0 | Quantizations below this are listed but never shortlisted. 0 disables the floor. |
| `shortlist` | 10 | Number of ranked entries. |

**Shortlist.** Among the artifacts that fit and have at least `min_bits_per_weight`, each model's best is the one with the most bits per weight. The shortlist orders those by parameter count, larger first, then by bits per weight, then by id. This order is a planning heuristic: it prefers the larger model and then the higher precision. It is not a quality measurement, and it is the order in which to measure, not the answer.

**Case parameters.**

| Parameter | Meaning |
|---|---|
| `identity` | `{"harness": "projection", "model": LABEL}`. The results index lists the job under this harness and model label; name the candidate set. |
| `data` | The candidate set file. The planner hashes it into the plan. |
| `context_tokens` | Context length the projection is computed for, 512 to 1048576. |
| `disk_free_gib` | Declared free disk space. Required for a synthetic case. |
| `artifact_root` | Directory where artifacts are stored. Used to measure free disk space when `disk_free_gib` is absent. |
| `policy` | Overrides of the policy defaults. |
| `synthetic` | `true` for a fixture case. A synthetic candidate set needs a synthetic case. |

**Outputs** in the attempt directory:

- `requests.jsonl`: one row per candidate, sorted by id. The `category` is the verdict, so the report counts the candidates per verdict. Each row carries `weight_gib`, `kv_cache_gib`, `compute_buffer_gib`, `vram_required_gib`, `vram_available_gib`, `vram_headroom_gib`, `ram_required_gib`, `disk_required_gib`, `bits_per_weight`, `parameters_b`, `limits`, `fits`, `model_best` and `rank`.
- `metadata.json`: the hardware values used, the effective policy, the candidate set id with its SHA-256, the count per verdict, the shortlist, and for a run that is not synthetic what the host itself reports (GPU names with total memory, RAM, logical CPUs) for comparison with the profile.
- `fit-projection.md`: the shortlist and the counts as a table for the operator. The generic report does not export this file; the published bundle carries the rows and the metadata.

The report of a projection is the generic one and has no wording of its own for this mode. It lists the verdict counts under the heading "Measurements by harness and model" in a column named "Requests", links the rows as "Raw measurements" and embeds its request latency chart, although the rows carry no latency. Every one of these rows is projected; the caveat that says so is in the exported metadata.

A projection in which nothing fits still succeeds: "nothing fits" is a result.

## Candidate sets

A candidate set is a frozen JSON file: models with their architecture facts, and artifacts with real byte sizes.

| File | Content |
|---|---|
| [candidates/measured-models-gguf.json](candidates/measured-models-gguf.json) | 430 GGUF artifacts of the 17 catalog models that have published model-offloading results: every quantization their artifact repositories list at the revision those runs measured. |
| [candidates/smoke.json](candidates/smoke.json) | A fictional fixture: two invented models and five invented artifacts with round sizes. It is marked synthetic and only a synthetic case may use it. |

How `measured-models-gguf.json` was built, on 2026-11-22:

- **Sizes and hashes** come from the Hugging Face file listing of each artifact repository at the pinned revision (`https://huggingface.co/api/models/REPO/tree/REVISION?recursive=true`): the byte size and the Git LFS SHA-256 of every file. No file name is invented.
- **Architecture facts** are the values llama.cpp printed when it loaded the measured artifact of the model in the published model-offloading runs: the layer count, the trained context, the sliding window and the parameter count. The key and value elements per token are the bytes of cache the engine allocated per context cell, summed over its caches and divided by two (f16 elements). Layers that keep no cache are therefore not counted: only 16 of the 64 layers of `qwen38-27b` keep one. The layer count is the engine's `n_layer`. The engine's placement line counts more than that: the output layer, and for the two `qwen35`-family models one layer more, so it reads "66/66 layers" for the 64 layers of `qwen38-27b`. These facts do not depend on the quantization.
- **Left out:** projector, importance-matrix and `mtp` files, which are not model weights, and split sets whose parts are ambiguous in the listing.

The loader refuses a set with an unknown key, a duplicate id, a candidate of an undeclared model, a revision that is not a full commit, a hash that is not a SHA-256, a file path that is not a relative path to a file, or a `weight_bytes` that is not the sum of its files.

## Measured

One job measures one artifact on one harness. The case has the shape of a model-offloading case with three differences that the validation enforces:

- **Lane.** The run config has `lane` `control`. Every other lane makes the runner refuse weights that do not exceed VRAM.
- **Placement.** Every layer is requested on the GPU: `launch.gpu_layers` 999 for `llama.cpp`, `ik_llama.cpp`, `koboldcpp` and `ollama`, and `launch.gpu_offload` `max` for `lmstudio`. Other platforms are refused in this version. `launch.extra_args` is refused, because extra arguments can override placement and context.
- **Server.** A real run uses `server_mode` `managed`, because the evidence needs the log of a backend the harness owns. A synthetic run uses an external fixture endpoint.

`identity.harness` must equal the platform of the run config. `identity.model` must be the catalog model id followed by the quantization in lower case, so that two quantizations of one model rank separately. That is the candidate id of the set, for example `qwen38-27b-ud-q4_k_xl`. Once the artifact lock exists, the label must end in the lock's `precision` in lower case, so lock the artifact with `--precision` set to the candidate's quantization (`UD-Q4_K_XL` here). [cases/measured-ollama.json](cases/measured-ollama.json) with [runs/ollama.example.json](runs/ollama.example.json) is a template; its placeholders are refused until an operator fills them from a locked artifact.

**Sampling.** The run config may set `sampling` to `engine` or `greedy`, as in [model offloading](../model-offloading/README.md#sampling). `engine` is the default, also when the field is absent, and every hardware-fit job published before 2026-12-11 ran with it: a request carries the seed and the temperature, and the server applies its own defaults to everything else. The runs of [2026-12-11](../../docs/results/README.md#hardware-fit-of-five-models-on-five-platforms-windows-2026-12-11) are greedy. `greedy` needs `temperature` 0 and also sends the platform's penalty fields at their neutral values with every request: `repeat_penalty` 1.0, `presence_penalty` 0 and `frequency_penalty` 0 beside the other fields on LM Studio; the same three plus `dry_multiplier` 0 and `xtc_probability` 0, which switch the DRY and XTC samplers off, on llama.cpp and ik_llama.cpp; the same three inside `options` on Ollama; and on KoboldCpp those three plus `rep_pen` and `repetition_penalty` 1.0. All five measured platforms define these fields. A temperature other than 0, or one of these fields already in `request_options`, is refused when the job is planned. A greedy run records `"sampling": "greedy"` in its run configuration and metadata, so its configuration digest, its report cohort and its comparison key in the results index differ from those of an engine run: greedy jobs form a new cohort. A written `engine` stays in the planned job parameters and in what is copied from them (the job's digest in the plan, the attempt's resolved run files and the `result-inputs` settings). The run's metadata and configuration digest, the report cohort and the comparison key in the results index treat it as an absent field, so the digests of the published runs stay as they were.

**Before a job is planned.** When the artifact lock exists and its weights alone are above the VRAM budget (VRAM minus the reserve), the job is planned as skipped with the reason `artifact_exceeds_gpu_vram_budget`.

**Before a backend is started.** The harness checks the run config and the host, verifies the artifact against its lock and reads the GPU: the `nvidia-smi` row with the index that `launch.gpu` selects (0 when unset). When the weights alone are above the VRAM that is free on that card at that moment after the reserve, the job fails with `artifact_exceeds_free_vram` and no backend is started. When that row does not carry the profile's GPU name or reports no memory figures, the job fails with `gpu_memory_unobserved`. A figure of memory in use below zero or above the card's total counts as no figure. A host on which no card carries the profile's GPU name fails earlier, in the host check.

**During the run.** A sampler reads the device-wide VRAM use from before the launch to after the last request, so the model load is covered. A sample of memory in use below zero or above the card's total is recorded as unknown (the reported figure is kept as `used_mib_reported`). The card's use was then unknown, so the run's peak is unknown too, not the highest of the other samples, and the run cannot pass: it fails as `gpu_memory_unobserved`, unless its placement evidence fails it first (`layers_on_cpu`). The category suites run through the same runner as model offloading. For Ollama, the harness also asks the server what it holds (`size` and `size_vram` of `/api/ps`).

**After the run.** The harness reads the placement lines that llama.cpp prints into the backend log (KoboldCpp and Ollama embed it): the layers offloaded out of the total, the model, cache and compute buffer sizes per device. The recorded sizes are those of the last model load. The model and cache buffer lines of a device are added up, because the loader prints one line per buffer; a compute buffer is printed again each time the scheduler reserves it, so its last line counts. ik_llama.cpp prints its weight buffers without the word `model` (`llm_load_tensors:      CUDA0 buffer size = ...`); these lines count as model buffers. When the backend loaded the model more than once, every load is judged, because requests answered by an earlier load ran with that load's placement. Then the harness draws the verdict:

| Check | Rule | Reason when it fails |
|---|---|---|
| Capacity | The sampled peak stayed at or below the device total minus the reserve. | `vram_reserve_exceeded` |
| Placement | Every model load in the log shows every layer offloaded and no cache buffer on the CPU. Without a layer line, Ollama reports the whole model in VRAM. | `layers_on_cpu` |
| Rise | VRAM use rose by at least `fit.min_gpu_weight_fraction` (default 0.8) of the rise basis between the reading before the launch and the peak. The basis is the weights, or the weights minus the model buffer that the backend keeps in host memory when that buffer is no larger than the artifact's input embedding tables (see below). | `gpu_use_below_weights` |
| Evidence | With `fit.require_layer_evidence` true, a run without any placement report fails. | `placement_unobserved` |

A run whose requests all completed but whose verdict is not `in_vram` returns `failed` with the reason, so it is not ranked.

**The rise basis.** llama.cpp keeps a model's input layer in host memory even when every layer is on the GPU, and so do the engines built on it: the lookup table of the token embeddings (`token_embd.weight`) and, in a model with per-layer embeddings, the table of those (`per_layer_token_embd.weight`). For most models this is small: the host buffers of the published jobs of the five other models that report one are 469 to 721 MiB, 3 to 5 % of the weights. A model with per-layer embeddings keeps close to half of its weights there. MedGemma 2 E4B at Q8_0 keeps 3,536 of its 7,633 MiB of weights in host memory, and its rises of 2026-12-04 were 69 to 79 % of the weights, below the 80 % the check asked for, although every layer was on the GPU. The rise is therefore compared with the weights minus the host model buffer when all of the following hold:

- Every model load offloaded every layer and kept no cache on the CPU: the placement is `all_layers_on_gpu`. This rests on lines such as `load_tensors: offloaded 43/43 layers to GPU`, and on no `CPU KV buffer size` line with a size above 0.
- The last load reports a model buffer above 0 on a numbered CUDA device and one above 0 in host memory, in lines such as `load_tensors:        CUDA0 model buffer size =  4761.87 MiB` and `load_tensors:    CUDA_Host model buffer size =  3536.00 MiB`. A `CPU` or `CPU_Mapped` model buffer is host memory too. The lines of a device are added up: llama-server with memory mapping, its default, prints one `CPU_Mapped` line for each separate range of the file it maps, so two tables that are not adjacent in the file give two lines. ik_llama.cpp prints a line such as `llm_load_tensors:        CPU buffer size =  3536.00 MiB (total of 1 resident buffers)`, and the deferred part of a host buffer (`--defer-ple`) on a line of its own.
- The host buffer is no larger than the input tables of the artifact plus 16 MiB, for alignment and small input tensors. The harness reads the size of the tables from the tensor table in the header of each locked GGUF file, after it has verified the files, and records it as `input_table_bytes` and `input_table_mib`. A larger host buffer holds weights that the design does not put there. A partial offload of single tensors, as `--override-tensor`, `--n-cpu-moe` or KoboldCpp's `--moecpu` make, still counts every layer as offloaded and puts the tensors it moves into that buffer; such a run is judged against the weights, as before this rule.

Otherwise the basis stays the weights: without a layer line (LM Studio, or Ollama's own account alone), after a load that left layers or cache on the CPU, after a reload (only the last load's host buffer is compared with the tables), when either model buffer line is missing, when the size of the tables is unknown (a weight file that is not a readable GGUF, or a table of a type the header reader has no size for), or with a host buffer larger than the tables. There is no floor under the basis: the tables bound what is subtracted, so a model whose tables are more than half of its weights is judged against the rest. The evidence record says which basis judged the run. `rise_basis` is `weights` or `weights_minus_host_buffer`, and `rise_basis_mib` is the amount that `fit.min_gpu_weight_fraction` was applied to. For `weights_minus_host_buffer`, `host_model_buffer_mib` is the amount subtracted.

Records published before this rule have no `rise_basis`; they were judged against the weights, and they keep the verdicts they recorded. Their records carry no size of the input tables either, and their GGUF files were deleted after the runs. Recomputed from their bundles with the size of MedGemma's two tables that its GGUF facts give (262,144 tokens of 2,560 values and 42 layers of 256 more, both at Q8_0: 3,536 MiB, the host buffer of its log), 2 of the 17 published measured jobs would change. These are MedGemma 2 E4B on Ollama 0.40.21 and on KoboldCpp 1.125.1 of [2026-12-04](../../docs/results/README.md#hardware-fit-of-gpt-oss-20b-and-medgemma-2-e4b-on-windows-2026-12-04). Their rises of 5,287 and 5,993 MiB exceed 80 % of the 4,097 MiB basis, so they would be `in_vram` and `backend_confirmed` instead of `not_assessed` with `gpu_use_below_weights`, and their jobs would succeed. The LM Studio job of that model has no layer line, so its basis stays the weights and its verdict stays `not_assessed`. No other verdict changes, whatever the size of their tables: the other 14 jobs have no layer line, their requests did not all complete, or their rise already exceeded 80 % of the weights. The rule changes how the readings are judged, not what a run measures, and every record names its basis, so the experiment stays at version 1.

After preflight validates the optional matched prediction and verifies the artifact against its lock, the evidence is written to `fit/metadata.json` in every outcome, also when the launch fails. The samples are written to `fit/telemetry.json` when a launch was attempted, so a job refused before the launch has no sample file. A job that ends earlier leaves no evidence file: a job skipped when it runs, a placeholder left in the run config, a failed host check, or an artifact that does not match its lock. Both files are exported into the published bundle.

### Reading a fit record

Use `fit_class` for the strength of the claim. The existing `verdict`, individual readings and job status are also present. Earlier public bundles retain their original fields. A record that has no `rise_basis` field predates it and was judged against the weights; a `rise_basis` of `null` means that no verdict was drawn: in a fixture run, in a job refused before the launch, or in a run whose requests did not all complete.

| Fit class | Evidence |
|---|---|
| `projected` | Arithmetic in the projection metadata, with a frozen candidate set and declared policy. |
| `backend_confirmed` | The workload succeeded, peak and rise checks passed, and the runtime reported full layer placement or full VRAM residency. The raw layer counts, CPU buffers and Ollama byte counts show what that runtime can confirm. Full layer placement is not every weight: with a `rise_basis` of `weights_minus_host_buffer`, the input embedding tables (`host_model_buffer_mib`) stayed in host memory, and the report and the results index give their size beside the layer count. |
| `telemetry_consistent` | The workload succeeded and sampled device memory passed both checks. The runtime supplied no placement report. |
| `capacity_failure` | The verified weights exceeded free space after reserve, the sampled peak exceeded the limit, or the failed backend explicitly logged a GPU out-of-memory error. |
| `placement_failure` | The runtime reported layers or KV cache on the CPU, or reported that part of the model was in RAM. |
| `loader_failure` | A failed startup or set of failed requests included a model-loader diagnostic. An unsupported architecture has its own reason, `unsupported_model_architecture`. |
| `inconclusive` | Evidence is missing, a required usage target was missed, or execution failed without an attributable fit result. |

`failure_stage` identifies preflight, backend startup, model load, GPU allocation, request execution, context validation or the fit check. A small VRAM rise alone cannot establish a loader or capacity failure. A completed run that fails a fit requirement still has a failed worker status. Historical Inkling 2 Mini on Ollama 0.40.17 is an example where the archived `gpu_use_below_weights` verdict and the operator's loader diagnosis must be read together.

`prompt_usage` lists the configured window, reserved output, min/max backend-reported input and output lengths, largest paired input + output count, and request denominators. Ranges cover successful non-warmup requests. A missing count stays null. `headroom_mib` is reported device total minus reserve minus sampled peak. `sampler_interval_s`, layer and buffer counts, and reported KV key/value precisions in `cache_types` accompany it. An empty cache type list means the log omitted precision. The baseline includes the desktop, driver and other users of the GPU. `other_compute_mib_after_requests` is a separate snapshot of compute processes outside the identified backend tree on that card, taken while the backend is still loaded. It excludes graphics and driver allocations and is null when attribution is unavailable. The harness does not subtract this snapshot from the peak.

### Context boundary study

Start from a real measured case with a pinned artifact and backend. In its run config set `context_tokens` to the largest configured window to test, up to the model's catalog limit. The study uses a fresh managed launch for each tier and one unscored request with no warmup. For an 8,192-token limit, defaults request actual input lengths of 2,048, 4,096 and 8,000 tokens, each within 64 tokens, reserving 128 output tokens. The corresponding configured windows are 2,240, 4,288 and 8,192. With a higher supported ceiling, the generated campaign continues through doubling windows and ends at the declared ceiling. Jobs run in order and stop on failure. Hold the artifact, engine build, sampler interval, call options and hardware/power mode fixed across a sweep.

The following commands assume your filled-in case lives at `configs/local/fit-case.json` and your inventory names the configured machine `raider-ubuntu`. Use a new output directory for each sweep.

```bash
python -m llm_eval.experiments.hardware_fit.study prepare \
  --case configs/local/fit-case.json --inventory configs/targets/local.example.json \
  --hardware raider-ubuntu --out configs/local/fit-boundary
python -m llm_eval plan --campaign configs/local/fit-boundary/campaign.json
python -m llm_eval run --campaign configs/local/fit-boundary/campaign.json
```

The generator writes deterministic text into hashed suite files. Acceptance uses the counts from the serving tokenizer. Every measured request must complete, report an input count inside the requested band, produce 1 through the reserved number of output tokens, and leave space for the entire output reserve. If usage is missing or the tokenizer misses the band, the point is inconclusive with `context_target_unverified`. Inspect the observed range, adjust the padding in a fresh copy of the generated suite, and plan a new campaign. Use the final passing observed range and the first failure stage when reporting a boundary. A sweep that reaches its ceiling establishes a lower bound at the tested workload.

### Comparing projections with observations

A measured case can freeze a `prediction` with the candidate set path in `data`, the exact `candidate_id`, and an optional projection `policy`. The [Ollama case](cases/measured-ollama.json) includes one. Set the assumed device baseline and cache/compute policy before running. At each tier the harness checks the hashes and sizes of all weight files against the selected candidate and uses its architecture at the actual configured window. The comparison concerns GPU VRAM only. The job exports the predicted headroom and fit, signed headroom error (sampled after-reserve headroom minus predicted headroom) and a false-fit indicator in `fit/metadata.json`. The projection counts every weight in VRAM, so a run whose host model buffer holds 10 % or more of the weights gives no headroom error: `headroom_excluded` is then `host_model_buffer`. Token tables of a few percent of the weights stay in the comparison.

Each new report includes a fit evidence table and exports `hardware-fit-summary.json` with counts and errors by runtime. Combine multiple tier reports or campaigns with the following command.

```bash
python -m llm_eval.experiments.hardware_fit.study summarize \
  docs/results/hardware-fit/*/raw/measurements.jsonl.gz
```

The summary groups by runtime and backend version, counts the latest attempt of each supplied job once, and separates matched predictions from assessed predicted fits. A false fit is a predicted fit followed by a capacity or reported placement failure. Loader failures, missing evidence and telemetry-only fit contribute no false-fit denominator. Sampled headroom errors require confirmed placement and a completed workload, including a reserve breach with that placement. Pairs left out for their host model buffer are counted in `headroom_pairs_excluded`. Older bundles with no frozen prediction remain unmatched. The signed mean measures bias and the absolute mean gives its magnitude in MiB.

## Running

The software smoke plans and runs on any machine. It uses the fictional candidate set and is labelled synthetic:

```bash
python -m llm_eval plan --campaign campaigns/hardware-fit-smoke.json
python -m llm_eval run --campaign campaigns/hardware-fit-smoke.json
```

The projection for the MSI Raider on native Windows uses the real candidate set. It needs no GPU, but it is a real job: the worker checks that the host OS matches the hardware configuration, that the checkout is clean and that the machine is on AC power. Its case, [cases/projection-measured-models.json](cases/projection-measured-models.json), declares `gpu_baseline_gib` 2.06. That is the sum of two amounts the profile does not carry. The Windows desktop of that laptop held 1994 MiB (1.95 GiB) of VRAM before the measured run of 2026-11-22 that [docs/VALIDATION.md](../../docs/VALIDATION.md) records. And the profile's nominal 24 GiB is 113 MiB (0.11 GiB) more than the 24463 MiB the card reports. The measured capacity check uses the reported total and counts every process on the card, so a projection that leaves either amount out shortlists artifacts that a measured run then fails. On your host, set it to the memory `nvidia-smi` shows in use before a run, plus the difference between `gpu.vram_gib` and the total it shows.

```bash
python -m llm_eval plan --campaign configs/examples/hardware-fit/raider-windows-projection.json
python -m llm_eval run --campaign configs/examples/hardware-fit/raider-windows-projection.json
```

A measured campaign needs what a model-offloading campaign needs: an installed harness, a downloaded and locked artifact, and a run config with the exact backend version, tokenizer revision, chat template hash, placement notes and hardware attestation. Take the artifact from the projection's shortlist, copy the template case and run config, and fill them from the lock.

## Limits

- **The published measured results cover six artifacts, one per model.** From WSL2: `qwen38-27b` at UD-Q4_K_XL on KoboldCpp, Ollama and LM Studio on 2026-11-23, with two projections ([results](../../docs/results/README.md#hardware-fit-on-ollama-and-lm-studio-in-wsl2-of-2026-11-23)), and `muse-glimmer-30b` at KQuant Q4_K_M and `inkling2-mini-26b` at IQ4_NL on the same three harnesses on 2026-11-24, with `qwen38-27b` again on KoboldCpp 1.125.1 and Ollama 0.40.17 ([results](../../docs/results/README.md#hardware-fit-of-muse-glimmer-30b-and-inkling-2-mini-in-wsl2-of-2026-11-24)). From native Windows: `gpt-oss-20b` at MXFP4 and `medgemma2-e4b` at Q8_0 on Ollama 0.40.21, KoboldCpp 1.125.1 and LM Studio 0.4.29+2 on 2026-12-04 ([results](../../docs/results/README.md#hardware-fit-of-gpt-oss-20b-and-medgemma-2-e4b-on-windows-2026-12-04)), and all five artifacts on Ollama 0.40.21, KoboldCpp 1.126.1, llama.cpp `1579b02`, ik_llama.cpp `40d4ad0` and LM Studio 0.4.30+2 on 2026-12-11, with greedy sampling and a projection for native Windows ([results](../../docs/results/README.md#hardware-fit-of-five-models-on-five-platforms-windows-2026-12-11)), which WSL2 repeated on 2026-12-18 and 2026-12-19 ([results](../../docs/results/README.md#categorization-summarization-visual-analysis-and-hardware-fit-in-wsl2-on-five-platforms-2026-12-18-and-2026-12-19)). The sixth, `muse-glimmer15-30b` at INT4 Q4_K, ran on both systems on 2026-12-23, on Ollama 0.40.25, KoboldCpp 1.126.1 (Windows) and 1.126.2 (WSL2), llama.cpp `868803e` and LM Studio 0.4.32+3 (Windows) and 0.4.30+2 (WSL2); ik_llama.cpp `40d4ad0` does not start with it ([results](../../docs/results/README.md#muse-glimmer-15-30b-on-five-platforms-windows-and-wsl2-2026-12-23)). On 2026-12-24 it ran on ik_llama.cpp `4b410dc` and KoboldCpp 1.127.1 ([results](../../docs/results/README.md#muse-glimmer-15-30b-on-newer-ik_llamacpp-and-koboldcpp-windows-and-wsl2-2026-12-24)). The measured best fit of the results index therefore compares six models at one quantization each, not the quantizations of a model, and only `qwen38-27b` is in the candidate set of the projection. No result is published for native Ubuntu; the native Windows runs of 2026-11-22 that [docs/VALIDATION.md](../../docs/VALIDATION.md#hardware-fit) records are validation runs.
- **In WSL2 the measured free disk space can be virtual.** The guest's filesystem is a virtual disk that grows on a Windows volume, and it reports its own free space, not that volume's. When the Windows volume is the real limit, declare `disk_free_gib` or point `artifact_root` at a directory on that volume.
- **The profile's VRAM is the nominal size.** The projection subtracts from `gpu.vram_gib` of the profile; the measured capacity check subtracts from the total the card reports, which can be smaller. The difference belongs in `gpu_baseline_gib`.
- **The cache estimate is an upper bound for some models.** It counts every layer's key and value elements for the whole context. Layers with a sliding window keep less, so the projection overestimates the cache of such models (the candidate set records `sliding_window_tokens`) and can call an artifact too large that would fit.
- **The compute buffer is a declared constant.** Engines size it from the batch size, the context and the architecture. A measured run records the size the engine printed.
- **A projection is not a measurement.** It says what should fit under the declared policy. Only a measured run shows that an artifact stayed inside VRAM and what it scores.
- **The shortlist order is a heuristic.** It does not use any quality score.
- **The VRAM counter is device-wide and sampled.** Every process on the GPU counts, and a peak shorter than the sampling interval can be missed. The capacity rule therefore keeps the profile reserve free instead of testing for an exact fit.
- **Placement is what the backend reported.** It is read from log lines and from Ollama's own account, not measured per layer. Only buffers on a numbered CUDA device count as GPU memory.
- **One card is judged.** The evidence reads the `nvidia-smi` row with the index of `launch.gpu`. `nvidia-smi` numbers cards in bus order and CUDA can number unequal cards differently, so check the index on a host with more than one card. A model spread over several cards is not assessed.
- **A managed LM Studio launch keeps no placement lines.** The backend log of a managed launch holds the supervisor's line only, not the output of LM Studio's model load. The verdict of such a run rests on the capacity and rise checks unless `fit.require_layer_evidence` is set, in which case the run fails as `placement_unobserved`. Its rise is always judged against the weights, so a model that keeps much of its weights in host memory, such as MedGemma 2 E4B, fails the rise check on LM Studio.
- **ik_llama.cpp maps the host part of a file as one range.** Its source at commit `40d4ad0`, the catalog pin on 2026-12-11, prints its weight buffers as `llm_load_tensors: %10s buffer size = %8.2f MiB`, with `(total of N resident buffers)` or `(deferred, stays on file)` after a host buffer, and the parser reads these lines as model buffers. With memory mapping, its default, ik_llama.cpp maps one range of each file from the first to the last tensor that stays in host memory. When the token and per-layer tables are not adjacent in the file, its host buffer also holds the tensors between them, is larger than the tables, and the rise is judged against the weights. Tables of a quantization type of ik_llama.cpp only have no size in the header reader, with the same result. In the first published ik_llama.cpp runs, of [2026-12-11](../../docs/results/README.md#hardware-fit-of-five-models-on-five-platforms-windows-2026-12-11), the host buffer of each of the five models was the size of its tables, 3,536.00 MiB for MedGemma 2 E4B, so each run was judged against the weights less that buffer.
- **Paging on Windows is not ruled out by the counter alone.** The NVIDIA driver can move allocations into shared system memory when dedicated VRAM is exhausted. Keeping the reserve free is the guard against that; the harness does not read shared GPU memory.
