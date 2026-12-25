# Precision ladder: design

Date: 2026-12-25. Status: built and in review; no rung has run, and none runs until the owner says so. There is no separate plan file: the commits of the pull request follow the sections below.

Nothing in this document is a published measurement. The file sizes and hashes were read from Hugging Face on 2026-12-25.

## Purpose

The archive holds 2,245 jobs and cannot say what a lower precision costs one model on this machine. No experiment holds one model at two precisions. Where a model carries two labels, it is one file: the gpt-oss 20B file is recorded as `MXFP4` on three servers and as `MXFP4_MOE` on Ollama, and the Muse Glimmer 1.5 30B file as `Q4_K` and as `Q4_K_S`. Where a model ran from two files, they carry one label: Gemma 4 31B ran from the Ollama library's file on Ollama and from another file on the other servers, both recorded as `Q4_K_M`.

A precision ladder runs one model at several precisions with everything else fixed, and reports each rung against a reference rung with an interval and a verdict against a margin that was written down first. This design follows issue 357.

One statement of that issue is corrected here. It says that only 107 jobs carry a precision, in the model ID. The `quantization` field of the resolved configuration records one for 1,644 jobs: those of categorization, summarization, visual analysis and embedding models. The index did not show it.

## Scope

In scope:

- A catalog file that declares the ladders, and a module that reads it.
- The precision of a job as a column of the results index and a field of the setup evidence files.
- A ranking rule for the rungs.
- A script that compares the rungs of a ladder task by task.
- Example cases and campaigns for two ladders on entity recognition and financial analysis.
- The documents.

Out of scope, with the reason:

- **Any run.** The owner starts the measurement.
- **Legal memos.** The legal projection publishes cohort aggregates, and its jobs record no model file in the shape the comparison reads. A ladder there is work in the legal plugin.
- **Inputs of 16K and 32K tokens.** No suite of that length exists in the repository.
- **Summarization, categorization and visual analysis.** Summarization has 4 tasks; the other two are near their ceiling. The script would compare them, and an interval needs more sources.
- **A paired difference of micro-F1.** The script compares passed tasks, which for entity recognition is the share of texts whose mentions are all right.
- **The nightly pin check.** A ladder stays at its commit, so there is nothing to move.
- **Changes to the planner, the runner or a case schema.** A ladder job is an ordinary job.

## Decisions

1. **A ladder is declared in the catalog, before it runs.** `catalog/precision-ladders.json` names the files of one quantizer at one commit, the reference rung, `max_quality_loss` and `minimum_sources`. The margin is in the repository history before the first result.
2. **A job belongs to a rung by the file it loaded.** The key is the SHA-256 in `model_sha256`. No new case field, no label to trust, and it works for bundles that are already published. A file stands on one ladder only.
3. **The reference rung is an ordinary run.** For `gemma4-31b` it is the Q8_0 file that the artifact pins already hold. So only the other rungs get a rule of their own.
4. **Both ladders compare with Q8_0**, as the issue asks. For Gemma 4 E4B the BF16 rung then shows whether Q8_0 itself loses anything.
5. **Gemma 4 at two sizes, from one quantizer.** Gemma 4 31B (30.7B parameters; Q4_K_M, Q6_K, Q8_0) and Gemma 4 E4B (8.0B; Q4_K_M, Q8_0, BF16), both from bartowski's repositories. The 31B model is the first example model of entity recognition and financial analysis, and its published Q4_K_M runs are from another repository, so no published job is a rung. One family at two sizes shows whether the smaller model loses more.
6. **The margin is 0.05 of the tasks, and an interval needs 10 sources**: the margin of the example in the tool use guide, and the default source count of its comparison script. The owner can change both before the first run, and not after it.
7. **Two jobs are compared only when everything but the file is equal**: experiment and mode, hardware configuration and system, server and build, chat template, context, request options, speculative decoding, every measurement setting and plugin setting, and the suite hash. The newest job of a rung counts.
8. **Each task counts once, by its first measured request, and an invalid output is a failed task.** A request that failed for another reason, or another task set, gives no verdict. The sources of the tasks are resampled: the report of a question, the source of a summary, the text itself.
9. **Time and file size stand beside the verdict.** The Q6_K and Q8_0 files of the 31B model are larger than 24 GiB, so their times describe a partly offloaded placement.
10. **A rung other than the reference earns no place in the top five.** The rungs are one model. `rank-results --ladder-rungs` prints the guide with them and does not write the page.
11. **The index shows what the job recorded.** The Precision column is `quantization`, an operator declaration. The ladder field is derived from the file.

## Files

| File | Role |
|---|---|
| `catalog/precision-ladders.json` | The two ladders |
| `src/llm_eval/ladders.py` | Validation, loading, file hash to rung |
| `src/llm_eval/reporting/index.py`, `recommend.py` | `precision` and `ladder` of a job, the column, the evidence fields |
| `src/llm_eval/reporting/rankings.py`, `cli.py` | The ranking rule and `--ladder-rungs` |
| `scripts/precision_ladder.py` | The comparison |
| `experiments/{entity-recognition,financial-analysis}/cases/ladder-*.example.json` | Twelve cases |
| `configs/examples/precision-ladder/` | Three campaigns and their guide |

## Verification

- `tests/test_ladders.py`: the file's rules, the shipped pins against the artifact pins, the campaigns against the ladder file, and that the rungs of a ladder differ in nothing but the file.
- `tests/test_precision_ladder.py`: pairing, the first measured request, invalid outputs, other settings, failed requests, too few sources, the newest job, fixtures, and the printed table.
- `tests/test_results_index.py` and `tests/test_rankings.py`: the column, the evidence fields, the rule and the flag.
- On the published results the script finds no ladder job, and `rank-results --check` reports no change.

## What the first run has to settle

- The frozen samples of the public sets, one file per experiment for all rungs.
- One llama.cpp build, and the chat template hash of each file. If the template of a rung differs, that rung has no reference and the script says so.
- Whether a JSON response format of `{"type": "object"}` suits both experiments on that build. The cases copy the published llama.cpp JSON cases.
