# Code generation experiment: design

Date: 2026-12-07; the models were chosen again on 2026-12-09. Status: Part A is merged; the measurement of Part B has not run. Implementation plan: [2026-12-07-code-generation.md](../plans/2026-12-07-code-generation.md).

Nothing in this document is a published measurement. No model has written a program for this experiment yet. The fixture figures below come from the suite's own reference solutions, as described under [Evidence](#evidence). The sizes of the model files are those of the file listings of 2026-12-23.

## Purpose

The experiments of the repository cover hardware fit, offloading, routing decisions, legal tasks, summaries, categories, images, transcripts and embeddings. None asks a model to write a program and then checks that the program works. This design adds `code-generation`, which answers three questions for one model file on one harness and one machine:

- Does the model write a function that passes tests it has not seen?
- Where were its weights while it wrote: all in the GPU's memory, split between the GPU and host memory, or partly on the drive?
- How fast does it write, in each of those placements?

The second question is the reason for the five sizes. A coding model that fits the GPU, one that needs host memory and one that needs the drive are three different products on the same laptop, and the repository already has the methods to tell them apart: the in-VRAM verdict of hardware fit and the lanes and paging evidence of model offloading.

## Scope

In scope:

- A plugin with three modes: `fixture` (reference solutions as replies, any host), `generate` (a measured run on a managed local server) and `grade` (hidden tests of a finished attempt, later, in a container).
- Five tiers by the weight bytes of the locked artifact against the hardware profile: `small`, `medium` and `large` inside VRAM, `xlarge` beyond VRAM and within GPU plus host memory, `2xlarge` beyond both.
- Five harnesses that load one GGUF file: llama.cpp, ik_llama.cpp, KoboldCpp, LM Studio and Ollama, on native Windows, WSL2 and native Ubuntu.
- An original suite of six Python function tasks with hidden tests and reference solutions.
- Static checks of every reply in the generating job, and hidden tests in an isolated container after the server has stopped.
- A matrix of harnesses, tiers and 16 candidate model files, and a script that writes every case and campaign from it.
- The documents and one diagram.

Out of scope, with the reason:

- **Public coding benchmarks** (HumanEval, MBPP, EvalPlus, SWE-bench, LiveBench coding). They need their own licences, isolation and graders. LiveBench has its own lane in the repository; the others stay an extension, as the methodology says.
- **Agentic coding**: tools, repositories, multi-turn repair. One prompt, one reply.
- **Languages other than Python.** The suite format names its language, and the checks are per language, so another language is a later addition, not a change of design.
- **vLLM, SGLang, KTransformers, Accelerate, AirLLM and Strata.** They load safetensors or use the worker protocol; the shared request loop speaks the Ollama and OpenAI protocols, and a comparison across harnesses needs one file on every harness. AirLLM's layer streaming is the natural next harness for the disk lane.
- **External servers.** A job starts its own server, because the in-VRAM verdict needs the memory reading before the load and the backend's log.
- **Changes to shared code.** The request loop, the launcher, the planner and the reports are used as they are.

## Published benchmarks

No score of this experiment can be compared with a published one. The six tasks are original, small and public in this repository. They separate a model that follows a contract and writes a correct small function from one that does not; they do not rank strong models, and a model trained on this repository may have seen the tests. The documents say so wherever a score appears. A decision about a model for real work needs tasks from that work, in a suite outside the repository, which the suite format supports.

## Decisions

1. **The tier is arithmetic on locked bytes; the verdict is evidence from the run.** A case states its tier. Planning checks it against the artifact lock as soon as the lock exists, with the budgets of the job's hardware profile and OS. The run then records where the weights were. The two can disagree, and the report shows both: a `large` file whose peak crosses the VRAM reserve is `large` and `not_in_vram`.
2. **The bounds come from the profile, not from constants.** With VRAM `V`, GPU budget `G` and host budget `R`: `small` up to `V/4`, `medium` up to `V/2`, `large` up to `0.85 G`, `xlarge` above `V` up to `G + R`, `2xlarge` above. On the Raider: 6, 12, 18.7, 24 and 74 GiB, and 68 GiB under WSL2, whose host budget is 46 GiB.
3. **Weights between the `large` bound and the VRAM belong to no tier.** Published hardware-fit runs show 1.3 to 1.6 GiB of VRAM in use before a launch and a rise of 99 to 110 % of the weight bytes. A file above about 18.7 GiB therefore cannot hold a cache within the reserve, and a file between there and 24 GiB would neither fit cleanly nor be an offload case. The 15 % of the GPU budget left free is what those figures need.
4. **The lanes are the methodology's.** `control` for the tiers in VRAM, `offload` for `xlarge`, `disk` for `2xlarge`. The offload lane excludes paging-dependent operation, so an `xlarge` run that paged is reported as `offloaded_paging`, apart from the clean ones. Paging is shown by the host's evidence or by the swap counters of the system the server runs in; under WSL2 that is the guest, and only an attestation of the Windows host can rule paging out.
5. **A measured job starts its own server through the existing launcher.** That gives the baseline reading before the load, a sampler that covers the load, the backend's log, and the same file on every harness. The verification of the artifact against its lock, with the rule that the weights exceed the VRAM beyond the `large` tier, is the model-offloading rule unchanged.
6. **A server that cannot load a tier is a result.** A server that exits, does not become ready in time, refuses to load the model or answers no request gives `load_failed` and no tier verdict, and the six tasks stay in the denominators. Ollama loads a model on its first request, so the job asks it to load the model before the suite starts: on every harness the load is then no part of a measured request. A fault of the setup, such as a port in use or a missing installation, is an error and no result.
7. **Static checks in the job, hidden tests in a container.** The static checks say whether the reply is a program of the asked shape and whether the model kept the prompt's rules; they never run it. The prompt names every rule they enforce, so a program fails them only for a rule it was given. The hidden tests run in a container without network, with a read-only root, no capabilities, an unprivileged user and small limits, one container for one program, after the server has stopped. What comes back is bounded and checked field by field, and the image has a fixed hash seed, so that one program gets one result. The script writes a start line before it loads the program: a container that ends without a result after that line failed through its program, and one without the line failed through the lane. The methodology's rule, never to run generated code in the harness or on a trusted host, stays whole.
8. **Grading belongs to the job in VRAM, and comes later beyond it.** A case with a `grade` block is graded at the end of its own job, so that one job is one complete row. Such a job needs the container daemon from its start, because it resolves the image before it loads the model. Beyond VRAM the memory of the host is what a job measures, and the daemon's virtual machine takes part of it. Since 2026-12-17 the matrix therefore sets `late_grading` for `xlarge` and `2xlarge`: their cases are written without the block, their campaigns run with Docker stopped, and a job of the `grade` mode tests the saved replies afterwards, as on a host without a container runtime. `scripts/code_generation_cases.py --grade-from` writes those grade cases from a finished campaign. The `grade` mode writes a new attempt and never changes the one it grades; the rankings take the hidden tests of such a run from the grade job of its attempt.
9. **An invalid reply fails the attempt.** A reply without a tagged code block is invalid, as an unparsable reply is in the other content experiments; the rows stay and count against the model. Changing that would change the shared request loop of every content experiment.
10. **One matrix, generated cases.** Five harnesses, five tiers and several models give more cases than anyone should write by hand. The matrix is the one list; a script writes the checked-in examples from it, a test compares them, and the same script writes an operator-owned copy with real provenance from a pins file.
11. **Extra engine arguments are refused.** They could override the placement that a tier states. A reviewed allow-list is a later decision.
12. **`disk_streamed` needs more bytes read than the weights hold.** A harness reads a file once to load it, or on first use when it maps it. Only more bytes read from the drive after the server was ready than the weights hold show that weights were read again while the model ran. A `2xlarge` run that reads fewer is `disk_read_once`: the installed memory held the file, which the budgets of the tier rule leave room for.

## The suite

`original-v1` has six tasks under CC0: collapse whitespace (strings), parse a duration (parsing, with errors to raise), the `k` most frequent words and merging intervals (algorithms), the Luhn checksum (validation), and a slug function with a bug to repair (bug repair). A task has instructions, a signature, examples, a line budget, hidden tests of 6 to 11 calls and a reference solution. The suite pins the SHA-256 of every test and solution file, and the plan pins the suite and those files as inputs of every job.

The prompt holds the instructions, the signature, the examples and the budget. It asks for exactly one fenced block tagged `python` and nothing else, and names every module, call and name that the static checks refuse, besides ruling out files, processes and the network.

## Evidence written by a job

- **Rows** (`requests.jsonl`): for each request the ids, hashes, static facts (`format_valid`, `parses`, `entry_point_defined`, `parameters_match`, `placeholder_body`, `forbidden_names`, `code_lines`, `within_line_budget`, `static_pass`, `code_sha256`), the timings and token counts of the shared loop, and, once graded, `grade_status`, `tests_total`, `tests_passed`, `tests_pass` and `test_failures`. The reply itself is saved, because grading needs it, and reports leave it out.
- **The placement record** (in the result): tier, lane, weight bytes and file count, the bounds, the memory in use before the launch, the sampled peak, the rise, whether the peak stayed within capacity, what the backend logged, what Ollama reports, the host paging evidence with its basis, the swap reading of the system the server runs in, the bytes read from the drive while the server loaded and during the run, and the verdict with its reason. The samples behind the record are kept in the attempt, the load included.
- **The grading record** (in the metadata): the image and its ID, the time limit, the container limits, and the counts of rows graded, not run and failed in the grader.
- **The supplement** (`code-generation-summary.json`): one row for each job with the tier, the verdict, the static counts, the tasks that passed their hidden tests, and the timings.

## Models

The matrix names 16 files, two to four for each tier. The owner set the rule on 2026-12-09: the most appropriate models by published benchmarks, independent ones first, every one measured on all five harnesses. The [candidate review](../../candidates/code-generation.md) of that day, repeated on 2026-12-23, gives the sources, the rules, the evidence for each file and the models left out; [`model-evidence.json`](../../../experiments/code-generation/model-evidence.json) records each score of these files with the address and the SHA-256 of the file or page it was read from. It replaces the 17 files of 2026-12-07, which were models built for code, chosen without a benchmark. The first file of each tier is the primary one, which the checked-in examples use. The first session could not reach the leaderboard sites or Hugging Face, so the first task of Part B repeated the lookup on the measuring machine with `scripts/code_generation_evidence.py`, which fetches the leaderboards, recomputes every recorded score and reads the file listings; the table below is its result, with Granite 4.2 8B, which the owner added on 2026-12-23.

| Tier | Files (primary first), with the weights in GiB |
|---|---|
| small | Qwen2.5-Coder-7B Q4_K_M (4.36), Granite 4.2 8B Q4_K_M (4.98), Qwen3.5-9B Q4_K_M (5.75) |
| medium | Qwen2.5-Coder-14B Q4_K_M (8.37), Phi-4 Q4_K_M (8.43), Phi-4-reasoning-plus Q4_K_M (8.43) |
| large | Qwen3.8-27B UD-Q4_K_XL (16.45), Muse Glimmer 1.5 INT4-Q4_K (14.61), Inkling 2 Mini IQ4_NL (16.42), Qwen2.5-Coder-32B IQ4_XS (16.48) |
| xlarge | Mistral 5 Nano MXFP4 (49.72), Qwen4 35B-A3B Q4_K_M (34.75), Qwen3.8-27B Q8_0 (27.05, pinned), gpt-oss-120b MXFP4 (59.03) |
| 2xlarge | MiniMax-M2.5 UD-Q3_K_XL (94.34), Devstral 2 123B Q5_K_M (82.25) |

The evidence, in the order it counts: the Coding score of the newest LiveBench release that has the model, read from the release tables; then BigCodeBench and the Aider leaderboards, read from their public repositories; then a figure read on the page of an independent source; then independent results seen only in web search results, which are marked unverified and decide no primary file. Vendor figures are not used. A file must hold one tier on every OS, so files between 68 and 74 GiB are left out. It is the 4-bit file, or the publisher's native precision, where that leaves room for the cache; in `2xlarge` the primary file lies above the 87.4 GiB of VRAM and RAM that the machine has and close to that bound, and a model of more than 250 billion parameters is left out, because a file of that size holds fewer than 3 bits per weight of it. The primary file of a tier is the one with the best score of its own that was read at its source, with one exception: in `medium`, Phi-4-reasoning-plus has the best LiveBench score, but in this repository's runs it has passed no check on Ollama or LM Studio, so Qwen2.5-Coder-14B is measured first. In `xlarge`, gpt-oss-120b keeps the fourth place against Nemotron 3.5 Super VL, whose score is of a better class, by the owner's decision of 2026-12-23.

A published score describes the model as its evaluator ran it, not the quantized file of a case, and scores of different sources or releases cannot be ranked together. The LiveBench 2.0 release of 2026-12-16 puts Mistral 5 Nano (Coding 61.5), Muse Glimmer 1.5 (55.6), Qwen4 35B-A3B (53.1) and Inkling 2 Mini (46.4) in an order that the six tasks of this suite cannot be expected to reproduce: the suite is a contract check, as [Published benchmarks](#published-benchmarks) says.

The rule of a US model in every tier of the earlier list no longer holds. Six US models have evidence that was read at its source and are in the matrix: Granite 4.2 8B (`small`), Phi-4 and Phi-4-reasoning-plus (`medium`), Muse Glimmer 1.5 and Inkling 2 Mini (`large`) and gpt-oss-120b (`xlarge`). Both `2xlarge` files are split into parts, which the LM Studio launcher cannot import: unless a repository offers one file, the LM Studio jobs of that tier end as `load_failed`.

Four models and one organization were new to `catalog/model-origins.json` with the list of 2026-12-09, and the entries that only the earlier list needed were removed; that of Granite 4.2 8B is back since 2026-12-23.

## Measurement stage

Part B of the plan runs on the Raider, in two rounds that the owner set on 2026-12-17: native Windows first, then WSL2 with Ubuntu 26.04, from a clone and model copies inside the guest's own filesystem. Its first task looks the benchmarks up again, settles the model list and ends in a pull request that the owner merges. Then each round measures, one group at a time: the tiers in VRAM (15 jobs with the primary files, 50 with all), `xlarge` (5 and 20) and `2xlarge` (5 and 10). The tiers in VRAM grade in the job; the two groups beyond VRAM run with Docker stopped and are graded afterwards. On Windows a logger samples the host's paging counters through every `xlarge` job, and the owner confirms the paging attestation before the results are published (decision 16). In `2xlarge` one job runs first, MiniMax-M2.5 on llama.cpp, and the owner sets the time limit for the other nine from its token rate. Before any model, a round builds the grading image and grades the reference solutions in it. For each file it fetches at a full commit, locks, reads the tier from the lock, and stops if the tier is not the planned one. For files beyond VRAM it chooses the split with one probe. It publishes with the existing publisher and writes field notes that give, for every tier and harness, the verdict with its reason, the tasks passed out of six and the speed.

A `2xlarge` job uses one measured pass, no warmup, a 1,024-token cap, a 12-hour request limit and a two-hour load limit. It may take hours, and it may end as `load_failed`; both outcomes are what the tier is there to show.

## Risks and limits

- **Six tasks.** Enough to separate a model that follows the contract from one that does not; not enough to rank models that do. Stated wherever a score appears.
- **A public suite.** The tests and solutions are in the repository. A model trained on it could have seen them.
- **The grader shares a process with the program.** A program written to deceive the counting script could forge its counts. The static checks refuse the plain routes, the harness reads a bounded amount of output and checks every field of the result line, and the lane protects the host, not the score, from an adversarial program. A separate result channel is a later hardening.
- **A shared defect met on the way.** The report builder split `requests.jsonl` with `str.splitlines()`, which also splits at U+2028, U+2029 and U+0085. This experiment always saves replies, so it writes its rows with those characters escaped. The report builder was changed later, on 2026-12-26, and splits at the newline only.
- **A container is an isolation measure, not a guarantee.**
- **Planning sizes.** The sizes are those of the file listings of 2026-12-23, and a repository can replace a file. The lock decides the tier at run time, and a file that lands in another tier, or in none, is not run as planned.
- **Reasoning.** A model that thinks by default spends output tokens before its program, and eleven of the sixteen files do, MiniMax-M2.5 among them, whose reasoning and program share the 1,024 tokens of its tier. Only Ollama takes a reasoning switch with a request. Since 2026-12-09 no model of the matrix sets it, so every harness runs the model's own default, as the published scores did; before, the Ollama cases switched thinking off, which made Ollama answer another question than the other four. Harness differences remain: KoboldCpp builds its own chat prompt and has skipped a model's reasoning in published runs. Phi-4-reasoning-plus reasons in the text of its reply, where the first fenced block counts as its program.
- **Harness behaviour beyond memory is unknown** for the pinned versions. The experiment records it instead of assuming it.
- **Sampled, device-wide counters.** A short peak can be missed, another process counts, and placement is what the backend logged.
- **Paging evidence on Windows** needs an operator attestation; without it an `xlarge` run there is `offloaded_unknown`. Under WSL2 the guest's counters can show paging, and ruling it out needs the attestation too.
- **The per-call timer cannot interrupt one built-in operation.** A program that spends its time inside one runs to the wall-clock limit of its container and loses the calls it would have passed.
- **The disk counter is system-wide.** It counts every process, and a read of the swap file like a read of the model file.
- **Disk space and time.** Ollama copies a file on import, so the largest file needs its size twice. Hashing a 120 GiB artifact before every job takes minutes.
- **The diagram's numbers** are those of the Raider profile; another profile gives other bounds.

## Decisions needed from the owner

Part A ships the recommended choice for each; a different answer changes a later run or a small part of the code.

1. **Downloads.** Decided on 2026-12-09: the owner left the choice of the files to a review by published benchmarks and asked for every chosen file on all five harnesses. The 16 files come to about 451 GiB, the five primary ones to about 173 GiB. Decided on 2026-12-17: every file of the merged list with a plain permissive licence is approved in advance, with the base image of the grading container and the harness installations at the catalog's pins. For every other file the session asks first: for a licence that is not plain permissive or was not read, which were six (gpt-oss, Muse Glimmer 1.5, Devstral 2, Inkling 2 Mini, Mistral 5 Nano, MiniMax-M2.5), for a gated repository, and for a file that the provisional list does not name. On 2026-12-23 the owner accepted the terms of gpt-oss-120b, Muse Glimmer 1.5, Inkling 2 Mini and Mistral 5 Nano for these tests and approved the downloads of Mistral 5 Nano and Granite 4.2 8B. The session still stops for the two `2xlarge` files, whose licences and downloads are to be decided, and for any other such file. A file whose size puts it in another tier is replaced by another quantization of the same model; the model does not change its tier.
2. **The `large` bound.** Recommended: 85 % of the GPU budget (18.7 GiB). A higher bound admits files that the capacity rule is likely to fail.
3. **Primary models and origin.** Decided on 2026-12-09 by the rule under [Models](#models): the best independent score read at its source, not the origin. Open: whether Phi-4-reasoning-plus becomes the `medium` primary once a run shows that it answers within the cap.
4. **Grading in the job.** Decided on 2026-12-17: in the job for `small`, `medium` and `large`; by a later grade job for `xlarge` and `2xlarge`, whose campaigns run with Docker stopped (design decision 8). A host without Docker grades everything later.
5. **Reasoning.** Changed on 2026-12-09 with the choice of models: no case switches reasoning off, so every harness runs the model's default. A matrix entry can still set Ollama's `think` for one model. The alternative remains an explicit setting on every harness, once each is known to take one.
6. **An invalid reply fails the attempt.** Recommended: keep the shared rule.
7. **Extra engine arguments.** Recommended: refuse them in this version. If a harness needs a flag to map a file larger than memory, allow that flag by name after review.
8. **A separate result channel for the grader.** Recommended: not in this version. A child process for the program would keep a program from forging its counts, give a call inside one built-in operation a limit of its own, and end the program when the harness is gone.
9. **More harnesses.** The repository supports eleven; this experiment measures the five that load one GGUF file and refuses the others. Recommended: measure the five first; AirLLM is the next candidate, for the disk lane.
10. **The report builder's line splitting.** Recommended: fix it in a change of its own, because every experiment that saves replies can meet it.
11. **The dated coverage table of the visual guide.** Recommended: refresh it in the pull request that publishes the first results.
12. **A program that breaks a rule of the prompt is not run.** Recommended: keep it, now that the prompt names every rule. The alternative is to run every program that parses.
13. **The grading image in the readiness check.** The check asks for Docker, not for the image. Recommended: leave it so; a graded job finds a missing image in seconds.
14. **More tasks and languages.** Recommended: measure first with the six, then extend the suite with tasks from real work outside the repository.
15. **Operating systems.** Decided on 2026-12-17: native Windows, then WSL2. Native Ubuntu is not part of this measurement.
16. **Paging evidence on Windows.** Decided on 2026-12-17: the session samples the paging counters of the Windows host through every `xlarge` job and records what they showed; the owner confirms the `paging` attestation before the results are published. On 2026-12-23 the owner confirmed in advance every run whose attestation says `none` and whose counters of the Windows host show no paging; the others are asked one by one. The verdict of a record still rests on that attestation, because the sampler has no swap counters on Windows.
17. **The time of the `2xlarge` group.** Decided on 2026-12-17: one job first (MiniMax-M2.5 on llama.cpp), then the owner sets the limit for the other nine from its token rate. The 1,024-token cap stays, and a split file that LM Studio cannot import is a `load_failed` result.
18. **Cleanup.** Decided on 2026-12-17: every downloaded file stays until the results are merged; then the files that no other experiment uses are deleted.

## Evidence

Checked on 2026-12-07 and 2026-12-08 on Linux with Python 3.13, CPU only, without a model, a GPU or a Docker daemon:

- The prototype passes its 69 tests, and the repository's whole suite passes with it.
- The fixture campaign runs through the scheduler and the report: six tasks, six valid formats, six static passes, no timing, and a bundle without program text.
- A `generate` job ran end to end against a loopback server that answered with the reference solutions, with a scripted backend, scripted GPU readings and a scripted grader: tier `small`, verdict `in_vram`, six of six tasks passing. The same for a run that left VRAM, an offloaded run, a server that did not start, a server that answered no request, an Ollama server that loads and one that refuses to, and a missing grading image.
- A graded fixture campaign ran through the scheduler with a stand-in for the `docker` command that executed the container's script on the mounted files: six of six reference solutions passed their hidden tests.
- The container's script passes its tests on programs of this repository: results, wrong results, exceptions and their subclasses, load errors, exits, endless loops, a swallowed time limit, and programs that fill memory with large objects, with small ones, in a global, and while they are released.
- Two independent reviews of the built tree, for correctness against the code it calls and for the security of the grading lane, gave 18 findings; each was checked against the code and fixed. A second round of three reviews, of completeness against the request, of correctness and of the security of the lane, gave 19 more after Part A was carried out; a verifier confirmed the three most serious, and all are answered: 17 in the code and the documents, two as decisions 8 and 9 above.
- The 38 generated example files plan on all three OS profiles, and an operator copy with a pins file plans 80 jobs (75 before Granite 4.2 8B joined, 70 with the list of 2026-12-09 and 85 with that of 2026-12-07).

The checks of pull request 176 ran the whole suite on Windows and Linux with Python 3.11, 3.12 and 3.13 at the revision that was merged.

Not checked: a model, a GPU, the managed launch of any harness with these cases, a Docker daemon, Windows for this revision before its checks have run, and every model size that is not recorded in the repository.
