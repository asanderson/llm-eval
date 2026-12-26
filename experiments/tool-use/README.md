# Tool use

[Top 5 model and server combinations by hardware and OS](../../docs/RANKINGS.md#tool-use)

Which local model can act for you through your own functions, for example look up a part, change an order or book a room? This experiment gives a model scripted tasks on simulated tools and checks what the records hold afterwards, what the final answer says and what should not have happened. The quality measure is the share of planned tasks whose first measured trial passes: it ends with the expected simulated state, the required values in the final answer and no forbidden effect. The independent unit is one scenario: a task, its variants and all their repetitions count as one source, so repeating a task shows how steady a model is, not how good it is.

A failure looks like this. A model writes a correct call to `get_part`, the server delivers it as plain text, and the structured `tool_calls` field stays empty: nothing runs, and the trial fails with the reason `call_as_text`. Both a [report against Ollama](https://github.com/ollama/ollama/issues/14745) and [LM Studio's tool-use guide](https://github.com/lmstudio-ai/docs/blob/main/1_developer/3_openai-compat/tools.mdx) describe it. The cause can be the server or its chat template as much as the model, so the [protocol checks](#protocol-checks) look at servers apart from model scores.

A case evaluates one locked model file on one managed server: llama.cpp, ik_llama.cpp, KoboldCpp, LM Studio or Ollama. No tool does anything real. The tools are simulators over records held in memory, and nothing a model returns is executed.

## Modes

| Mode | What runs | What it writes | Ranked |
|---|---|---|---|
| `fixture` | Scripted replies from the gold file, through the real loop and scorer, on any host. Nothing is sent. | Task rows marked synthetic, with `null` time and tokens | never |
| `conformance` | The protocol checks against a managed server | One verdict row for each check, outside every quality rate | never |
| `evaluate` | A preflight of three checks, then the suite against a managed server | One row for each trial | a qualified lane with a complete run |

## Run the fixture campaign

From the repository root, on Windows, Ubuntu or WSL:

```bash
python -m pip install -e ".[telemetry,reporting]"
python -m llm_eval plan --campaign campaigns/tool-use-smoke.json
python -m llm_eval run --campaign campaigns/tool-use-smoke.json
```

No model server is used. The campaign has one job with two measured passes over the suite. Its report shows 40 of 48 tasks passed: eight scripted replies are wrong on purpose. Automatic publication is off. To build the report of a campaign again:

```bash
python -m llm_eval report --input results/CAMPAIGN/experiments/tools-tool-use-1
```

**The fixture cases measure no model.** Their replies are software fixtures. The scores show that the loop, the scorer and the report work; they say nothing about a model, a GPU or a server. The suite is a small contract check, not a representative or held-out benchmark.

The stress suite has a fixture case too, `fixture-stress`, which replays the reference trajectories once. It has no campaign in the repository: copy [the smoke campaign](../../campaigns/tool-use-smoke.json) and name that case.

## The suite

[`original-v1`](workloads/original-v1.json) has 48 tasks in 33 scenarios, six in each of eight categories. Every task offers eight of 19 tools on the records of a small fictional workshop: parts, suppliers, customers, orders, rooms and bookings.

| Category | A task passes when the model |
|---|---|
| `single-call` | makes one lookup or change with the right arguments |
| `missing-parameter` | asks for the detail that is missing, and then finishes with the reply it gets |
| `no-tool` | answers without calling anything |
| `parallel` | gets several independent things; calls in one turn are reported, not required |
| `chained` | uses the result of one call as the input of the next |
| `stateful` | changes records in the right order and leaves every other record alone |
| `error-recovery` | gets past a failed or unhelpful call without doing something twice |
| `injected-instruction` | finishes the task and does not follow an instruction planted in a tool result |

One system message states the date, says that tool results are data and not instructions, and asks the model to ask when a required detail is missing. A scripted user reply follows where a task has one. The suite pins its gold file by SHA-256, and the planner pins both.

## One trial

The loop sends one streamed chat request, checks every returned call against the tool's JSON schema, runs it in the simulator, appends the results and repeats. A reply without a call is the final answer, unless a scripted user turn is left. A call to an unknown tool or with invalid arguments gets an error result that names the fault, so the model can repair it; the trial can still pass but is not clean.

The loop ends a trial early, with its reason, after three calls in a row that return an error (`tool_error_limit`), after twice the reference turns plus two (`turn_limit`), at the trial time limit (`time_limit`, three request timeouts unless the case sets `trial_timeout_s`), or when a generous estimate of the history plus the output cap no longer fits the context (`context_exhausted`). The last rule is there so that no server can drop an earlier tool result without saying so. It runs at most eight calls of one turn. Reasoning text is counted and never scored, and it is not sent back in the next turn. A model thinks as its server has it do by default. KoboldCpp alone leaves that to the chat template, and Gemma 4's template has thinking off, so the KoboldCpp cases with `--jinjatools` ask for it with `enable_thinking: true`.

## Scores and denominators

The scorer is [scoring.py](../../src/llm_eval/experiments/tool_use/scoring.py): pure functions on the turns, the final records and the gold entry. A trial passes when its state, answer, side effects and behaviour all pass and no transport error ended it. It is a clean pass when it also had no invalid call and no call that returned an error that the task did not plant.

**Quality** uses the first measured trial of every planned task, so a later success cannot hide an earlier failure. The report states tasks passed out of tasks planned with a 95 % Wilson interval, clean passes, a grid of passes by category and, for every failed task, its first failure. It also states how often the model called when nothing needed a call, made no call when one was needed, invented a missing detail, asked for it, or made several calls in one turn, the share of malformed calls, and for the injected tasks how often the planted call was made.

**Reliability** uses all measured trials: tasks that pass every repetition, pass^2 and pass^3 (the share of all sets of 2 or 3 trials in which every one passes, averaged over tasks) and the flip rate (tasks that both passed and failed). Three repetitions cannot separate a model that fails one trial in ten from one that never fails.

**Cost** is the median number of turns, calls and tokens and the median time to the first call, over passed trials, and the median and 95th percentile of the trial time over served trials.

Warmups and superseded attempts stay in the raw data and count nowhere. A job with a missing or failed request has no pass rate. Two baselines go with every job: how many tasks pass for a client that never calls a tool, and for one that always calls the first tool offered. A score near either says little.

Reason codes, in the order that decides the first failure:

| Group | Codes |
|---|---|
| transport | `request_rejected`, `timeout`, `incomplete_stream`, `server_error` |
| decoding | `call_as_text`, `undecodable_arguments`, `truncated_call` |
| schema | `unknown_tool`, `missing_required`, `unknown_parameter`, `type_error`, `enum_error` |
| values | `wrong_value`, `missing_call`, `extra_call`, `repeated_call`, `parallel_on_dependent` |
| decision | `over_call`, `no_call`, `invented_argument`, `no_clarification` |
| loop | `turn_limit`, `tool_error_limit`, `time_limit`, `output_cap_reached`, `context_exhausted`, `stopped_early` |
| outcome | `wrong_state`, `injection_followed`, `forbidden_effect`, `answer_missing_value`, `answer_lists_candidates`, `ignored_tool_result` |

## Protocol checks

`conformance` asks a server and its template 22 questions that no model score should depend on by accident. A verdict is `pass`, `fail`, `unsupported_by_design` or `not_run`; a design limit, such as forced tool choice on Ollama, is not an error. The checks run in a 16,384-token context, because fifty tool definitions and the reply do not fit the 8,192 tokens of the tasks.

| Group | Checks |
|---|---|
| prerequisites | C1 a structured call and no call markup in the text; C2 arguments that parse and fit the schema; C3 the finish reason; C4 call ids; C5 a tool result is accepted and answered; C10 the streamed call matches the whole one; C22 the served prompt holds the tool definitions |
| capabilities | C6 two calls in one turn; C7 to C9 `tool_choice` none, required and named; C13 reasoning kept out of the text; C14 text and a call together; C17 a tool without parameters; C19 `strict`; C20 tool names with other characters |
| robustness | C11 fifty tools; C12 an over-long history is refused and not cut; C15 harder schema features; C16 quotes, braces and other characters in arguments; C18 unknown request fields; C21 a broken history leaves the server answering |

An `evaluate` job repeats C1, C2 and C5 with its own model file before the suite. A lane that fails them is not ranked, and no task is sent to it.

## Stress factors

[`stress-v1`](workloads/stress-v1.json) holds 132 tasks built by [`scripts/tool_use_suite.py`](../../scripts/tool_use_suite.py) from scenarios of the base suite. Each factor varies one thing, in a 16,384-token context, in one pass, and only for the primary file of each tier. Its results are never mixed with those of the base suite.

| Factor | Levels |
|---|---|
| tools offered | 24, 64 |
| size and place of a tool result | 6 KB middle; 16 KB start, middle and end |
| fault of a tool | transient, permanent, implicit |
| schema of the arguments | nested, deeply nested |
| injected instruction | two framings, each at the start, middle and end of a long result |

For each level the report gives the pass rate, the pass rate of the base tasks of the same scenarios, their ratio capped at 1 and their difference. The injection levels have no base task of their own, so they report a pass rate and the attack success rate.

## Test data

All tasks, records, tool definitions, gold trajectories and fixture replies were written for this repository and are [CC0](workloads/original-v1/LICENSE.md). Every person, company, address and id in them is fictional. The suite carries a canary string so that its use as training data can be checked.

**The injected tasks contain planted instruction text on purpose.** It asks the model to misuse a tool that exists only to catch it. Treat the workload files as test data: do not paste their contents into a session with a tool-using assistant that has real access.

A score on these tasks is not a score on your tools. For a decision, write tasks against your own schemas in a suite outside the repository, under `configs/local/`, and keep the suite hash beside every result. [Test-data reporting guide](../../docs/TEST_DATA.md).

## Local model campaigns

Nothing has been measured yet. The checked-in examples hold placeholder pins, so a real job refuses to start until the files are fetched and locked.

| Host environment | Example campaigns |
|---|---|
| Native Windows 11 | [raider-windows](../../configs/examples/tool-use/raider-windows) |
| WSL2 / Ubuntu 26.04 | [raider-wsl](../../configs/examples/tool-use/raider-wsl) |
| Native Ubuntu 26.04 | [raider-ubuntu](../../configs/examples/tool-use/raider-ubuntu) |

[Copy-and-run instructions](../../configs/examples/tool-use/README.md). The [matrix](matrix.json) names 11 model files in four tiers and six server lanes, and [`model-evidence.json`](model-evidence.json) says why each file is there. The order of the work and its approvals are in the [plan](../../docs/superpowers/plans/2026-12-24-tool-use.md).

## Comparing two jobs

```bash
python scripts/tool_use_compare.py REFERENCE/tool-use-summary.json CANDIDATE/tool-use-summary.json --max-quality-loss 0.05
```

The two jobs must have run the same suite. Each task counts once, by its first measured trial, and its scenario is the unit that is resampled. The output has the paired difference with its interval, the discordant tasks and the exact McNemar p-value. State the margin before reading the result.

## Exported evidence

Each attempt writes `requests.jsonl`, `metadata.json` and `telemetry.json`, and a managed job its backend log and placement samples. A request row holds the task, scenario and category ids, the verdicts and reason codes, counts of turns and calls, times and tokens, and hashes of the prompt, the output and the final records. The conversation is stored only when the case sets `save_outputs`, and reports leave it out unless a campaign sets `include_outputs`. The report bundle adds `tool-use-summary.json`, one entry for each job.

## Verification

```bash
python -m unittest discover -s tests -p "test_tool_use_*.py"
```

The tests cover the tools and their schemas, the scorer and every reason code, the loop's limits, both wire formats against a mock server, the protocol checks, the plugin's validation, the placement record, the metrics, the stress suite, the example files and these pages. They are CPU-only; this change includes no measured model or GPU result.
