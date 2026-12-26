# Local code generation campaigns

These examples measure code generation in five weight tiers on one machine. Each OS has three campaigns: `campaign-in-vram.json` (the `small`, `medium` and `large` tiers, 15 jobs), `campaign-xlarge.json` (5 jobs) and `campaign-2xlarge.json` (5 jobs). Each runs the first model of its tiers in the [matrix](../../../experiments/code-generation/matrix.json) on llama.cpp, ik_llama.cpp, KoboldCpp, LM Studio and Ollama. The cases of the three tiers in VRAM grade in their own job; the cases of `xlarge` and `2xlarge` carry no `grade` block, and [a later job grades them](#grade-the-runs-beyond-vram). Candidate names are editable slots, and all model provenance is deliberately unresolved. The files plan as shipped; real execution refuses unresolved provenance before it starts a server. No model or GPU measurements are included.

| Environment | Read-only planning command |
|---|---|
| Windows 11 | `python -m llm_eval plan --campaign configs/examples/code-generation/raider-windows/campaign-in-vram.json` |
| WSL2 / Ubuntu | `python -m llm_eval plan --campaign configs/examples/code-generation/raider-wsl/campaign-in-vram.json` |
| Native Ubuntu | `python -m llm_eval plan --campaign configs/examples/code-generation/raider-ubuntu/campaign-in-vram.json` |

Run from the repository root. The Python command and forward-slash paths also work in PowerShell. The inventory selects the repository's matching OS profile. All targets use the shared physical host identity `raider`, run one job at a time, and disable automatic publication. Do not edit the files here or under `experiments/code-generation/cases/`: `scripts/code_generation_cases.py` writes them from the matrix, and a test compares them.

## What a job needs

A `generate` job starts and stops its own model server, so it needs more than a content experiment whose server the operator starts:

1. **The harness, installed by setup.** `llm-eval setup --campaign FILE` installs the harnesses of a campaign's cases under `.platforms/OS_ID/PLATFORM/` and writes the installation state a job reads. LM Studio is installed by the operator at the pinned version; setup verifies it. [Platform notes](../../../docs/PLATFORMS.md#code-generation-tiers).
2. **The model file, locked.** One model variant in a directory of its own and the lock `python -m llm_eval lock` wrote for it. The generated cases expect `models/NAME/` and `artifacts/NAME.lock.json`, where `NAME` is the model id and quantization in lower case, such as `qwen25-coder-7b-q4_k_m`. A file that the catalog pins keeps the catalog's name: Qwen3.8-27B at Q8_0 lies in `models/qwen38-27b`, so that a [download manifest from the pins](../../../docs/MODELS.md#artifact-pins) serves this experiment and model offloading alike.
3. **The grading image.** `docker build -t llm-eval-code-grader containers/code-generation`, once on each host. A case of the three tiers in VRAM grades in its job, which needs Docker running from the start of the job. A case of `xlarge` or `2xlarge` is [graded by a later job](#grade-the-runs-beyond-vram), so that Docker can stay stopped while the model runs. On a host without Docker, remove the `grade` block from the in-VRAM cases as well and [grade later](../../../experiments/code-generation/README.md#the-grading-lane) on a host that has it.
4. **Free ports and no second copy of the harness.** The cases use ports 8120 (llama.cpp), 8121 (ik_llama.cpp), 8122 (KoboldCpp), 1234 (LM Studio) and 11435 (Ollama, with a model store of its own under the installation prefix). An Ollama of your own on port 11434 is left alone. A running LM Studio server blocks a managed LM Studio run: stop it first.

## Prepare an operator-owned copy

1. Write `configs/local/code-generation/pins.json` with what you fetched and installed. `models` is keyed by the model id and quantization in lower case; `harnesses` by the harness id of the matrix (`llamacpp`, `ik-llamacpp`, `koboldcpp`, `lmstudio`, `ollama`):

   ```json
   {
     "models_dir": "/absolute/path/to/models",
     "locks_dir": "/absolute/path/to/artifacts",
     "models": {
       "qwen25-coder-7b-q4_k_m": {
         "model_revision": "FULL_COMMIT_OF_THE_GGUF_REPOSITORY",
         "model_sha256": "SHA256_OF_THE_LOCKED_WEIGHT_FILE",
         "template_sha256": "SHA256_OF_THE_CHAT_TEMPLATE_IN_USE",
         "model_file": "Qwen2.5-Coder-7B-Instruct-Q4_K_M.gguf"
       }
     },
     "harnesses": {
       "llamacpp": {"backend_version": "EXACT_VERSION_OR_COMMIT"}
     }
   }
   ```

   `model_sha256` is the SHA-256 of the weight file as the lock records it; for a GGUF split into parts, the digest of the lock, which the first planning attempt names in its error if the value is wrong. For an `xlarge` or `2xlarge` model, add `gpu_layers` (and `gpu_offload` for LM Studio) once you have chosen the split; without them the tier's default of the matrix is used.
2. Generate the copy for your OS:

   ```bash
   python scripts/code_generation_cases.py --out configs/local/code-generation --hardware-config raider-windows --pins configs/local/code-generation/pins.json
   ```

   It writes one case for every model of the matrix on every harness, three campaigns that name those case files, and the inventory. A value the pins file does not give stays a `REPLACE_WITH_...` placeholder, so a job for a model you did not fetch refuses to run. Run the command again whenever the pins change: it keeps the `inventory.json` that is there, with what you wrote into it. To run part of the copy, let the script write a campaign over the cases whose names match, one campaign for each matching case, or short probes of them:

   ```bash
   python scripts/code_generation_cases.py --out configs/local/code-generation --cases "llamacpp-small-*" --campaign first
   python scripts/code_generation_cases.py --out configs/local/code-generation --cases "*-xlarge-*" --each
   python scripts/code_generation_cases.py --out configs/local/code-generation --cases "llamacpp-xlarge-*" --campaign probes --probe
   ```

   A case is named `HARNESS-TIER-MODEL`, and a pattern matches the whole name, so `llamacpp-*` does not select `ik-llamacpp-*`. The first command writes `campaign-first.json`; the second writes `campaign-CASE.json` for every `xlarge` case; the third writes `probe-CASE.json` for each match and `campaign-probes.json` that runs them.
3. Record hardware observations in the `attestation` of the inventory's hardware configuration: power mode, driver, the other programs that run and, on Windows, whether the host paged (`"paging": "none"` or `"observed"`), which the `xlarge` verdict uses there.
4. For WSL, fill `lock_root` with the shared Windows lock directory as described in the [WSL host reservation instructions](../../../docs/WSL_RAIDER_WALKTHROUGH.md#share-the-windows-physical-host-reservation).

## Choose the split of an offloaded model

`xlarge` and `2xlarge` cases state how much of the model goes on the GPU. Start from the tier's default, run a probe of the case (`--probe` above: one pass with 16 output tokens, minutes where a measured job takes much longer), and read the placement record of the job (`result.json` in its attempt directory): `peak_used_mib` must stay below `total_mib` minus `reserve_mib`, or the job fails with `vram_reserve_exceeded`. A probe ends as failed, because 16 tokens hold no program; its placement record is complete all the same. Raise `gpu_layers` while the peak leaves room; the layer count the backend logged is in `layers_offloaded` and `layers_total`. Put the chosen value in the pins file and generate the copy again. A probe and a changed split are other configurations than the measured case: keep their results apart, and do not publish a probe.

Probe every harness with the chosen value before its measured job, because with the same layers on the GPU the harnesses need different amounts of memory. In the [published offloading runs](../../../docs/results/README.md#model-offloading-of-thirteen-models-on-five-platforms-with-greedy-sampling-windows-2026-12-17-and-2026-12-18) with 20 of 61 layers of Gemma 4 31B, the peak of ik_llama.cpp lay 1,612 MiB above that of llama.cpp. A harness whose peak crosses the reserve, or leaves less than 768 MiB beside it, takes fewer layers, and the results name the value of each harness. That margin is for the desktop, which shares the GPU: between two published campaigns of 2026-12-17 the memory in use before a load rose from 1,003 to 1,704 MiB, and a measured job runs for hours. Look at the memory in use again before each measured job, and do not start the job beside a program that takes the margin away. The entry of a model in the pins file gives all harnesses the same value. For a harness that needs another one, generate a second copy in a directory of its own (`--out`), with the value under that harness in `harnesses` of its pins file, and select the case with `--cases`.

Expect a `2xlarge` job to take hours. Its cases use one measured pass, no warmup, a 1,024-token output cap and a 12-hour request limit. A harness that refuses to load the file, or runs out of memory, ends the job with `load_failed`: that is a result of the tier, and the report shows it.

## Run

```bash
python -m pip install -e ".[telemetry,reporting]"
python -m llm_eval plan --campaign configs/local/code-generation/campaign-in-vram.json
python -m llm_eval setup --campaign configs/local/code-generation/campaign-in-vram.json
python -m llm_eval run --campaign configs/local/code-generation/campaign-in-vram.json
```

Each job verifies its artifact against the lock, which reads every byte of the model, then starts the server, runs one warmup pass and three measured passes, stops the server and, in the three tiers in VRAM, grades. Ensure that no other measurement competes for the host. Use the printed campaign directory for status, resume, or report regeneration:

```bash
python -m llm_eval status --campaign-dir results/CAMPAIGN
python -m llm_eval resume --campaign-dir results/CAMPAIGN --retry-failed
python -m llm_eval report --input results/CAMPAIGN/experiments/code-code-generation-1
```

The report includes `code-generation-summary.json`, raw records, generic JSON/CSV summaries, and a manifest. Superseded attempts remain in raw data; only the latest attempt contributes to the supplement. A job whose model wrote a reply without a code block ends as failed, like any content job with an invalid reply, and still reports every row.

## Grade the runs beyond VRAM

`campaign-xlarge.json` and `campaign-2xlarge.json` measure how a model runs when its weights do not fit in VRAM, and the memory of the host is part of that measurement. Their cases therefore hold no `grade` block, their jobs need no Docker, and the readiness check asks for none: stop Docker before you run them (on Windows, quit Docker Desktop). When such a campaign has finished, start Docker and let a grade campaign test the replies it saved:

```bash
python scripts/code_generation_cases.py --out configs/local/code-generation --grade-from results/CAMPAIGN
python -m llm_eval run --campaign configs/local/code-generation/campaign-grade-ID.json
```

`CAMPAIGN` is the directory that `run` printed, such as `campaign-20261220T101500Z-1a2b3c4d`, and `ID` its last part, here `1a2b3c4d`. The first command writes one grade case for the latest attempt of every job that ran without grading and saved a reply, and the campaign that runs them. It prints `not graded:` and the reason for every other job: a job that graded itself, a job that never ran, or a job whose server answered no request and so saved nothing to test. A grade job needs Docker and neither a GPU nor a model. Its row in the report repeats the tier, the placement verdict and the timings of the run it graded and adds the hidden tests passed; publish its report beside the report of the run.

For a software-only check without a model server, use [the fixture campaign](../../../campaigns/code-generation-smoke.json). See the [experiment guide](../../../experiments/code-generation/README.md) for the tiers, the settings, the checks and the grading lane.
