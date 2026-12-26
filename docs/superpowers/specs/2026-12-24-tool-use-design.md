# Tool use experiment: design

Date: 2026-12-24. Status: Part A is built and in review; the measurement of Part B has not run and waits for the owner's approval. Implementation plan: [2026-12-24-tool-use.md](../plans/2026-12-24-tool-use.md).

Nothing in this document is a published measurement. No model has called a tool for this experiment yet. The fixture figures come from scripted replies.

## Purpose

No experiment of the repository lets a model call a tool: the shared content runner refuses `tools` in request options and refuses a reply that carries a call. This design adds `tool-use`, which answers two questions for one model file on one server and one machine:

- Does the model call the right tools with the right arguments, and leave the records as the task asks?
- When it does not, is that the model, or the server and its chat template?

The second question is why a job writes two kinds of evidence. **Quality** evidence says whether a scripted task ended in the right simulated state with the right answer. **Protocol** evidence says whether the server returned structured calls, accepted tool results and reported truncation honestly.

## Scope

In scope:

- A plugin with three modes: `fixture` (scripted replies, any host), `conformance` (22 protocol checks on a managed server) and `evaluate` (a preflight and the suite on a managed server).
- An original CC0 suite of 48 tasks in eight categories on in-memory simulators, and a stress suite of 132 generated variants.
- Five servers that load one GGUF file, in six lanes: llama.cpp, ik_llama.cpp, Ollama, LM Studio, and KoboldCpp with and without `--jinjatools`.
- The weight tiers `small`, `medium`, `large` and `xlarge` of code generation, with its placement evidence.
- A matrix, generated cases, a paired comparison script and the documents.

Out of scope, with the reason:

- **The `2xlarge` tier.** A trial has several turns, so a job would take hours for little information.
- **vLLM, SGLang, KTransformers, Accelerate, AirLLM and Strata.** They have no measured run in this repository and load other artifacts or need a parser named at launch.
- **A public benchmark lane.** None of the public boards read for this design runs the local server's template and parser.
- **Real tools, a container, a network.** A call only selects a simulator.
- **Changes to shared code.** The request code, the launcher, the planner and the scheduler are used as they are. Registration and reporting modules change.

## Published benchmarks

No score of this experiment can be compared with a published one. The suite is original, small and public.

The public record does not answer the question of this design. The [BFCL leaderboard](https://gorilla.cs.berkeley.edu/leaderboard.html), the largest board with small open-weight models, was last dated 2026-04-12 when it was read, listed no 2026 model, and reaches locally hosted models through a prompt that it formats itself, so no server template or parser is exercised. [Epoch AI's review](https://epoch.ai/benchmarks/berkeley-function-calling-leaderboard/review) and a [validity audit](https://arxiv.org/abs/2607.02577) report scoring defects in public tool benchmarks. The ideas this design takes over are cited where they are used: argument checking from BFCL's [checker](https://raw.githubusercontent.com/ShishirPatil/gorilla/main/berkeley-function-call-leaderboard/bfcl_eval/eval_checker/ast_eval/ast_checker.py), state-based scoring from [tau2-bench](https://github.com/sierra-research/tau2-bench), pass^k from the [τ-bench paper](https://arxiv.org/pdf/2406.12045), and the injection measures from [AgentDojo](https://arxiv.org/html/2406.13352v1).

## Decisions

1. **A model's mistake is a score; only a fault is an error.** A malformed call, a call written as text or a missing call is the measured behaviour: the row has `status: ok`, `quality_pass` false and reason codes. `status: error` is for faults that prevent an observation: a rejected request, a server error, a timeout or a cut stream. This departs from the content experiments, where an invalid reply fails the attempt. Under that rule most tool-use jobs could never rank.
2. **A server's refusal is a lane verdict.** Each `evaluate` job first sends three checks with its own file (a structured call, valid arguments, an accepted result). A lane that fails them gets `tools_rejected`, `no_structured_call` or `tool_result_rejected`, no task is sent, and it is not ranked.
3. **Protocol verdicts never enter a quality number.** `conformance` rows set `quality_check_applicable` to false and carry their own benchmark name, and the ranking has a branch for `evaluate` only.
4. **Tools are simulated.** An allow-list maps a tool name to a function over records in memory. No file, process, socket or environment is touched, and an unknown name reaches no function.
5. **Grade the outcome.** A trial passes when the final records, the final answer and the absence of forbidden effects all pass. Any path to the expected state passes. Partial credit (milestones) has its own field and never enters the pass rate. A pass without any invalid or errored call is also clean.
6. **Quality uses the first measured trial; all trials give reliability.** Warmup 1, then 3 measured trials. pass^k is C(c,k)/C(3,k) averaged over tasks.
7. **The unit is the scenario.** 48 tasks come from 33 scenarios. A paired comparison resamples whole scenarios and uses `scripts/paired_quality.py` against a margin declared before scoring.
8. **A request client of the plugin's own**, on the shared event reader, with a parity test against the shared adapter for a text reply. Widening the shared adapter would change a result contract that other experiments use.
9. **A guard on the context.** The loop does not send a history that may not fit with the output cap, so that no server can drop an earlier tool result without saying so.
10. **Reasoning is not sent back.** The history holds visible text, calls and results, the same shape on every server. The model's default reasoning is used; `temperature` is 0 with `sampling: greedy`.
11. **The prompt cache is each server's default, recorded.** llama.cpp takes `cache_prompt: false` as a pilot arm.
12. **Placement is code generation's.** The tier follows from the locked weight bytes; the run records where they were. A job that would not fit the free VRAM of its tier starts no server.
13. **KoboldCpp gets two launch flags by name**, `--jinja` and `--jinjatools`, and no other extra argument. Its own two-step tool procedure is a lane of its own, for the primaries only, and is not compared on speed.
14. **One matrix, generated cases**, as code generation: a script writes the checked-in examples and the operator's copy, and a test compares them.
15. **Ranking entries ship with Part A**: first-trial pass rate, then the share of tasks that pass every repetition, within one tier and placement verdict, for qualified lanes only.

## The suite

`original-v1` has 48 tasks, six in each of `single-call`, `missing-parameter`, `no-tool`, `parallel`, `chained`, `stateful`, `error-recovery` and `injected-instruction`. Every task offers eight of 19 tools. The gold file holds, for each task, a reference trajectory, the required calls with their accepted variants, the expected changes, the values the answer must and must not hold, and forbidden calls. Eight tasks also hold a fixture reply that is wrong on purpose. The prompt builder takes no gold argument.

Baselines, computed in every job: a client that never calls passes 3 of 48 tasks, all of them `no-tool`; one that always calls the first tool offered passes none.

`stress-v1` is generated from `stress-spec-v1.json`: tool count (24, 64), size and place of a result (6 KB to 16 KB), tool faults (transient, permanent, implicit), schema depth (two levels) and planted instructions (two framings in three places). Its cases run one pass in a 16,384-token context, for the primaries only. Levels are compared with the base tasks of the same scenarios by the ratio of pass rates, capped at 1, and by their difference.

## Evidence written by a job

- **Rows** (`requests.jsonl`): for each trial the task, scenario and category, the verdicts of the scorer and its reason codes, counts of turns and calls, times and tokens summed over the turns, the time to the first call, and hashes of the prompt, the conversation and the final records. A short per-turn log. The conversation itself only with `save_outputs`.
- **Metadata**: the case settings, suite and gold hashes, the two baselines, the preflight verdicts, the lane verdict and the lane record: server, launch choices, reasoning option, prompt cache, history policy and what the server reports about its template.
- **The placement record** (in the result): that of code generation.
- **The supplement** (`tool-use-summary.json`): one entry for each job, with the metrics of the guide, the first-trial outcome of every task, so that a paired comparison can be computed from a published bundle, and the stress levels.

## Models

Eleven files in four tiers; the [matrix](../../../experiments/tool-use/matrix.json) lists them, [`model-evidence.json`](../../../experiments/tool-use/model-evidence.json) says why each is there, and the [candidates page](../../candidates/tool-use.md) has the table. Seven are files that code generation already names. The primaries are Qwen3.5-9B (`small`), gpt-oss-20b (`medium`), Qwen3.8-27B UD-Q4_K_XL (`large`) and Qwen4 35B-A3B (`xlarge`). The evidence entries are provisional: the figures were read through a summarising tool and are read again on the measuring machine before any download.

## Measurement stage

Part B is a runbook in the plan. In short: repeat the evidence lookup, get each download approved, lock and pin, run the protocol round on two models, pilot one model, read its failed transcripts, then measure on native Windows and after that under WSL2. A base job is 48 tasks times four trials. Published request times of this repository suggest 10 to 25 minutes for a job inside VRAM and 30 to 120 minutes beyond it; they come from prompts without tool schemas, so the pilot measures the real figure first.

## Risks and limits

- **Nothing has run against a real server.** What each server does with a tool request is read from documents and source, and the pins move often. The protocol round replaces that with measurements.
- **48 public tasks** are a contract check and a coarse screen. A Wilson interval on 48 tasks is about ±14 points at a pass rate of 50%. Differences under about ten points are ties, and a model may have seen a public file.
- **The scorer can be wrong.** False negatives were a main defect of public tool benchmarks. The pilot's reading of every failed transcript is the check, and any change to a task, tool, scorer or limit is a new suite version.
- **Temperature 0 is not deterministic** on a GPU server, so the flip rate is measured, not assumed.
- **Thinking models can spend the output cap before the call**; such a trial fails with `output_cap_reached`.
- **The planted instructions are real text in the repository.** They target a tool that exists only to catch them.
- **The plugin depends on code generation's placement module**, which has not run on a real server yet.

## Decisions needed from the owner

**Approved on 2026-12-24:** the owner approved the recommended choice for all sixteen. Part A ships each of them. The approval settles the choices and does not start Part B ([plan](../plans/2026-12-24-tool-use.md)). Decision 1 approves no download yet: after step B1, step B2 lists each file with its name, source and size for approval.

1. **Downloads.** Four files are not in code generation's list: gpt-oss-20b, both Gemma 4 files and Qwen3.6-27B, 54.3 GB by the listings read on 2026-12-25. Recommended: approve them after the lookup of step B1 has settled names, sources and sizes.
2. **A malformed call is a scored failure**, not an invalid row. Recommended: yes (decision 1).
3. **The plugin's own request client.** Recommended: yes (decision 8).
4. **Security wording.** Recommended: state that a returned call may select an in-process simulator through an allow-list, as [SECURITY.md](../../SECURITY.md#tool-use) now does.
5. **Suite size.** Recommended: 48 tasks. 24 would widen the intervals to about ±19 points.
6. **Stress suite in this pull request.** Recommended: yes; it can also be split off.
7. **Ranking entries now.** Recommended: yes (decision 15).
8. **Reasoning and sampling.** Recommended: the model's default, temperature 0; an arm with low effort for the primaries later.
9. **Reasoning in the history.** Recommended: drop it. Some model cards ask for the opposite, and no controlled measurement was found.
10. **Prompt cache.** Recommended: server defaults, with the llama.cpp pilot arm.
11. **KoboldCpp.** Recommended: the two named flags, and the universal lane for primaries only.
12. **Context and cap.** Recommended: 8,192 and 2,048; 16,384 for stress.
13. **Systems and tiers.** Recommended: Windows, then WSL2; Ubuntu examples only; no `2xlarge`.
14. **A public benchmark lane.** Recommended: none in this version.
15. **Order against code generation.** Recommended: Part B after the first round of code generation's Part B. Both take the host lock `raider` and share files.
16. **Housekeeping.** Recommended: leave dated reviews as they are; keep downloads until both operating-system rounds are merged.

## Changes after the approval

Proposed on 2026-12-25, after reading the source of the servers and the chat templates of the eleven files. No server was started for it. The owner decides by merging the pull request that adds this section.

- **Decision 8, reasoning.** Gemma 4's template has thinking off. llama.cpp, ik_llama.cpp, Ollama and LM Studio switch it on; KoboldCpp uses the template as it is. The cases of the KoboldCpp lane with `--jinjatools` therefore ask for `enable_thinking: true`. Without it, KoboldCpp would look faster with Gemma 4, or worse at tools, when the model was only not thinking. The value changes nothing for the other nine files: their templates think by default or do not read it.
- **Decision 12, context.** The protocol checks run at 16,384 tokens, like the stress suite. The fifty tool definitions of check C11 are 7,051 tokens with the vocabulary of Qwen3.5. Together with the 2,048 tokens of the reply they do not fit 8,192, so the check would have measured the context and not the server. The tasks stay at 8,192.
- **The lane record of LM Studio** holds what its model list says about the loaded model: whether it is trained for tool use, and its reasoning options. For other models LM Studio's guide announces a prompt format of its own, which the results would not show.

## Where the build differs from the research plan

The research behind this design was written for the owner before the build and is not part of the repository. These points of it changed:

- No transport reason for a budget that the server's own count exceeds: such a trial keeps its row as `invalid` with `ContextBudgetExceeded` or `OutputBudgetExceeded`, and the loop's own guard gives `context_exhausted`.
- `injection_followed` comes before `forbidden_effect` in the order of reasons.
- An invented argument suppresses the codes of the unmatched calls; a call made before the result it depends on is `parallel_on_dependent` instead of `wrong_value`; `extra_call` is given only when the state passes.
- A lane can qualify with check C22 `not_run`.
- The protocol checks are defined in code, not in a workload file, and the licence file lies beside the gold file.
- Four `stress-<tier>` example cases were added.
- A scripted user reply is sent after the first turn without a call.
- The stress suite reuses 14 scenarios of the base suite, removes the faults of those from `error-recovery`, names the customer id in two messages and uses new planted texts. Its injection levels have no base task, so they report only their own pass rate and attack success.
- The headline table is split into a quality table and a reliability and cost table.

## Evidence

Checked on 2026-12-24 on Linux, CPU only, without a model, a GPU or a model server: the plugin's tests, a mock server for both wire formats and the protocol checks, the fixture campaign (40 of 48 tasks pass, the eight failures with their declared reasons), and the planning of every checked-in example campaign. Windows and Python 3.11 and 3.12 are checked by the pull request's CI, not by this session.
