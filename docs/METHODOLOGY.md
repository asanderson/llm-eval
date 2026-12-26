# Experimental methodology

[Review the ten experiments and proposed next measurements](EXPERIMENT_REVIEW.md) · [See the published top five](RANKINGS.md)

## Choose a configuration when accuracy comes first

Begin with the [test data and scoring objective for each experiment](TEST_DATA.md). Fix the physical host, OS, memory budget, target workload and mandatory service limits before choosing models. Select a reference on development data. Pair the finalists on the same unseen sources, scorer and decoding contract. Declare a maximum acceptable quality loss and critical-error and coverage floors in advance.

For a higher-is-better metric, the lower bound of the paired candidate-minus-reference interval must clear the negative loss margin. For word-error rate, the upper bound on excess error must clear the allowed margin in the favorable direction. A wide interval leaves the decision open. If no quality loss is acceptable, report the best observed quality and its uncertainty. Do not infer equivalence from a nonsignificant difference.

Time qualifying configurations across independent sessions with alternating run order, fixed concurrency, power mode, warmup and recorded cold starts. Choose the performance measure for the workload.

| Experiment | Secondary measure after quality and coverage qualify |
|---|---|
| Hardware fit | Largest verified context with output reserve, GPU headroom and tail latency |
| Model offloading | Accepted answers per minute, p95 response time and observed paging |
| Decision models | End-to-end latency including routing, model loading/switching and generation |
| Legal models | Reviewer minutes to acceptable memo and total workflow time |
| Summarization | Time per acceptable document and reviewer correction time |
| Categorization | Documents per minute and p95 at target concurrency |
| Visual analysis | End-to-end time per image or clip, including preprocessing |
| Transcription | Real-time factor and time to first transcript where streaming is required |
| Embedding models | Passages indexed per second and p95 time to embed one query |
| Financial analysis | Questions answered per minute and p95 request time at the output cap |
| Entity recognition | Texts per minute and p95 request time at the output cap |
| Code generation | Tasks that pass their hidden tests per minute of generation and p95 time to first text, within one tier and placement verdict |
| Tool use | Tasks that pass per minute of trial time and p95 time of a trial, within one tier, placement verdict and lane verdict |

### Next measurements on the Raider

Start on native Windows with the same supported artifact and input suite through Ollama and LM Studio for summarization, categorization and vision. Match the tokenizer, template, quantization, modality components and actual context. Run Whisper large-v3 and Turbo on a speaker-disjoint expansion. On WSL2, compare the same GGUF through LM Studio and KoboldCpp in the fit study and run the [managed llama.cpp placement study](../experiments/model-offloading/matched/README.md). On native Ubuntu, repeat qualifying configurations on the same Raider. Add Linux serving engines such as vLLM or SGLang when concurrent demand is relevant. Label separately each tuned-stack comparison where weights, placement or precision differ.

Give DGX Spark and each Mac Studio, Mac mini and MacBook Pro chip/memory combination its own profile. Record unified memory availability and actual placement. Use identical task hashes and grading for the first replication. A passing loader check establishes feasibility. An accuracy conclusion requires scored outputs on that profile.

### Precision ladders

A precision ladder answers one question: what does a lower precision cost one model on this machine. No published job has run one model at two precisions in the same experiment, so the archive cannot answer it yet. [catalog/precision-ladders.json](../catalog/precision-ladders.json) declares each ladder before it runs: the files of one quantizer at one commit of its repository, the reference rung, the largest acceptable quality loss and the number of independent sources that an interval needs.

| Ladder | Model | Rungs, with file size | Reference | Accepted loss |
|---|---|---|---|---:|
| `gemma4-31b` | Gemma 4 31B, 30.7B parameters | Q4_K_M (19.6 GB), Q6_K (26.7 GB), Q8_0 (32.6 GB) | Q8_0 | 0.05 of the tasks |
| `gemma4-e4b` | Gemma 4 E4B, 8.0B parameters | Q4_K_M (5.4 GB), Q8_0 (8.0 GB), BF16 (15.1 GB) | Q8_0 | 0.05 of the tasks |

Nothing in that file is a measurement, and no rung has run.

1. **Change the file and nothing else.** The rungs of a ladder run on one server build with the same chat template, context, output cap, request options, sampling mode, seed, repetitions and suite. `scripts/precision_ladder.py` puts two jobs into one comparison only when all of these are equal, and names a rung that has no reference at its settings.
2. **A rung is the file, not a label.** A job belongs to a rung when the SHA-256 of the file it loaded is one of the rung's files. The `quantization` of a job is the operator's declaration and decides nothing: in the published results one gpt-oss 20B file is recorded as `MXFP4` on three servers and as `MXFP4_MOE` on Ollama, and Gemma 4 31B ran from two different files that are both recorded as `Q4_K_M`.
3. **Use a suite that can show a difference.** An interval needs at least `minimum_sources` independent sources, so a ladder runs on a frozen sample of a public entity recognition or financial analysis set. The two original suites (24 texts, and 24 questions over 4 reports) check the setup: 4 reports give a difference and no interval. Summarization has 4 tasks, and categorization and visual analysis are near their ceiling, so they are not ladder suites now. The example cases do not cover legal memos or inputs of 16K and 32K tokens.
4. **Read the verdict as the protocol above reads any pair.** Each task counts once, by its first measured request, and an invalid output is a failed task. The difference is the rung's share of passed tasks minus the reference's. The verdict is `met` only when the lower bound of the 95% interval clears the negative margin. `not established` leaves the decision open and is no evidence of a loss; a small difference with a wide interval is no evidence of equal quality.
5. **Report time and placement apart.** The Q6_K and Q8_0 files of the 31B model are larger than 24 GiB, so a GPU of that size cannot hold them alone and their times describe that placement. Time and file size stand beside the verdict and are no part of it.
6. **Rank the reference only.** A rung other than the reference earns no place in the [top five](RESULTS.md#how-the-top-five-are-selected): the rungs are one model.

```bash
python scripts/precision_ladder.py                    # the published bundles under docs/results
python scripts/precision_ladder.py --results DIR      # bundles of local reports, as EXPERIMENT/PUBLICATION
```

The [example campaigns](../configs/examples/precision-ladder/README.md) plan every rung for entity recognition and financial analysis through llama.cpp.

<a id="questions-and-lanes"></a>

## Offloading questions and lanes

1. Can this exact model artifact run with weights larger than the **24 GiB physical VRAM**, while the machine stays within **64 GiB physical RAM**?
2. What quality is preserved at that precision, and what are prompt-processing and sustained generation latency?
3. Which placement, engine, and OS give the best result on this actual laptop?

Use separate lanes: **offload** (weights exceed VRAM; no paging-dependent operation), **control** (weights may fit VRAM), **disk** (explicit weight streaming/offload). The [code generation experiment](../experiments/code-generation/README.md) assigns the lane from the weight bytes of the locked artifact: its `small`, `medium` and `large` tiers run in the control lane with every layer on the GPU, `xlarge` in the offload lane and `2xlarge` in the disk lane. Strata's intrinsic PLE lookup is recorded separately; it is not equivalent to OS swap or streaming all model layers from disk. A smaller quantization that fits VRAM is useful but does not satisfy the offload criterion. A BF16 version of a small model is a precision/capacity experiment, not evidence that BF16 is the fastest way to run it.

`lock` calculates selected weight-file bytes, and a real offload run refuses artifacts <=24 GiB. This is a screening rule: serialized tensor layout, runtime conversion, and resident allocations differ. A directory containing duplicate precisions can make that check meaningless, so one selected variant per directory is mandatory. Exact source commit and SHA256 record provenance, not model safety.

## Hardware and OS controls

Record BIOS, NVIDIA driver, Windows build or Linux kernel, CUDA runtime/toolkit, engine build options, GPU power limit, AC state, MSI performance/fan mode, MUX/hybrid mode, SSD location/filesystem/free space, thermal state, and actual RAM speed. The configuration is the **Laptop** 5090 with 24 GiB, not the desktop 5090. Keep iGPU display use consistent. No AVX-512 or AMX assumptions for the 285HX; sweep 7, 8, 15, and 23 workers and discover P/E affinity before testing pinning. More threads need not be faster.

Run native Ubuntu directly on hardware, native Windows directly on hardware, and WSL2 as a distinct guest. WSL's RAM limit and Windows host allocations must be recorded. Initial `.wslconfig` experiment suggestion:

```ini
[wsl2]
memory=52GB
processors=24
```

Applying this requires shutting down WSL and restarting it; this project does not do that automatically. It can terminate other WSL work. Record existing swap policy rather than silently disabling it. Use the WSL ext4 filesystem, with its VHDX on the SN7100, and avoid `/mnt/c` for active weights. Run a **46 GiB CPU-weight-budget lane on all three OSes** for matched comparisons; compare native 52 GiB separately as best-achievable capacity. `max_memory` is a loader hint, not a process-wide memory limiter.

For WSL, collect Windows host memory alongside guest memory. Guest `psutil` cannot establish that Windows plus WSL stayed under 64 GiB. GPU power/clock sensors may be unavailable through WSL. Missing readings are null, not zero. Sources: [Microsoft WSL configuration](https://learn.microsoft.com/windows/wsl/wsl-config), [NVIDIA CUDA on WSL](https://docs.nvidia.com/cuda/wsl-user-guide/), [Intel CPU specifications](https://www.intel.com/content/www/us/en/products/sku/242297/intel-core-ultra-9-processor-285hx-36m-cache-up-to-5-50-ghz/specifications.html).

## Reproducible model and engine setup

Pin source model revision, quantized artifact revision, tokenizer, chat template, backend version/commit, conversion tools, dependencies, and generation parameters. Keep the exact same GGUF across engines that support it. An IQ, K-quant, MXFP4, NVFP4, FP8, and BF16 run are separate precision cohorts, even when a nominal bit count is similar. Different model checkpoints are never treated as engine speed comparisons.

The catalog pins original model metadata to public Hugging Face revisions. It does **not** pretend those revisions identify a community quantization. Select and hash that artifact separately. External server identity and active placement are operator attestations; the harness cannot prove what a separately started process loaded. Save backend startup information locally to verify tensor placement and quantized CPU kernels.

Record effective CPU threads, expert placement, GPU layers, KV type/location, prefill batch, context, cache settings, speculative decoding, and reasoning mode. Disable speculation for the initial controlled comparison; add a separate tuned lane afterward. [LM Studio](PLATFORMS.md#lm-studio) and some packages of the [Ollama](PLATFORMS.md#ollama) library turn it on by themselves. Reasoning tokens can dominate apparent speed: preserve provider-native format and report visible-answer latency independently when available. gpt-oss requires Harmony. A safety classifier is not scored as a coding assistant.

### Chat templates that write the date

Some chat templates put the day of the request into the prompt, and the server fills it in. The same file, task, seed and greedy settings then make another prompt on another day, and the model may think and answer differently. Two runs of such a model from different days therefore do not compare only the engines, systems or settings that they are meant to compare.

Read on 2026-12-26 from the templates in 106 GGUF repositories whose files were measured here or are chosen for the next runs:

| In the prompt | Models |
|---|---|
| The day of the request | gpt-oss-20b, gpt-oss-120b, gpt-oss-safeguard-20b, Muse Glimmer 1.5 30B, SummLlama 3.2 3B, Schematron 3B, Ultravox on Llama 3.2 1B |
| The day of the request, but only if there is no system message | Muse Glimmer 30B (so in hardware fit and offloading, but in none of the other experiments), Granite Speech 3.3 2B and 8B |
| Always 26 July 2024 | SummLlama 3.1 8B, Fino1 8B, SLIMER, Ultravox on Llama 3.1 8B |
| None | the others |

The fine-tunes of gpt-oss-20b, Muse Glimmer 1.5 and Muse Glimmer 30B in this list carry the lines of their base model. MiniMax-M2.5 writes a date only if the caller sends one.

**How much it matters.** On 2026-12-26 gpt-oss-20b was asked in WSL2 once more for the 48 drafts and 48 workflows of its [legal runs on Windows](results/README.md#legal-models-on-llamacpp-and-ik_llamacpp-windows-2026-12-15-to-2026-12-17), whose prompts carry `Current date: 2026-12-15`, this time with a fixed day in a copy of the template. With 2026-12-15 llama.cpp returned the Windows text for 48 of 48 drafts and 48 of 48 workflows, and ik_llama.cpp for 48 of 48 drafts. With 2026-12-23 llama.cpp returned it for 3 of 48 drafts. The model file, the commit of each server, the seed and the settings were those of the Windows runs. This check has no published bundle.

What follows from it:

- Compare texts and scores of these models between engines, systems or settings only when the runs are of one day, or serve every run a copy of the template with a fixed day (`--chat-template-file` on llama.cpp and ik_llama.cpp) and say so in the notes. A small difference in scores between runs of different days may come from the date alone.
- An engine that does not use the template in the file may write another date or none. KoboldCpp formats gpt-oss and both Muse Glimmer models with adapters of its own, which write none. The logs of Ollama and LM Studio do not show the prompt, so expect a date there.
- Rates, memory and placement can be compared across days.

## Workload schedule

1. **Compatibility smoke:** one prompt per supported cell; record unsupported/OOM/loader/format problems. Unknown support is not success.
2. **4K/8K baseline:** one request at a time, one warmup and at least three measured repetitions per task. Increase to 5–10 after a configuration is stable. Review output for correctness.
3. **Context sweep:** 4K, 8K, 16K, 32K configured context. Keep prompt+output within the model's native limit; Llama 3 70B is capped at 8K. Use actual tokenizer counts, not character approximations. `context-retrieval.json` labels character sizes honestly; select an appropriate subset for each run. Servers that silently truncate must be configured to reject overflow before a result is accepted.
4. **Thread/placement sweep:** change one control at a time. Record cache/expert hit rates from the backend where available. The harness does not currently automate these sweeps.
5. **Thermal stability:** run the chosen workload for 15–30 minutes on AC and inspect steady-state clocks, power, temperature, throughput, and memory. Run order should be randomized or alternated; allow thermal recovery between settings.
6. **Quality evaluation:** add licensed, versioned real task suites and human review. For coding, the [code generation experiment](../experiments/code-generation/README.md) runs the hidden tests of its own suite in an isolated container; an isolated EvalPlus or SWE-bench environment is an extension, not currently implemented. Never execute generated code in the benchmark harness or a trusted host environment.

Repeated identical prompts may hit prefix caches. Set and record a cache policy; either disable prompt reuse on the server for uncached-prefill experiments or label the test cached. Warmup != cold-start measurement. Cold-load comparisons require an explicitly controlled fresh process and disk-cache state; do not call OS cache-dropping commands or reboot automatically.

### Repetitions and the variability lane

**Repetitions repeat one answer.** The content experiments send the measured repetitions of a task with one seed at temperature 0. The published categorization, summarization and visual analysis jobs hold 8,832 tasks with two or three measured requests, and not one has a pass beside a failure; in two summarization tasks an invalid answer stands beside a valid answer that fails. So the repetitions are timing samples. Quality counts each task once, by its first measured request, and a job with 8 tasks and 24 requests holds 8 quality observations. The share of tasks that pass every repetition would equal the accuracy and says nothing about reliability.

**A variability lane asks how often one task succeeds.** It runs each task k times, k of 4 or more, and changes one thing between the trials. It reports three numbers per model and server: the first-trial pass rate, the share of tasks that pass every trial, and the share that pass at least one. The gap between the last two is the share of tasks whose outcome depends on the trial.

| Varied | What the trials share | What the spread estimates | State |
|---|---|---|---|
| `seed` | Prompt, server process, temperature above 0 and every other sampling setting | How often a request succeeds when the deployment samples: the variation a user meets by asking again | Built: `vary: seed` in a content case |
| Server restart | Prompt, seed and settings | Variation from the server's state at fixed settings: caches, load order, placement, kernels that are not deterministic | Defined, not built |
| Rephrasing | Seed, settings and the meaning of the input | Sensitivity to wording that does not change the task. This is robustness, not run-to-run noise | Defined, not built |

Rules for a lane:

1. Change one thing. A lane that varies the seed keeps the server process, and one that restarts keeps the seed.
2. Use the sampling settings of the deployment. At temperature 0 a seed changes nothing, so the runner refuses `vary: seed` there; it also refuses fewer than four trials. Trial r runs with `seed` + r, the warmup with `seed`, and each request row records its `trial_seed`.
3. Keep a lane apart from the greedy runs. Its measurement identity differs, it earns no place in the top five, and its first-trial pass rate is not comparable with a temperature 0 run of the same model.
4. Read small numbers as counts. With 4 tasks, "3 of 4 pass every trial" is a description of those four tasks.

Summarization reports a lane in a table of its own. The other content experiments accept the setting and record the trial seeds; their reports do not show the two shares yet. No lane has run.

## Metric definitions

| Field | Meaning |
|---|---|
| `client_request_wall_s` | Parent-observed request round trip, including worker IPC or API overhead |
| `elapsed_s` | API round trip for HTTP adapters; synchronized `generate()` interval including prefill for direct-library workers |
| `first_output_s` | First nonempty streamed content or reasoning delta; role-only frames do not count |
| `first_visible_s` | First visible content delta; separate from initial reasoning output |
| `output_tokens_per_wall_second` | Backend/count-confirmed generated tokens divided by `elapsed_s`; includes prefill, not a pure decode rate |
| `backend_decode_tps` | Only populated from an explicit backend decode count/duration (llama.cpp `timings`, Ollama `eval_duration`, LM Studio `stats.tokens_per_second`) |
| `backend_prefill_tps` | Only populated from an explicit backend prompt count/duration; prefix caching changes interpretation |
| `backend_load_s` | Ollama-reported load time when provided |
| `worker_load_s` | Direct-library model initialization time; separate from per-request measurements |
| `quality_pass` | Tiny deterministic smoke check; null for unscored prompts; not a claim of coding quality |

Streaming chunks are not tokens. Missing usage means unknown token throughput, never a characters/4 estimate. Direct-library adapters do not stream and therefore report TTFT and pure decode rates as null. They may decode raw reasoning into the text; do not compare their visible-answer metric to structured streaming without an architecture-aware parser.

Telemetry samples are approximate peaks. Process-tree RSS can double-count shared pages; system memory and disk counters include other apps. NVIDIA memory is device-wide. A figure of GPU memory in use below zero or above the card's total is recorded as unknown, and the reported figure is kept as `used_mib_reported`: `nvidia-smi` on Windows has reported just under 2^64 bytes in use, as from an unsigned underflow, while LM Studio held a model. The card's use is then unknown, so the GPU peak of a sampled window that holds such a figure is unknown too, never a lower reading of the same window. The runner records observed paging separately, and reports keep those runs in separate cohorts. It does not automatically stop an externally managed server on memory pressure. Monitor the laptop and start with conservative budgets.

Reports exclude warmups, keep failures in denominators, and group by model artifact, engine version, OS, task, precision/configuration, context, suite, template, driver/kernel, and paging observation. Median/p95 with three runs are descriptive only, not statistically robust confidence estimates. Do not rank different workloads or model families by raw tokens/s alone: tokenizers differ and shorter wrong answers can be faster.

## Category and LiveBench lanes

Seven original three-question category suites support early functionality and performance checks. They are not statistically broad quality evaluations and do not reuse LiveBench's questions. Agentic Coding in category-smoke is a static planning proxy. `report/category-summary.*` aggregates raw requests within each category/configuration, excluding warmups; errors remain in the applicable quality-check denominator. Benchmark type and suite hash are part of the comparison cohort.

The optional upstream LiveBench workflow pins the scorer and hashes local questions and test cases. It records release/coverage separately and keeps upstream answers/judgments out of local smoke aggregation. Regular code grading is isolated; actual Agentic Coding requires an additional opt-in. Managed servers stop before regular grading to release RAM. LiveBench generation/scoring settings, full-text retention and missing performance telemetry differ from the smoke lane; see [LIVEBENCH.md](LIVEBENCH.md). Never compare historical and current release scores as one ranking or infer quantized quality from an unquantized source-model leaderboard row.
