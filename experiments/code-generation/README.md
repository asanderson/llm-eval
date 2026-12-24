# Code generation

[Top 5 model and server combinations by hardware and OS](../../docs/RANKINGS.md#code-generation)

Measure whether a local model writes a working function, at five model sizes of one machine. A case starts one model server on one locked model file, asks for six small Python functions from a frozen suite, checks every reply without running it, and then runs the hidden tests of the saved programs in an isolated container. The weight bytes of the file decide the tier of a case. `small`, `medium` and `large` fit in the GPU's memory. `xlarge` does not fit there but fits in the GPU and host memory together, and runs the way the [model offloading experiment](../model-offloading/README.md) runs its models. `2xlarge` fits in neither, so the server reads weights from the drive while it generates.

The plugin has three modes. `fixture` replays the suite's reference solutions through the scheduler and the report on any host. `generate` measures a model through llama.cpp, ik_llama.cpp, KoboldCpp, LM Studio or Ollama. `grade` tests the saved programs of an earlier attempt: of every run beyond VRAM, which leaves its tests to a later job, and of a run on a host that had no container runtime.

**Five of the eleven harnesses of the catalog are measured.** A tier is a statement about one locked GGUF file, so this version measures the harnesses that load such a file. A case for vLLM, SGLang, KTransformers, Accelerate, AirLLM or Strata is refused when it is planned: they load safetensors or converted artifacts, or they speak the worker protocol, and the request loop of this experiment speaks the Ollama and OpenAI protocols. Whether to add them is an open decision of the [plan](../../docs/superpowers/plans/2026-12-07-code-generation.md#open-decisions); AirLLM, which streams layers from the drive, is the first candidate for the disk lane.

**The fixture case measures no model.** Its replies are the reference solutions of the suite. Its scores show that the software checks, schedules and reports; they say nothing about a model, a GPU or a server. The original suite is a small contract check, not a representative or held-out benchmark.

![Code generation tiers: a locked artifact and the hardware profile decide one of five tiers; small, medium and large run in the control lane with every layer on the GPU, xlarge in the offload lane on the GPU and host memory, 2xlarge in the disk lane; every job then runs the frozen suite on a managed server, tests the saved programs in an isolated container and reports one row.](../../diagrams/code-generation-tiers.png)

[Mermaid source of the diagram](../../diagrams/code-generation-tiers.md).

## Tiers

The tier of a case follows from the weight bytes in its artifact lock and from the [hardware profile](../../configs/hardware/msi-raider-18-hx-ai.json) of the job. The sizes in brackets are those of the MSI Raider: 24 GiB of VRAM, a GPU budget of 22 GiB, and a host memory budget of 52 GiB on a native OS and 46 GiB in the WSL2 guest.

| Tier | Weight bytes of the locked artifact | Lane | What the case asks of the server | Verdict of a completed run |
|---|---|---|---|---|
| `small` | up to a quarter of the VRAM (6 GiB) | control | every layer on the GPU | `in_vram` or `not_in_vram` |
| `medium` | above that, up to half of the VRAM (12 GiB) | control | every layer on the GPU | `in_vram` or `not_in_vram` |
| `large` | above that, up to 85 % of the GPU budget (18.7 GiB) | control | every layer on the GPU | `in_vram` or `not_in_vram` |
| `xlarge` | above the VRAM (24 GiB), up to the GPU budget plus the host budget (74 GiB; 68 GiB under WSL2) | offload | a stated number of layers, or share, on the GPU and the rest in host memory | `offloaded_resident`, `offloaded_paging` or `offloaded_unknown` |
| `2xlarge` | above the GPU budget plus the host budget | disk | the same, with weights left on the drive | `disk_streamed`, `disk_read_once` or `disk_unobserved` |

- A case states its tier in `placement.tier`. Planning checks the statement against the lock as soon as the lock exists, and refuses a case whose weights belong to another tier. The lanes are those of the [methodology](../../docs/METHODOLOGY.md#questions-and-lanes).
- Weights between the `large` bound and the VRAM (18.7 to 24 GiB on the Raider) belong to no tier. They fill the GPU without room for the cache and the compute buffers, so a run with them would decide nothing about fit. Choose another quantization.
- The bounds come from the profile and the OS of the job, so one file can be `xlarge` on native Windows and `2xlarge` under WSL2. Prefer files that keep one tier on every OS you measure.
- The tier is arithmetic on bytes. The verdict is evidence from the run: [Placement evidence](#placement-evidence).
- A `2xlarge` file is only certain to be read from the drive during generation when it exceeds the installed memory too (about 88 GiB of VRAM and RAM on the Raider). The verdict says which happened. It is `disk_streamed` when, after the server was ready, the system read more bytes from the drive than the weights hold, which one reading of the file cannot do. It is `disk_read_once` when it read fewer: nothing then shows that the run needed the drive.

## Test data

[Six original tasks](workloads/original-v1.json) under CC0, written for this repository: collapse runs of whitespace, parse a duration such as `1h30m`, the `k` most frequent words, merge intervals, the Luhn checksum, and a slug function with a bug to repair. Each task has a signature, examples, a line budget, [hidden tests](workloads/original-v1/tests) of 6 to 11 calls and a [reference solution](workloads/original-v1/solutions). The suite pins the SHA-256 of every test and solution file. The model sees the task text, the signature and the examples; it never sees the tests or the solution.

Six short functions separate a model that follows a contract from one that does not. They do not rank models that both do. For a decision, add tasks from the code you work on, with hidden tests of your own, in a suite outside the repository, and keep the suite hash beside every result. [Test-data reporting guide](../../docs/TEST_DATA.md).

## Run the fixture campaign

From the repository root, on Windows, Ubuntu, or WSL:

```bash
python -m pip install -e ".[telemetry,reporting]"
python -m llm_eval plan --campaign campaigns/code-generation-smoke.json
python -m llm_eval run --campaign campaigns/code-generation-smoke.json
```

No model server and no container is used. The campaign has one job with two measured passes over the suite. Requests remain marked synthetic, and timing and token measurements remain `null`. The fixture inventory is an execution placeholder; it is not evidence that the named Raider hardware was tested. Automatic publication is disabled.

To regenerate the experiment report from the printed campaign directory:

```bash
python -m llm_eval report --input results/CAMPAIGN/experiments/code-code-generation-1
```

## Local model campaigns

| Host environment | In VRAM (small, medium, large) | xlarge | 2xlarge |
|---|---|---|---|
| Native Windows 11 | [campaign-in-vram](../../configs/examples/code-generation/raider-windows/campaign-in-vram.json) | [campaign-xlarge](../../configs/examples/code-generation/raider-windows/campaign-xlarge.json) | [campaign-2xlarge](../../configs/examples/code-generation/raider-windows/campaign-2xlarge.json) |
| WSL2 / Ubuntu 26.04 | [campaign-in-vram](../../configs/examples/code-generation/raider-wsl/campaign-in-vram.json) | [campaign-xlarge](../../configs/examples/code-generation/raider-wsl/campaign-xlarge.json) | [campaign-2xlarge](../../configs/examples/code-generation/raider-wsl/campaign-2xlarge.json) |
| Native Ubuntu 26.04 | [campaign-in-vram](../../configs/examples/code-generation/raider-ubuntu/campaign-in-vram.json) | [campaign-xlarge](../../configs/examples/code-generation/raider-ubuntu/campaign-xlarge.json) | [campaign-2xlarge](../../configs/examples/code-generation/raider-ubuntu/campaign-2xlarge.json) |

The checked-in campaigns run the first model of each tier in the [matrix](matrix.json) on all five harnesses: 15 jobs in VRAM, 5 for `xlarge` and 5 for `2xlarge`. The matrix names 16 model files in all, two to four for each tier, chosen on 2026-12-09 by published benchmark scores and confirmed on 2026-12-23, when the owner added one: the [candidate review](../../docs/candidates/code-generation.md) gives the evidence for each, [`model-evidence.json`](model-evidence.json) records the scores with their sources, and `python scripts/code_generation_evidence.py check --dir DIR` recomputes them from the leaderboard files that its `fetch` command downloads. These are editable candidate slots. No model download, load, or successful run is implied by a candidate name, validation has no publisher restriction, and the [candidate table](../../docs/MODEL_CANDIDATES.md#code-generation) says what is known about each file.

The cases, the manifest and the campaigns are written by a script, so that every case of the matrix has the same shape:

```bash
python scripts/code_generation_cases.py --check
python scripts/code_generation_cases.py --out configs/local/code-generation --hardware-config raider-windows --pins configs/local/code-generation/pins.json
python scripts/code_generation_cases.py --out configs/local/code-generation --cases "llamacpp-xlarge-*" --campaign xlarge-llamacpp
python scripts/code_generation_cases.py --out configs/local/code-generation --grade-from results/CAMPAIGN
```

The first command reports whether the checked-in examples are what the matrix generates. The second writes an operator-owned copy for one OS, with every model of the matrix on every harness and the provenance values of a pins file; it keeps an `inventory.json` that is already there, with the attestation the operator wrote into it. The third writes a campaign over the cases of that copy whose names match: `--each` in place of `--campaign NAME` gives every matching case a campaign of its own, and `--probe` makes the campaign run short copies of the cases (one pass, no warmup, 16 output tokens, at most half an hour for a request, no grading), which show where a server puts a model before the measured run. The fourth adds the grade cases and the grade campaign of finished campaigns whose jobs left their tests to a later job, as [the grading lane](#the-grading-lane) describes. See the [copy-and-run instructions](../../configs/examples/code-generation/README.md). `plan` accepts explicit `REPLACE_WITH_...` provenance placeholders so the examples can be inspected. Real execution refuses unresolved model revision, artifact hash, template hash, backend version, quantization, placement or served-model placeholders before it starts a server.

A `generate` job starts its own server. It verifies the artifact against its lock, starts the harness that the [platform setup](../../docs/PLATFORMS.md#code-generation-tiers) installed on the locked file with the placement the case states, runs the suite, stops the server and then, when its case holds a `grade` block, grades. Ollama loads a model on its first request, so the job first asks it to load the model, within `placement.load_timeout_s`; the other harnesses load the model before they report ready. On every harness the load is therefore no part of a measured request. The job talks only to the literal loopback endpoint of its case and downloads nothing.

## Case settings

| Setting | Meaning |
|---|---|
| `placement.tier` | `small`, `medium`, `large`, `xlarge` or `2xlarge`. Checked against the lock; decides the lane and the verdict. |
| `placement.artifact_root`, `placement.artifact_lock` | The directory of one model variant and the lock that `python -m llm_eval lock` wrote for it. The job verifies every file against the lock before it starts the server. For `xlarge` and `2xlarge` it also applies the model-offloading rule that the weights exceed the VRAM. |
| `placement.launch.model_file` | The weight file inside the artifact root; for a GGUF split into parts, the first part. |
| `placement.launch.gpu_layers` | llama.cpp, ik_llama.cpp, KoboldCpp and Ollama. `999` in VRAM (every layer); 0 to 998 for `xlarge` and `2xlarge`, stated explicitly. |
| `placement.launch.gpu_offload` | LM Studio, which takes a share and not a layer count. `max` in VRAM; a number from 0 to below 1 for `xlarge` and `2xlarge`. |
| `placement.launch.threads`, `placement.launch.gpu`, `placement.launch.import_mode` | CPU threads, the GPU index, and how LM Studio imports the file, as in the [platform workflows](../../docs/WORKFLOWS.md). Extra engine arguments are refused: they could change the placement the tier states. |
| `placement.load_timeout_s` | Optional. Seconds the harness may take to import and load the file before the job gives up, 60 to 86,400, default 900. The generated cases allow 1,800 for `xlarge` and 7,200 for `2xlarge`. |
| `installation_state` | Optional, at the top level of the case as in hardware fit: the path of the harness's installation state. Default: `.platforms/OS_ID/PLATFORM/state.json`, which `llm-eval setup --campaign` writes. Setup and the readiness check read the same field. |
| `config.model_sha256` | The SHA-256 of the locked weight file. For an artifact of several weight files, the digest of the lock. Planning refuses another value once the lock exists. |
| `config.request_options` | Extra request fields. Ollama takes a reasoning switch with a request, `think`. The script writes it only for a model whose matrix entry sets `think`, and none does: every harness then measures the model's own behaviour, since the other four take no such field with a request. |
| `grade.image`, `grade.timeout_s` | Present: the job tests its saved programs in this container image, with this time limit in seconds for one call of a program (1 to 600, default 10). Absent: the job is not graded. |
| `save_outputs` | Must be `true` for `generate`, and for a graded fixture: the tests run on the saved replies. Reports leave replies out unless a campaign sets `include_outputs`. |
| `repeats`, `warmups`, `max_output_tokens` | As in the other content experiments. The generated `2xlarge` cases use one measured pass, no warmup and a smaller output cap, because every token of such a run may read from the drive. |

## Reply contract and static checks

The prompt asks for exactly one fenced code block tagged `python` that holds a complete module with the required function, and nothing else. The first block tagged `python`, `py` or `python3` is the program; when its fence is indented, as inside a list, that indentation is taken off the program, as Markdown does. A reply without such a block is invalid: it fails the attempt, as an unparsable reply does in the other content experiments, and counts against the model.

Each program is parsed, never run, in the job that generated it:

| Field | Meaning |
|---|---|
| `format_valid`, `code_blocks` | A tagged block was found; the number of fenced blocks in the reply. |
| `parses`, `syntax_error` | The program is valid Python syntax for the interpreter of the harness; the kind of error if not. |
| `entry_point_defined`, `parameters_match` | A module-level function has the task's name; its positional parameters have the task's names, with no `*args`, `**kwargs` or keyword-only parameter. |
| `placeholder_body` | The function body is only a docstring, `pass`, `...` or `raise NotImplementedError`. |
| `forbidden_names` | Imports, calls and names the prompt rules out, such as `import os`, `open()` or `.__class__`. The prompt names every one of them, so a program fails this check only for a rule it was given. |
| `code_lines`, `within_line_budget` | Non-blank lines of the program, and whether they stay within the task's budget. |
| `static_pass` | Every check above holds. |

These are facts about text. A program that passes all of them can still compute the wrong answer, and the list of forbidden names is a check that the model followed the prompt, not a sandbox. Only the hidden tests say whether a program works.

## The grading lane

Generated code never runs in the harness process, and never on the host outside a container. Build the grading image once on each host; it holds a Python interpreter and [one script](../../containers/code-generation/run_tests.py):

```bash
docker build -t llm-eval-code-grader containers/code-generation
```

A graded job resolves the image to its local ID before it loads the model, so a missing image or a stopped Docker ends the job in seconds. The [readiness check](../../docs/READINESS.md) of a campaign that grades asks for the Docker CLI and a reachable daemon; it does not look for the image. After the server has stopped, each program of a measured repetition that passed the static checks runs in a container of its own: no network, a read-only root, no capabilities, an unprivileged user, one CPU, 1 GiB of memory, 64 processes, a limit of processor seconds equal to its wall-clock limit, no log kept by Docker, and read-only mounts of the program and of its task's tests. The script in the container writes a start line before it loads the program and one JSON line of counts at the end. What a program prints is dropped inside the container, the harness reads at most 1 MiB of the container's output, and it accepts the line only when every field has the expected form. A row then carries:

| `grade_status` | Meaning |
|---|---|
| `passed` | Every hidden call returned the expected value or raised the expected exception. |
| `failed` | At least one call did not; `tests_passed` and `test_failures` say which. |
| `load_error` | The module could not be loaded, or does not define the function. |
| `timeout` | The container exceeded its wall-clock limit and was removed. A single call that exceeds `grade.timeout_s` normally counts as a failed call, not as this: the limit interrupts a call again every second. Two kinds of program still run to the wall-clock limit and lose the calls they would have passed: one that catches every exception, the limit's own included, and one that spends the time inside a single built-in operation such as `sum(range(10 ** 12))`, which the interpreter does not interrupt. |
| `crashed` | The container was killed, or its script started the program and then ended without a result, as it does when a program ends the process or breaks the interpreter. A program that fills memory normally fails its calls with `MemoryError` instead: the script keeps a reserve of memory to record that. |
| `not_run` | The program failed the static checks, or the row holds no valid reply. Its tests count as not passed. |
| `grader_error` | The container never started the program (its output has no start line: Docker or the image failed), or the saved reply is not the program that was checked. This fails the job, not the model. |

**In VRAM a job grades itself; beyond VRAM a later job does.** A job with a `grade` block needs the Docker daemon from its start, because it resolves the image before it loads the model. On Windows that daemon runs in Docker Desktop's Linux virtual machine, and under WSL2 it runs in the virtual machine that also holds the server; either way it takes memory of the host while the model runs (how much was not measured here). In the `xlarge` and `2xlarge` tiers the memory of the host is what a job measures. The [matrix](matrix.json) therefore sets `late_grading` for these two tiers, and the script writes their cases without a `grade` block: run their campaigns with Docker stopped, then start Docker and grade. The owner decided this on 2026-12-17.

```bash
python scripts/code_generation_cases.py --out configs/local/code-generation --grade-from results/campaign-TIME-ID
python -m llm_eval run --campaign configs/local/code-generation/campaign-grade-ID.json
```

The first command reads a finished campaign directory. For the latest attempt of every `generate` job that ran without a `grade` block and saved a reply, it writes one case `grade-ID-CASE.json` into the operator-owned copy, and one campaign `campaign-grade-ID.json` that runs these cases; `ID` is the last part of the directory's name. It prints `not graded:` with the reason for every other job, such as one whose server answered no request or a probe, and it leaves the copy's `inventory.json` alone. It takes several directories at once when `--campaign NAME` names their common grade campaign, `campaign-grade-NAME.json`.

To write a grade case by hand instead, copy [`cases/grade.example.json`](cases/grade.example.json) next to a local campaign, set `output_manifest` to the `requests.jsonl` of the finished `generate` attempt and the identity to that of the graded case, and run a campaign with mode `grade`. A grade job needs Docker, but no GPU and no model. It is a campaign job like any other: it runs on one of the three measured environments under a hardware configuration of that OS, with the telemetry extra installed, a clean checkout, and AC power where the profile asks for it. The grade job refuses an identity other than the graded attempt's, so that no result appears under another model's name, and rows of tasks that are not in the suite. From the graded attempt it takes the tier and the verdict only in the forms this plugin writes, and it takes the list of tasks from the suite. It writes a new attempt; it never changes the attempt it grades. Its rows repeat the generation timings, so one row reads as a full result. [Security notes](../../docs/SECURITY.md#code-generation-grading).

## Placement evidence

Every `generate` job returns a placement record with its result:

- the weight bytes and file count of the lock, the tier and its bounds on this profile;
- the GPU memory in use before the server started, the highest sampled value while it ran, their difference, and whether the peak stayed within the VRAM minus the profile's reserve;
- what the backend logged about the load (layers on the GPU, model and cache buffers), and for Ollama what `/api/ps` reports;
- whether memory was paged, by the rules of model offloading: the swap counters on native Linux, and an operator attestation on native Windows. Under WSL2 the swap counters of the guest can show paging, and only an attestation of the Windows host can rule it out; the record keeps the guest's reading (`sampled_swap_activity`) and the attested peak of the Windows host;
- the bytes the system read from the drive, for the load (until the server was ready) and for the run (from then to the end of the last request).

In VRAM, the verdict is the [hardware fit](../hardware-fit/README.md) rule: the peak stayed within capacity, the backend reported no layer or cache on the CPU, and GPU memory rose by at least 80 % of the weight bytes (not of the lower basis that hardware fit uses when the input embedding tables stay in host memory). A run that fails it has `not_in_vram` with the reason, and the job fails; its measurements stay in the report under that verdict. As in hardware fit, a job starts no server when the reading before the launch already decides it: without a GPU reading (`gpu_memory_unobserved`), or with weights larger than the free VRAM (`artifact_exceeds_free_vram`). Beyond VRAM, a run cannot be in VRAM, so the verdict says what the host did instead: `offloaded_resident` (paging ruled out), `offloaded_paging` (paging seen), `offloaded_unknown` (no evidence either way), `disk_streamed` (weights were read from the drive again during the run), `disk_read_once` (they were not) or `disk_unobserved` (no disk counter). Any tier fails when the peak crossed the VRAM reserve, because the driver may then have spilled into shared memory. A server that answered no request gives `load_failed`: it never became ready (`backend_start_failed`), it refused to load the model (`model_load_failed`), or it was ready and then failed every request (`no_served_requests`); a cause that the backend log names replaces these. No tier verdict is given for such a run, whatever its counters show. The tasks stay in the denominators, so a harness that cannot load a tier is a recorded result and not a gap.

The VRAM counter is device-wide and sampled once a second, the disk counter is system-wide and counts a read of the swap file like a read of the model file, and placement is what the backend logged, not a per-layer measurement. The samples behind the record, the load included, are kept in `placement/telemetry.json` of the attempt; `telemetry.json` holds the window of the requests, as in the other experiments.

## Scores and denominators

`code-generation-summary.json` has one row for each job, from its latest attempt:

- `tier`, `lane`, `placement_verdict`, `weight_gib`, `host_paging`, `sampled_swap_activity`, `disk_read_gib`, `disk_read_run_gib`: the placement record.
- `distinct_tasks`, `failed_or_missing_tasks`: the planned tasks, and those whose first measured repetition is missing, failed or invalid.
- `format_valid_tasks`, `parsed_tasks`, `static_pass_tasks`, `static_pass_rate`, `forbidden_use_tasks`, `code_lines_median`: the static checks.
- `graded_tasks`, `tests_pass_tasks`, `pass_at_1`: tasks whose program passed every hidden test, over all planned tasks. `null` for a job that was not graded.
- `hidden_tests_passed_share`: hidden calls passed over hidden calls of the graded tasks.
- `tasks_passing_every_repetition`: tasks whose every measured repetition passed, a check of stability at temperature 0.
- `timing_all_measured_repetitions`: requests, median and p95 seconds, and median output tokens per second.

Quality uses the first measured repetition of every planned task, so a failed or missing task counts against the job. Timing uses every successful measured repetition. `quality_pass` of a row is the hidden-test result when the row was graded and the static result otherwise; `quality_basis` says which. The generic ranking of the report is off: a tier, a placement verdict and a test count do not reduce to one order. The [top-five guide](../../docs/RANKINGS.md#code-generation) ranks a run inside one tier and verdict, and only when every program of its first repetitions was tested: a run that graded itself by its own row, a run beyond VRAM by the row of the grade job that tested its attempt, under whichever hardware configuration that grade job was published.

## Exported evidence

Reports keep ids, hashes, checks, counts and timings. They leave out replies and programs unless the campaign sets `include_outputs`; the programs stay in the local attempt directory, where the grading lane reads them. Superseded attempts remain in the raw data, and only the latest attempt of a job contributes to the supplement.

## Verification

```bash
python -m unittest tests.test_code_generation
python scripts/code_generation_cases.py --check
python scripts/render_code_generation_diagram.py
```

The tests need no model, GPU or container: a loopback server stands in for the model, scripted readings for the GPU and a scripted runner for Docker. The tests of the container's script run it on programs written in this repository only, and are skipped on Windows, where the script's timer does not exist.
