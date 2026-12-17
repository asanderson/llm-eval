# Choosing a retriever, a legal review candidate or a coding assistant

[Experiment review](../EXPERIMENT_REVIEW.md) · [Published rankings](../RANKINGS.md)

The examples below use published evidence at `be26a3e`. The proposed tests and decision rules apply to future comparisons. Set the minimum quality, acceptable loss against the incumbent and time budget for each use case before inspecting the test results.

## Embedding models

**Which model should serve a search box?** On `raider-windows`, the [equal-weight ranking](../RANKINGS.md#embedding-models) puts Nemotron on Ollama just 0.04 percentage points ahead of EmbeddingGemma 2 on Ollama in mean nDCG@10, a measure of how near the top the most relevant results appear. The 24-query original suite has as much influence as the 300-query science workload. Open the [Ollama measurements](../results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md#embedding-retrieval-measurements) and the decision changes by collection.

| Workload | Model on Ollama | nDCG@10 ↑ | Recall@10 ↑ | Query p95 ↓ | Indexed passages/s ↑ |
|---|---|---:|---:|---:|---:|
| Legal summarization, 284 queries | Nemotron Embed 1B v2 | **71.06%** | **83.30%** | **36.7 ms** | **95.18** |
| Legal summarization, 284 queries | EmbeddingGemma 2 | 62.14% | 73.71% | 51.7 ms | 75.80 |
| SciFact, 300 queries | Nemotron Embed 1B v2 | 77.63% | 90.87% | 88.6 ms | 64.11 |
| SciFact, 300 queries | EmbeddingGemma 2 | **86.60%** | **95.09%** | **48.0 ms** | **65.63** |

These four jobs scored every query within a campaign marked incomplete. Nemotron leads by 8.92 points on the legal collection. EmbeddingGemma leads by 8.97 on SciFact. Both leads also coincide with faster tail latency.

On SciFact, [EmbeddingGemma 2 on LM Studio](../results/embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/README.md#embedding-retrieval-measurements) matches the Ollama quality scores. Its median is slightly slower (34.4 vs 34.1 ms), yet its p95 is faster (42.5 vs 48.0 ms). A developer with a 45 ms embedding budget might test LM Studio first. The [timers](../../experiments/embedding-models/README.md#scores-and-denominators) stop before ranking. A user also waits for queueing, index lookup and any reranker.

**Next comparison.** Repeat both artifacts on Ollama and LM Studio on native Windows, alternating server order across independent starts. Verify identical weight hashes per model, GPU placement, input prefixes, tokenizer, pooling, vector dimensions, batch policy and context across servers. Repeat separately on WSL2 where supported. The [truncation probe](../../experiments/embedding-models/README.md#truncated-input-and-the-wrong-model) checks the longest string by character count. Add token counts after prefixing and boundary tests with dense identifiers. The pinned LM Studio can silently clip inputs. Quarantine any mismatch or suspected truncation and retain the reason. Keep failed queries at zero and exclude incomplete runs from the shortlist.

**Decision and evidence.** Freeze a held-out set of real search patterns with reviewed relevance judgments, near-duplicate distractors and version conflicts. Split by document family. Compare exact retrieval against the deployed index on identical queries. Check recall at the number of passages the application actually consumes. Require a minimum recall in each critical slice and a paired 95% interval for the nDCG difference, resampling families, whose lower bound clears the allowed loss. If inconclusive, collect more families.

Among qualifiers choose the lowest warm end-to-end p95 at target concurrency for interactive search, or the highest sustained passages/s within the memory budget for rebuilds. Plot quality against p95 by collection with server labels, uncertainty bars and a latency limit. Link each point to the job and show failures beside the chart.

## Legal models

**Which drafts merit human review?** The [Windows ranking](../RANKINGS.md#legal-models) screens a single retrieved-context generation arm on 16 fictional matters. [Inkling 2 Mini on KoboldCpp](../results/legal-models/campaign-20261207T170144Z-3beb2bb4-generation-legal-models-1/README.md) and [Muse Glimmer on Ollama](../results/legal-models/campaign-20261207T191320Z-2d0adb91-generation-legal-models-1/README.md) each passed every automated check on 6/16. Critical errors affected 0/16 and 2/16 respectively. Their median times were 7.269 and 58.59 seconds. Both have **zero reviewed outcomes** in that arm. Even the [fourth entry](../results/legal-models/campaign-20261216T111301Z-e61718dd-generation-legal-models-1/README.md) has critical errors on 7/16. Use the table only to prioritize investigation.

**What could reverse the order?** The [smoke scorer](../../experiments/legal-models/README.md#known-limits-of-the-smoke-scorer) leaves proposition support unchecked and source counts can hint at the answer. Eight paired families provide very little independent evidence. The [November prompt defect](../RESULTS.md#legal-models-reports) affected both hosts. Comparing those WSL2 results with December Windows scores would confound template and OS. The [ranking key](../../src/llm_eval/reporting/rankings.py) checks suite, scorer, retrieval and prompt identity but omits generation settings, context and output cap. Add them to the comparison key and test that a changed cap separates cohorts.

**Next comparison.** Repeat each locked model across Ollama and KoboldCpp on native Windows with the v2 template, 8,192-token context and 4,096-token output cap used by the two leaders. Verify effective sampling and placement. Repeat that design on WSL2 before drawing host conclusions. Use additional approved synthetic families held out from tuning. Balance source counts across dispositions and include superseded authorities, missing evidence, adverse exceptions and cases requiring abstention. Compare no context, eligible retrieval and reviewer-selected reference context locally to isolate retrieval failures. Keep revised workflows separate and count rescoring as another assessment of the same outputs.

**Decision and evidence.** Have two blinded reviewers check disposition, material claims, pinpoint support and appropriate abstention, then adjudicate disagreements. Count invalid drafts as failures. Block advancement on incomplete review or unresolved critical errors.

Require the upper confidence bound for the share of families with any critical error to fall below a predeclared ceiling. For example, even with no failures in eight independent families, the one-sided exact 95% upper bound is about 31% (one minus the eighth root of 0.05). The smoke suite is a selected sample, so use this calculation for planning only. Report reviewed acceptance, correction minutes per accepted draft and p95 generation time separately.

Show critical errors and review coverage before speed in an aggregate table. Preserve the [publication gates](../../experiments/legal-models/README.md#classification-gates-and-the-report-projection). Keep reviewer notes, text and new diagnostics local. Use only authorized, allowlisted aggregates, respect suppression without reconstructing hidden cells, and require separate manual authorization for each published bundle or correction. Exclude private matters and automatic publication.

## Code generation

**Can a developer get a correct function within a waiting budget?** The [ranking](../RANKINGS.md#code-generation) has no published jobs. Label the five compatible harnesses in the [guide](../../experiments/code-generation/README.md) as supported until measurements exist. The fixture returns reference solutions. The [six Python tasks](../../experiments/code-generation/README.md#test-data) have 6–11 hidden calls each. One task changes pass@1 by 16.7 percentage points. The tests are public even though the prompt omits them.

**Next comparison.** Start with one locked medium GGUF on llama.cpp and KoboldCpp, first on [Windows](../../configs/examples/code-generation/raider-windows/campaign-in-vram.json) and then separately on [WSL2](../../configs/examples/code-generation/raider-wsl/campaign-in-vram.json). Match prompt rendering, temperature, context, output cap, concurrency and grader image. Alternate start order and verify full GPU residency. Extend to offloading only after that control works. Under the [Raider budgets](../../experiments/code-generation/README.md#tiers), a 70 GiB file falls into the offload tier on Windows and the disk tier on WSL2. Require [placement evidence](../../experiments/code-generation/README.md#placement-evidence) for each claim. Separate paging from resident runs and keep unknown placement or a single disk read out of recommendations for sustained disk streaming.

Freeze unseen function repairs and transformations split by source project, including malformed inputs, boundary values and regression cases. Check that reference implementations pass and deliberately faulty variants fail. Keep repository-wide edits in a separate future benchmark.

Preserve [container isolation](../SECURITY.md#code-generation-grading) after server shutdown. Run each eligible program in its own unprivileged, networkless, read-only container with resource and time limits. Never execute generated code on the host. The grader shares a process with the submission, so investigate suspicious passes independently within isolation.

**Decision and evidence.** The [metric](../../src/llm_eval/experiments/code_generation/metrics.py) counts every non-null grade status in `graded_tasks`, including [`not_run`](../../src/llm_eval/experiments/code_generation/grade.py). Show counts from planned tasks through static acceptance, actual execution and all tests passed. Count static rejection, missing replies and program timeouts against first-attempt success. Quarantine infrastructure failures and require complete graded generation jobs for ranking. Never count a regrade as fresh generation. Test the report with a known bad submission, a deliberate static rejection and an unavailable grader. Verify that the first two lower pass@1 while the third blocks the job.

Plot pass@1 against warm p95 by tier and verified placement. Include cold load time, repeat stability and total elapsed seconds per correct solution including failures and grading. Advance the faster pair only when the paired quality interval across held-out projects clears the allowed loss and p95 meets the waiting budget. Otherwise show the tradeoff or mark evidence insufficient.
