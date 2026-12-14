# Choosing a local model, its placement and its router

[Experiment review](../EXPERIMENT_REVIEW.md) · [Published rankings](../RANKINGS.md) · [Ranking rules](../../src/llm_eval/reporting/rankings.py)

Start with the workload on the target machine. Can a model answer at the required context while staying on the GPU? If it spills into RAM, does the extra quality justify the delay? If two models have complementary strengths, does routing between them improve the service? Each section uses published results at `be26a3e` and proposes a separate follow-up test. The example deadlines illustrate sensitivity and should be set from the intended application before collecting new data.

## Hardware fit

**Decision.** Choose a server for an interactive assistant that reads a long support thread and returns a ticket ID and a cited resolution. A short-prompt speed advantage matters only if the assistant can still find the right record near the context limit.

**Measured.** On [Raider Windows](../results/hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md), GPT-OSS-20B-MXFP4 ran nine tasks three times on each server. With a 4,096-token window, the two leaders saw only 79–103 input tokens. The [current order](../RANKINGS.md#hardware-fit) breaks their quality tie by median time. Counting correct answers delivered by a deadline changes the result.

| Server | Placement evidence | Checks passed | Median seconds | Correct by 1 s | Correct by 2 s |
|---|---|---:|---:|---:|---:|
| Ollama | Backend confirmed | 24/27 | 0.4244 | **21/27** | 21/27 |
| LM Studio | Telemetry consistent | 24/27 | 0.5113 | 15/27 | **24/27** |
| KoboldCpp | Backend confirmed | 15/27 | 0.5742 | 15/27 | 15/27 |

For the last two columns, group the [raw requests](../results/hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/raw/measurements.jsonl.gz) by job, keep the latest attempt and exclude warmups. Count `quality_pass` with `client_request_wall_s` at or below each deadline. All three Ollama `coding-json-read` responses took over 2.7 seconds. These are three repeats of one task. LM Studio leads at two seconds, but its sampled 9,628 MiB of headroom leaves actual placement unconfirmed. The current `in_vram` filter accepts both [evidence classes](../../experiments/hardware-fit/README.md#reading-a-fit-record).

**Next comparison.** Run the same locked artifact on Ollama and LM Studio on Windows, then repeat on WSL with matching settings. The published WSL cohort uses an 8,192-token window and different models, so it cannot isolate an OS effect. Hold template, KV precision, output budget, concurrency, power mode, device reserve and sampler interval fixed. Record engine builds, actual input counts and other GPU users.

1. Run the [boundary study](../../experiments/hardware-fit/README.md#context-boundary-study) with a fresh launch at each tier. Its 2,048, 4,096 and 8,000 input targets at an 8,192 ceiling use one ungraded probe each. Confirm the serving tokenizer reports each input within 64 tokens of its target.
2. Add graded trials at the same lengths with 128 tokens reserved for the response. Rotate the answer among the start, middle and end of unseen ticket histories. Include obsolete resolutions and absent IDs. Require the exact current ID and supporting line, or the expected abstention. Separate cold launches from warm requests.
3. For a confirmed GPU recommendation, require [backend evidence](../../src/llm_eval/experiments/hardware_fit/evidence.py), disclose host buffers, and verify the full reserve and nonnegative headroom across launches. Mark missing counts or placement as unverified. Separate loader errors from capacity failures. Count timeouts, truncations and wrong answers against all planned trials. Rank eligible systems by correct answers within deadline at the required tier.

**Proposed chart.** Plot observed input tokens against minimum headroom by server. Mark confirmed passes, telemetry-only points and the first failure stage. Annotate each tier with correct answers on time. A passing final point gives a lower bound on usable context.

## Model offloading

**Decision.** Can an oversized model extract records and draft a complete report on a laptop without paging or long stalls?

**Measured.** On [Windows](../results/model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/README.md), Inkling2 Mini 26B passed 27/27 on both Ollama and LM Studio. [Overall medians](../RANKINGS.md#model-offloading) favor Ollama, 10.67 versus 12.33 seconds. For reasoning alone, both passed 9/9 and LM Studio was faster, 12.48 versus 18.14 seconds. KoboldCpp completed the run but passed 0/9 coding checks with a 319.9-second coding median. A workload mix can reverse the preferred server or hide an unusable category.

On WSL, [Kimi Linear 48B on Ollama](../results/model-offloading/campaign-20261117T043857Z-d2cbbd81-offload-model-offloading-1/README.md) passed 24/27 at a 0.1362-second median. In the [raw measurements](../results/model-offloading/campaign-20261117T043857Z-d2cbbd81-offload-model-offloading-1/raw/measurements.jsonl.gz), 18/27 measured requests for job ending `1ae17d24547e` used just two completion tokens. A report writer needs evidence of sustained visible output.

**Next comparison.** Start with the [matched llama.cpp pair](../../experiments/model-offloading/matched/README.md) on native Ubuntu. Change only 20 versus 32 GPU layers for Llama 3.3 70B Q4_K_M. Fix 16 CPU threads, 16,384 context, 1,024 output cap, 22 GiB VRAM budget, 46 GiB CPU-weight budget, template and cache policy. Alternate run order across cold starts and repeat warmed workloads for 30 minutes. Then hold the observed split fixed on the same laptop across OS boots. Pair WSL guest swap with synchronized Windows host paging counters. Its 52 GiB guest cap includes runtime allocations.

- Keep the [existing probes](../../src/llm_eval/experiments/model_offloading/performance.py) as performance diagnostics. The 256-token sustained target can include hidden reasoning. Add a graded variant with unseen 4K and 8K ledgers, distractors, exact seal retrieval and a structured multi-record report. Check every required field and reject invented rows. Run the [pinned reasoning and math pair](../../experiments/model-offloading/matched/README.md#pinned-upstream-quality-pair) separately. Use the [quality comparison](../../src/llm_eval/experiments/model_offloading/quality.py) to require complete grades on the same eligible items and matching scorer hashes.
- Require logged placement per launch and evidence of no paging for a no-paging claim. Publish misses, missing counters, allocation failures and early stops. Keep them out of confirmed placement claims. Report first visible text, p95 completion, peak host memory and thermal drift. Among configurations meeting a predeclared quality floor in every required category, rank complete correct reports per elapsed minute including retries and failures. Compare the winner with a smaller resident model on the same reports.

**Proposed chart.** Plot report accuracy against correct reports per minute, one panel per OS. Label observed layer counts and flag paging or unknown placement. Link each point to the paired measurements and grading coverage.

## Decision models

**Decision.** Should a local assistant route each request to a specialist, ask for clarification or use one fixed generator?

**Measured.** All 14 Ollama cases in the [Windows report](../results/decision-models/campaign-20261205T121606Z-1ada7b86-routing-decision-models-1/README.md) scored 100% on [one Python and one algebra prompt](../../experiments/decision-models/workloads/decisions.json). The [ranking](../RANKINGS.md#decision-models) uses six requests. The [classification report](../../src/llm_eval/experiments/decision_models/metrics.py) uses the first measured choice per task. D1 Omni led D1 on Windows, 15.02 versus 18.02 ms. On [WSL](../results/decision-models/campaign-20261124T224634Z-f70bba1c-routing-decision-models-1/README.md), D1 led, 11.90 versus 13.05 ms. Ubuntu has fixtures only. A single generator reload could erase either advantage. Neither comparison tests the final answer.

**Next comparison.** Run D1 and D1 Omni on each measured OS with identical eligible generators, revisions, budgets and request order. Use the [family pilot](../../experiments/decision-models/workloads/family-split.json) to tune thresholds, keyword rules and the fixed baseline on eight development items. Freeze these choices before testing 24 items in 12 separate families. Include all four categories, especially missing data and ambiguous instructions. Expand with unseen multi-turn cases where code and arithmetic overlap before claiming broad coverage.

1. Follow the [paired protocol](../../experiments/decision-models/README.md#held-out-classification-and-downstream-routing). Freeze first measured answers from each fixed generator. Replay both routers and a keyword baseline. Validate the full panel live under warm and alternating-model traffic, including abstentions and fallbacks.
2. Keep router macro-F1, per-class recall, probability coverage and Brier score separate from graded answers. [Replay regret](../../src/llm_eval/experiments/decision_models/evaluation.py) excludes router overhead. Time live requests through reloads, retries and fallback. Count unresolved requests and timeouts as failures. Show missing grades and costs alongside common-task comparisons.
3. Extend the [paired comparison](../../src/llm_eval/experiments/decision_models/protocol.py) with one outcome per planned test item. Score one for a correct final response within the time and cost budgets and zero for a failure or missed budget. Withhold a recommendation if grades or required costs are unknown. Prefer routing only if the 95% paired bootstrap interval for the gain over the frozen fixed baseline lies above zero and p95 latency stays within its limit. Resample entire families to keep paraphrases together.

**Proposed chart.** Plot accepted-choice accuracy against coverage as the threshold changes on development data. Mark the frozen operating point and show held-out final-answer gains and latency differences beside it with paired intervals.
