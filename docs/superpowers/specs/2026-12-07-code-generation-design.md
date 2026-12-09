# Code generation experiment: design

Date: 2026-12-07. Status: proposed, for review. Implementation plan: [2026-12-07-code-generation.md](../plans/2026-12-07-code-generation.md).

Nothing in this document is a published measurement. No model has written a program for this experiment yet. The fixture figures below come from the suite's own reference solutions, as described under [Evidence](#evidence). Every model size that the repository does not already record is a planning figure from web search results and is unconfirmed.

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
- A matrix of harnesses, tiers and 17 candidate model files, and a script that writes every case and campaign from it.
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
8. **Grading belongs to the job, and can also come later.** A case with a `grade` block is graded at the end of its own job, so that one job is one complete row. A host without a container runtime generates without the block and grades later with the `grade` mode, which writes a new attempt and never changes the one it grades.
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

The matrix names 17 files, three or four for each tier, from a review on 2026-12-07 that read the repository's catalog and web search results; Hugging Face and the Ollama registry were not reachable. The first of each tier is the primary one, which the checked-in examples use.

| Tier | Files (primary first) |
|---|---|
| small | Qwen2.5-Coder-7B Q4_K_M (4.36 GiB), Granite 4.2 8B Q4_K_M (5.16), Rnj-1 8B Q4_K_M (4.75) |
| medium | gpt-oss-20b MXFP4 (11.28, bytes recorded), Qwen2.5-Coder-14B Q4_K_M (8.37), Gemma 4 12B Q4_K_M (7.13) |
| large | Qwen3-Coder-30B-A3B Q4_K_M (about 17.3), Devstral Small 2 24B Q4_K_M (13.32), Laguna XS 2.1 Q4_K_S (18.42, bytes recorded), Granite 4.2 30B Q4_K_M (16.48) |
| xlarge | Laguna XS 2.1 Q8_0 (33.15, pinned), Kimi-Dev-72B Q4_K_M (44.16, pinned), Qwen3-Coder-Next 80B-A3B Q4_K_M (45.38), gpt-oss-120b MXFP4 (59.05) |
| 2xlarge | Laguna S 2.1 Q8_0 (120.14), Qwen3-Coder-Next 80B-A3B Q8_0 (78.98), Devstral 2 123B Q5_K_M (82.25) |

The choice follows four rules. Prefer models built for code, then general models with coding evidence. Keep files that hold one tier on every OS; files between 68 and 74 GiB are left out. Have a US model in every tier, as the recent example campaigns do, without restricting what a case may name. For `2xlarge`, prefer a file above the installed memory (about 88 GiB), a mixture of experts (few weights read for each token) and a single file (LM Studio cannot import a split one): Laguna S 2.1 at Q8_0 is all three. Kimi-Dev-72B is kept although it answered the offloading smoke tasks in prose: it is the catalog's coding entry, already pinned, and a model that does not follow the format is a result this experiment is built to show.

Ten models and one organization are new to `catalog/model-origins.json`. Their entries carry what the review could read, and say where a base lineage or a headquarters was not confirmed.

## Measurement stage

Part B of the plan measures on the Raider, one group at a time: the tiers in VRAM (15 jobs with the primary files, 50 with all), `xlarge` (5 and 20) and `2xlarge` (5 and 15). Before any model, it builds the grading image and grades the reference solutions in it. For each file it fetches at a full commit, locks, reads the tier from the lock, and stops if the tier is not the planned one. For files beyond VRAM it chooses the split with one probe. It publishes with the existing publisher and writes field notes that give, for every tier and harness, the verdict with its reason, the tasks passed out of six and the speed.

A `2xlarge` job uses one measured pass, no warmup, a 1,024-token cap, a 12-hour request limit and a two-hour load limit. It may take hours, and it may end as `load_failed`; both outcomes are what the tier is there to show.

## Risks and limits

- **Six tasks.** Enough to separate a model that follows the contract from one that does not; not enough to rank models that do. Stated wherever a score appears.
- **A public suite.** The tests and solutions are in the repository. A model trained on it could have seen them.
- **The grader shares a process with the program.** A program written to deceive the counting script could forge its counts. The static checks refuse the plain routes, the harness reads a bounded amount of output and checks every field of the result line, and the lane protects the host, not the score, from an adversarial program. A separate result channel is a later hardening.
- **A shared defect met on the way.** The report builder splits `requests.jsonl` with `str.splitlines()`, which also splits at U+2028, U+2029 and U+0085. This experiment always saves replies, so it writes its rows with those characters escaped. The report builder itself is not changed here.
- **A container is an isolation measure, not a guarantee.**
- **Planning sizes.** Sizes not recorded in the repository came from search results. The lock decides the tier at run time, and a file that lands in another tier, or in none, is not run as planned.
- **Reasoning.** A model that thinks by default spends output tokens before its program. Ollama cases switch thinking off (or to low for gpt-oss); the other harnesses take no such field from these cases, so harness differences include it.
- **Harness behaviour beyond memory is unknown** for the pinned versions. The experiment records it instead of assuming it.
- **Sampled, device-wide counters.** A short peak can be missed, another process counts, and placement is what the backend logged.
- **Paging evidence on Windows** needs an operator attestation; without it an `xlarge` run there is `offloaded_unknown`. Under WSL2 the guest's counters can show paging, and ruling it out needs the attestation too.
- **The per-call timer cannot interrupt one built-in operation.** A program that spends its time inside one runs to the wall-clock limit of its container and loses the calls it would have passed.
- **The disk counter is system-wide.** It counts every process, and a read of the swap file like a read of the model file.
- **Disk space and time.** Ollama copies a file on import, so the largest file needs its size twice. Hashing a 120 GiB artifact before every job takes minutes.
- **The diagram's numbers** are those of the Raider profile; another profile gives other bounds.

## Decisions needed from the owner

Part A ships the recommended choice for each; a different answer changes a later run or a small part of the code.

1. **Downloads.** Which of the 17 files to fetch, by name, source and size, after the sizes have been read again. Recommended: the five primary files first (about 186 GiB), then the rest group by group.
2. **The `large` bound.** Recommended: 85 % of the GPU budget (18.7 GiB). A higher bound admits files that the capacity rule is likely to fail.
3. **Primary models and origin.** Recommended: the coder model of each tier as primary, with a US model in every tier of the matrix. The owner may prefer US primaries; that is a change of one flag in the matrix.
4. **Grading in the job.** Recommended: yes, with Docker on each measuring host, and late grading where there is none.
5. **Reasoning.** Recommended: as shipped. The alternative is an explicit setting on every harness, once each is known to take one.
6. **An invalid reply fails the attempt.** Recommended: keep the shared rule.
7. **Extra engine arguments.** Recommended: refuse them in this version. If a harness needs a flag to map a file larger than memory, allow that flag by name after review.
8. **A separate result channel for the grader.** Recommended: not in this version. A child process for the program would keep a program from forging its counts, give a call inside one built-in operation a limit of its own, and end the program when the harness is gone.
9. **More harnesses.** The repository supports eleven; this experiment measures the five that load one GGUF file and refuses the others. Recommended: measure the five first; AirLLM is the next candidate, for the disk lane.
10. **The report builder's line splitting.** Recommended: fix it in a change of its own, because every experiment that saves replies can meet it.
11. **The dated coverage table of the visual guide.** Recommended: refresh it in the pull request that publishes the first results.
12. **A program that breaks a rule of the prompt is not run.** Recommended: keep it, now that the prompt names every rule. The alternative is to run every program that parses.
13. **The grading image in the readiness check.** The check asks for Docker, not for the image. Recommended: leave it so; a graded job finds a missing image in seconds.
14. **More tasks and languages.** Recommended: measure first with the six, then extend the suite with tasks from real work outside the repository.

## Evidence written by a job

- **Rows** (`requests.jsonl`): for each request the ids, hashes, static facts (`format_valid`, `parses`, `entry_point_defined`, `parameters_match`, `placeholder_body`, `forbidden_names`, `code_lines`, `within_line_budget`, `static_pass`, `code_sha256`), the timings and token counts of the shared loop, and, once graded, `grade_status`, `tests_total`, `tests_passed`, `tests_pass` and `test_failures`. The reply itself is saved, because grading needs it, and reports leave it out.
- **The placement record** (in the result): tier, lane, weight bytes and file count, the bounds, the memory in use before the launch, the sampled peak, the rise, whether the peak stayed within capacity, what the backend logged, what Ollama reports, the host paging evidence with its basis, the swap reading of the system the server runs in, the bytes read from the drive while the server loaded and during the run, and the verdict with its reason. The samples behind the record are kept in the attempt, the load included.
- **The grading record** (in the metadata): the image and its ID, the time limit, the container limits, and the counts of rows graded, not run and failed in the grader.
- **The supplement** (`code-generation-summary.json`): one row for each job with the tier, the verdict, the static counts, the tasks that passed their hidden tests, and the timings.

## Models

The matrix names 17 files, three or four for each tier, from a review on 2026-12-07 that read the repository's catalog and web search results; Hugging Face and the Ollama registry were not reachable. The first of each tier is the primary one, which the checked-in examples use.

| Tier | Files (primary first) |
|---|---|
| small | Qwen2.5-Coder-7B Q4_K_M (4.36 GiB), Granite 4.2 8B Q4_K_M (5.16), Rnj-1 8B Q4_K_M (4.75) |
| medium | gpt-oss-20b MXFP4 (11.28, bytes recorded), Qwen2.5-Coder-14B Q4_K_M (8.37), Gemma 4 12B Q4_K_M (7.13) |
| large | Qwen3-Coder-30B-A3B Q4_K_M (about 17.3), Devstral Small 2 24B Q4_K_M (13.32), Laguna XS 2.1 Q4_K_S (18.42, bytes recorded), Granite 4.2 30B Q4_K_M (16.48) |
| xlarge | Laguna XS 2.1 Q8_0 (33.15, pinned), Kimi-Dev-72B Q4_K_M (44.16, pinned), Qwen3-Coder-Next 80B-A3B Q4_K_M (45.38), gpt-oss-120b MXFP4 (59.05) |
| 2xlarge | Laguna S 2.1 Q8_0 (120.14), Qwen3-Coder-Next 80B-A3B Q8_0 (78.98), Devstral 2 123B Q5_K_M (82.25) |

The choice follows four rules. Prefer models built for code, then general models with coding evidence. Keep files that hold one tier on every OS; files between 68 and 74 GiB are left out. Have a US model in every tier, as the recent example campaigns do, without restricting what a case may name. For `2xlarge`, prefer a file above the installed memory (about 88 GiB), a mixture of experts (few weights read for each token) and a single file (LM Studio cannot import a split one): Laguna S 2.1 at Q8_0 is all three. Kimi-Dev-72B is kept although it answered the offloading smoke tasks in prose: it is the catalog's coding entry, already pinned, and a model that does not follow the format is a result this experiment is built to show.

Ten models and one organization are new to `catalog/model-origins.json`. Their entries carry what the review could read, and say where a base lineage or a headquarters was not confirmed.

## Measurement stage

Part B of the plan measures on the Raider, one group at a time: the tiers in VRAM (15 jobs with the primary files, 50 with all), `xlarge` (5 and 20) and `2xlarge` (5 and 15). Before any model, it builds the grading image and grades the reference solutions in it. For each file it fetches at a full commit, locks, reads the tier from the lock, and stops if the tier is not the planned one. For files beyond VRAM it chooses the split with one probe. It publishes with the existing publisher and writes field notes that give, for every tier and harness, the verdict with its reason, the tasks passed out of six and the speed.

A `2xlarge` job uses one measured pass, no warmup, a 1,024-token cap, a 12-hour request limit and a two-hour load limit. It may take hours, and it may end as `load_failed`; both outcomes are what the tier is there to show.

## Risks and limits

- **Six tasks.** Enough to separate a model that follows the contract from one that does not; not enough to rank models that do. Stated wherever a score appears.
- **A public suite.** The tests and solutions are in the repository. A model trained on it could have seen them.
- **The grader shares a process with the program.** A program written to deceive the counting script could forge its counts. The static checks refuse the plain routes, the harness reads a bounded amount of output and checks every field of the result line, and the lane protects the host, not the score, from an adversarial program. A separate result channel is a later hardening.
- **A shared defect met on the way.** The report builder splits `requests.jsonl` with `str.splitlines()`, which also splits at U+2028, U+2029 and U+0085. This experiment always saves replies, so it writes its rows with those characters escaped. The report builder itself is not changed here.
- **A container is an isolation measure, not a guarantee.**
- **Planning sizes.** Sizes not recorded in the repository came from search results. The lock decides the tier at run time, and a file that lands in another tier, or in none, is not run as planned.
- **Reasoning.** A model that thinks by default spends output tokens before its program. Ollama cases switch thinking off (or to low for gpt-oss); the other harnesses take no such field from these cases, so harness differences include it.
- **Harness behaviour beyond memory is unknown** for the pinned versions. The experiment records it instead of assuming it.
- **Sampled, device-wide counters.** A short peak can be missed, another process counts, and placement is what the backend logged.
- **Paging evidence on Windows** needs an operator attestation; without it an `xlarge` run there is `offloaded_unknown`. Under WSL2 the guest's counters can show paging, and ruling it out needs the attestation too.
- **The per-call timer cannot interrupt one built-in operation.** A program that spends its time inside one runs to the wall-clock limit of its container and loses the calls it would have passed.
- **The disk counter is system-wide.** It counts every process, and a read of the swap file like a read of the model file.
- **Disk space and time.** Ollama copies a file on import, so the largest file needs its size twice. Hashing a 120 GiB artifact before every job takes minutes.
- **The diagram's numbers** are those of the Raider profile; another profile gives other bounds.

## Decisions needed from the owner

Part A ships the recommended choice for each; a different answer changes a later run or a small part of the code.

1. **Downloads.** Which of the 17 files to fetch, by name, source and size, after the sizes have been read again. Recommended: the five primary files first (about 186 GiB), then the rest group by group.
2. **The `large` bound.** Recommended: 85 % of the GPU budget (18.7 GiB). A higher bound admits files that the capacity rule is likely to fail.
3. **Primary models and origin.** Recommended: the coder model of each tier as primary, with a US model in every tier of the matrix. The owner may prefer US primaries; that is a change of one flag in the matrix.
4. **Grading in the job.** Recommended: yes, with Docker on each measuring host, and late grading where there is none.
5. **Reasoning.** Recommended: as shipped. The alternative is an explicit setting on every harness, once each is known to take one.
6. **An invalid reply fails the attempt.** Recommended: keep the shared rule.
7. **Extra engine arguments.** Recommended: refuse them in this version. If a harness needs a flag to map a file larger than memory, allow that flag by name after review.
8. **More tasks and languages.** Recommended: measure first with the six, then extend the suite with tasks from real work outside the repository.

## Evidence

Checked on 2026-12-07 and 2026-12-08 on Linux with Python 3.13, CPU only, without a model, a GPU or a Docker daemon:

- The prototype passes its 69 tests, and the repository's whole suite passes with it.
- The fixture campaign runs through the scheduler and the report: six tasks, six valid formats, six static passes, no timing, and a bundle without program text.
- A `generate` job ran end to end against a loopback server that answered with the reference solutions, with a scripted backend, scripted GPU readings and a scripted grader: tier `small`, verdict `in_vram`, six of six tasks passing. The same for a run that left VRAM, an offloaded run, a server that did not start, a server that answered no request, an Ollama server that loads and one that refuses to, and a missing grading image.
- A graded fixture campaign ran through the scheduler with a stand-in for the `docker` command that executed the container's script on the mounted files: six of six reference solutions passed their hidden tests.
- The container's script passes its tests on programs of this repository: results, wrong results, exceptions and their subclasses, load errors, exits, endless loops, a swallowed time limit, and programs that fill memory with large objects, with small ones, in a global, and while they are released.
- Two independent reviews of the built tree, for correctness against the code it calls and for the security of the grading lane, gave 18 findings; each was checked against the code and fixed. A second round of three reviews, of completeness against the request, of correctness and of the security of the lane, gave 19 more after Part A was carried out; a verifier confirmed the three most serious, and all are answered: 17 in the code and the documents, two as decisions 8 and 9 above.
- The 38 generated example files plan on all three OS profiles, and an operator copy with a pins file plans 85 jobs.

The checks of pull request 176 ran the whole suite on Windows and Linux with Python 3.11, 3.12 and 3.13 at the revision that was merged.

Not checked: a model, a GPU, the managed launch of any harness with these cases, a Docker daemon, Windows for this revision before its checks have run, and every model size that is not recorded in the repository.
