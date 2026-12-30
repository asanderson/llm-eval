# Which model and server should I run here?

Use the [top five](RANKINGS.md) to choose candidates for your own workload. **Start with the best supported answer on your machine. Compare speed only after establishing acceptable quality.** In particular, the first entry in a table can be the quickest of many perfect scores on a very small test.

This review follows 359 published reports and 752 jobs through December 10, 2026 UTC at `be26a3e`. It inspects the ten experiment protocols, their scoring code, selected raw requests, and the [published archive](results/README.md). It uses existing measurements. All follow-up runs, budgets and promotion criteria below are proposals. No new hardware measurements or human grades are implied.

## Follow the decision

| Real use | What can change the order today? | Next evidence to collect |
|---|---|---|
| [Classify support tickets](review/CONTENT.md#categorization) | 25 of 33 eligible Windows pairs tie at perfect quality. | Rare and ambiguous labels, abstentions and the cost of missed escalations. |
| [Generate working code](review/SPECIALIZED.md#code-generation) | No published jobs. A recorded grading status can include an unexecuted submission. | Actual isolated test executions, hidden passes per planned task and time to a passing solution within each size and placement group. |
| [Route an assistant request](review/SYSTEMS.md#decision-models) | All 14 Windows and 10 WSL pairs pass the same two routing questions. | Final answers against a fixed generator, with reload time and fallback cost. |
| [Retrieve evidence](review/SPECIALIZED.md#embedding-models) | Three retrieval collections have three different leading models on Windows. | Judged queries from the deployment, recall at the consumed depth and end-to-end tail latency. |
| [Keep a long conversation on GPU](review/SYSTEMS.md#hardware-fit) | The two fastest GPT-OSS setups pass 24/27 each. The leader changes when the deadline moves from one second to two. | Actual context occupancy, placement confirmation and correct answers within deadline. |
| [Prepare a memo for review](review/SPECIALIZED.md#legal-models) | The best automated result on the Windows ranking is 6/16 on fictional matters. Review is pending. | Blind review of support, disposition, critical errors and editing time. The legal guide describes [how a blind sample is compared with the automated checks](../experiments/legal-models/README.md#calibrate-the-proxy-against-a-blind-review). |
| [Run a model larger than VRAM](review/SYSTEMS.md#model-offloading) | Short smoke answers can hide paging, incomplete reasoning and large output length differences. | Paired placement trials with fixed-length diagnostics and a separate graded workload. |
| [Summarize meetings](review/CONTENT.md#summarization) | A negated action can pass the phrase proxy on the four-document pilot. | Supported claims, omissions, corrections and reviewer effort on new meetings. The summarization guide describes [how a blind sample is compared with the proxy](../experiments/summarization/README.md#calibrate-the-proxy-against-a-blind-review). |
| [Transcribe calls](review/CONTENT.md#transcription) | On Windows the fewest errors came from a pipeline slower than real time (1.054). In WSL2 it ran [at 0.981 on 2026-12-24](results/README.md#transcription-of-five-models-in-wsl2-and-gemma-4-e4b-again-on-windows-without-drafts-2026-12-24). | Speaker-disjoint calls and word errors among pipelines able to keep up. |
| [Read images and sequences](review/CONTENT.md#visual-analysis) | 20 of 25 eligible Windows pairs get all five tasks right. | New scenes, legibility changes, temporal counterexamples and separate format scoring. |

## Why the workload mix matters

Take the [Windows embedding results](results/index/recommended/raider-windows/embedding-models.md). Fix the 21 pairs covering all three collections at 8,192 tokens. Hold the scored queries constant and change only their weights. Higher nDCG@10 means better ranking of relevant documents near the top.

| Weight assigned to original / legal / SciFact | Leading model | Weighted nDCG@10 |
|---|---|---:|
| 1 / 1 / 1, the published comparison | Llama Nemotron Embed 1B v2 | 82.21% |
| 24 / 284 / 300, one vote per query | EmbeddingGemma 2 | 75.61% |
| 0 / 1 / 1, omit the small authored pilot | Qwen3 Embedding 8B | 74.53% |

Compare models **within** each row. Scores across rows estimate different workloads. Even the first row hides a tradeoff. Nemotron on Ollama leads EmbeddingGemma 2 on LM Studio by only 0.042 percentage points with a mean of request medians of 41.45 versus 22.68 ms. The difference in quality needs independent queries and paired uncertainty estimates. Comparing these two configurations cannot isolate a server effect.

<details><summary>Reproduce the sensitivity calculation from the repository root</summary>

Use the reviewed archive with the package installed. Fix the same three suite IDs and intersect the same eligible configurations before reweighting. This example reports the leading primary score. Multiple servers can achieve that score.

```python
from pathlib import Path
from llm_eval.reporting.index import collect
from llm_eval.reporting.rankings import AGGREGATES, cohorts, eligible_pairs

exp = 'embedding-models'
jobs = [j for j in collect(Path('.')) if j['experiment'] == exp
        and j['hardware'] == 'raider-windows' and j['os'] == 'windows-11-native'
        and j['context'] == 8192 and j['date'] <= '2026-12-10']
groups = {next(iter(g.values())).workload: g for g in cohorts(jobs)}
rows = eligible_pairs(exp, [groups[name] for name in AGGREGATES[exp]])
print(len(rows))
for weights in [(1, 1, 1), (24, 284, 300), (0, 1, 1)]:
    def score(row):
        return sum(w * r.quality for w, r in zip(weights, row[1])) / sum(weights)
    best = max(rows, key=score)
    print(weights, best[1][0].job['model'], f'{score(best):.2%}')
```

</details>

## How to make an accuracy-first choice

1. **Write down the decision first.** Define the task mix from intended traffic, scarce but expensive errors, maximum acceptable quality loss, minimum coverage, memory limits and service deadlines. Choose the reference, prompt, format, sampling, retry policy and size of the final comparison on development data. Keep the final test independent by customer, document family, repository, speaker or scene. Select one primary outcome per use.
2. **Separate the comparisons.** For a server comparison, hold artifact hash, precision, tokenizer, template, preprocessing, input and output token budgets, placement and concurrency fixed. For an OS comparison, keep the physical host and server build as close as feasible and log differences. For a best-available setup, permit tuning under the same development budget, then freeze the entire stack. Label different quantizations or modalities as whole-system comparisons. Exclude unverifiable matches from causal claims.
3. **Count what went wrong.** Show planned, attempted, valid, answered, graded, accepted and on-time counts per configuration. Report setup failures, out-of-memory events, refusals, retries and censored requests separately. A failed service request costs an opportunity. A missing reference or untrusted grade blocks a conclusion. A later success must retain the earlier failure in the reliability history. Job counts across unrelated trials cannot estimate a deployment failure rate.
4. **Estimate quality on paired inputs.** Use the [existing protocol](METHODOLOGY.md#choose-a-configuration-when-accuracy-comes-first) and [paired ratio tool](../scripts/paired_quality.py) for shared-denominator accuracy or corpus error. Resample independent units together across systems. Recompute nonlinear metrics such as macro-F1 from the sampled predictions. Repetitions estimate variability within an item. Use pilot variability and the smallest meaningful difference to size the held-out study, then freeze the stopping rule. For multiple finalists, prespecify a primary comparison or adjust simultaneous intervals.
5. **Qualify before optimizing.** Require absolute quality and critical-slice floors. For higher scores, require the lower paired 95% bound on candidate minus reference to clear the negative allowed loss. For error rates require the upper bound to stay within the allowed increase. If a bound crosses a limit, mark the result inconclusive. Give priority to demonstrated material quality gains. Among acceptable alternatives within the quality margin, minimize p95 end-to-end latency for interactive work or maximize accepted units per minute for batch work.
6. **Confirm performance under load.** Alternate order in separate launches on AC power after thermal recovery. Begin at concurrency one, repeat at expected demand and report queue time, cold load, first useful output, completion, token counts, backpressure and peak host/GPU memory. Use independent session summaries and uncertainty intervals. With few requests, show the full range and misses. A median over six requests cannot establish a tail guarantee.

## In what order should we run the Raider?

| Priority | Trial | Exit condition |
|---|---|---|
| 1 | Native Windows. Reproduce the GPT-OSS fit comparison, then use the same artifact across Ollama and LM Studio for one real task in each supported modality. Include KoboldCpp where it can serve the identical artifact. | Recover the baseline on repeated launches, resolve unexplained failures, verify effective token counts and collect initial source-level variability. |
| 2 | WSL2. Replay the Windows control with the server inside the guest. Use the guest filesystem consistently. Record the Windows page file and guest memory limit alongside both memory traces. | Distinguish OS effects from a Windows server called by a WSL client, storage location, guest caps or host paging. |
| 3 | Native Ubuntu. Start with one measured control per supported server and the same locked inputs. Verify drivers, power and placement before extending the matrix. | Publish scored real jobs. The current synthetic router fixture alone supports no model recommendation. |
| 4 | Expand the controlled comparison to the ten workloads above, then replicate on a second hardware profile. | Publish candidate, reference, paired differences, uncertainty, failures, service budgets and a reproducible configuration per profile. Leave unsupported cells explicit. |

[Hardware inventory](HARDWARE.md) · [Controlled comparisons](results/index/recommended/README.md) · [Reproduction](REPRODUCE.md) · [Scoring rules](RESULTS.md#how-the-top-five-are-selected)

## What changes in the guide now?

The generated tables disclose eligible pairs sharing the best quality scores. Expand categorization or embedding models to see individual workloads and context limits. The combined comparison keeps the two label modes and three named retrieval suites stable. New suites can earn a separate table without silently displacing an existing comparison. One stated rule replaces a comparison: a suite whose [card](TEST_DATA.md#suite-cards) has the role `held-out` or `public` takes the table of its workload once five pairs are eligible on it (for categorization, in both label modes at once). Content jobs use the recorded output limit from campaign parameters when the model configuration omits it. The [nightly check](WORKFLOWS.md#nightly-experiment-rankings) verifies the archive even when a previous rankings PR merged after newer results.

The remaining work is to record a versioned decision for each use case, freeze a full comparison protocol before data collection and attach the qualifying evidence above. Until then the top five still use the latest eligible observation, the most widely covered comparison version (or a held-out or public suite with five eligible pairs) and exact score ordering. They can favor the best observed format variant, except in the five experiments whose [default lane](RESULTS.md#default-lane-and-exclusion-counts) is JSON output. They do not establish statistical equivalence, deployment reliability or a general winner.
