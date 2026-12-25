# Variability lane and task denominators: design

Date: 2026-12-25. Status: built and in review; no lane has run, and none runs until the owner says so. There is no separate plan file: the pull request has one commit of code and one of documents.

Nothing in this document is a measurement of a lane. The counts of repetitions come from the published bundles.

## Purpose

The content experiments repeat each task with one seed at temperature 0. The published categorization, summarization and visual analysis jobs hold 8,832 tasks with two or three measured requests, and not one has a pass beside a failure. The repetitions are timing samples. A report that counts quality passes over requests triples each observation, and a share of tasks that pass every repetition would equal the accuracy.

This design follows issue 361 with two changes: a report counts quality once per task, and a lane exists in which the trials of a task can differ.

## Scope

In scope:

- Task counts in the measurements table of a generic report.
- A setting of the shared content runner, `vary: seed`.
- The counts of a lane in the summarization report and summary.
- A ranking rule for lane jobs, an example case and the documents.

Out of scope, with the reason:

- **Any run.** The owner starts the measurement.
- **Restart and rephrasing lanes.** The runner talks to a server that the operator started, so it cannot restart it, and no suite holds rephrased inputs. Both are defined in the methodology and not built.
- **The other content reports.** Categorization, visual analysis, entity recognition, financial analysis and code generation accept the setting and record the trial seeds; their tables do not show the two shares yet. Summarization is the experiment the issue names first.
- **Tool use and legal memos.** Tool use has its own client and already reports the tasks that pass every repetition; legal models has its own runner.
- **`summary.json` and `summary.csv`.** Their rows keep the request counts. The legal projection validates these rows against a closed schema, and the generic bundle pins their bytes.
- **The results index.** Its Quality column already shows the experiment's task score where one exists. For hardware fit, model offloading and decision models the results guide defines quality over requests.

## Decisions

1. **Quality counts a task once, by its first measured request.** The measurements table gets `Tasks` and `Quality passes by task`; `Requests`, `Errors or missing` and the times keep every request. A row whose requests name no task shows `unavailable`.
2. **Only the README text of a generic bundle changes.** One pinned digest in `tests/test_reporting.py` moves; the six other files are as before.
3. **A lane is a setting of a case, not a new mode.** `vary` names what differs between the measured trials of a task. Only `seed` is accepted.
4. **`vary: seed` needs sampling.** The runner refuses it at temperature 0, with `sampling: greedy`, and with fewer than four trials.
5. **Trial r runs with `seed` + r; a warmup runs with `seed`.** Each request row of a lane records `trial_seed`, so a lane row is recognized by that field and nothing has to be inferred.
6. **The setting enters the measurement identity only when it is set.** Every earlier fingerprint stays as it was, the same rule that `sampling` follows.
7. **Three numbers, over all planned tasks.** The first-trial pass rate, the tasks that pass every trial and the tasks that pass at least one. A task with fewer trials than the others is incomplete and cannot pass every trial. The summary records them under `variability`, which is absent outside a lane, so an ordinary summary is unchanged.
8. **A lane job earns no place in the top five.** It is sampled and the other jobs are not.
9. **The example uses temperature 0.7** as a stand-in for the temperature of the deployment, with five trials.

## Files

| File | Role |
|---|---|
| `src/llm_eval/experiments/content_common.py` | `vary`, the trial seeds, `trial_outcomes` |
| `src/llm_eval/experiments/summarization/metrics.py` | `variability` in the summary, the lane table |
| `src/llm_eval/reporting/experiment.py` | `task_quality`, the measurements table and its sentence |
| `src/llm_eval/reporting/rankings.py` | The ranking rule |
| `experiments/summarization/cases/ollama-inkling2-mini-vary-seed.example.json` | The example case |

## Verification

- `tests/test_content_common.py`: the seeds that reach the server, the row field, the identity, the refusals, the trial counts.
- `tests/test_summarization.py`: the summary field, the table, the example case against the ordinary one.
- `tests/test_reporting.py`: the task columns, and that the summary files keep their counts.
- `tests/test_rankings.py`: the rule.
- Every published categorization and summarization bundle, replayed through the changed code, gives the summary it gave before.

## What the first run has to settle

- The temperature and sampler settings of the deployment that the lane stands for.
- Whether five trials are enough for the question, and which suite: the summarization suite has 4 tasks, so its shares describe those four tasks.
- Whether a server honours the seed at all. If every trial of every task ends the same way at a temperature above 0, check that before reading it as stability.
