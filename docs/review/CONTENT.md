# Choosing models for tickets, summaries, images and speech

[Experiment review](../EXPERIMENT_REVIEW.md) · [Published rankings](../RANKINGS.md)

These four experiments have measured rankings only on `raider-windows` at revision `be26a3e`. Start there. (Since 2026-12-24 the [rankings](../RANKINGS.md) also hold tables of `raider-wsl` for all four.) Repeat each comparison separately on `raider-wsl` and native Ubuntu where the same artifacts and servers run. Record the OS of both client and inference process. A WSL client calling Windows Ollama measures that route.

The counts below use the [ranking selector](../../src/llm_eval/reporting/rankings.py). To reproduce the counts before the five-place cutoff, apply `cohorts` to each experiment's Windows jobs, intersect model IDs and servers across workloads, require consistent model keys and count distinct model key and server pairs. Count a pair as perfect if a single eligible variant scores 100% across its workloads.

Failed jobs disappear from these quality comparisons. The [categorization manifest](../results/index/recommended/raider-windows/categorization.json) records 72 failed jobs out of 206 and the [summarization manifest](../results/index/recommended/raider-windows/summarization.json) records 38 out of 91. These counts include reruns and different settings. Audit failures by configuration and stage before estimating reliability. Distinguish unsupported configurations, loading failures and request errors.

For each proposed pilot, freeze targets and choose settings on development data, then alternate server order on held-out inputs. Pin weights, quantization, context, power mode, server build and decoding. Compare cold starts separately from steady traffic. Keep timeouts, retries and memory failures in the cost of serving the queue. Resample paired independent sources for 95% intervals on differences. When the interval spans a meaningful gain and a loss, collect more sources before declaring a winner.

## Categorization

**Which server can route incoming service tickets without overwhelming the review queue?** Of 33 eligible pairs, 25 reached perfect macro-F1. The [top five](../RANKINGS.md#categorization) tie on both quality measures. The 0.1434 s for Gemma 4 26B JSON on Ollama averages two workload medians. It says little about a burst of simultaneous tickets.

The winning [single-label report](../results/categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-1/categorization-summary.json) contains eight decisions across six classes. Billing, scheduling, product support and unknown each appear once. One missed billing ticket would take billing recall from 100% to zero. The [multi-label report](../results/categorization/campaign-20261210T223520Z-7a97a0d7-categorization-categorization-2/categorization-summary.json) adds six decisions. The 42 timed requests across both reports include repetitions. The [scorer](../../src/llm_eval/experiments/categorization/metrics.py) takes the first measured answer for quality.

**Next comparison.** Replay the same anonymized ticket threads through both servers with the same Dr. Tulu 2 4B artifact, then compare the best configuration with the Gemma baseline. Split by conversation and customer. Sample a week of natural traffic plus a separately reported challenge set of rare labels, ambiguous refunds, login failures after payment and requests outside the [taxonomy](../../experiments/categorization/workloads/original-v1/suite.json). Have two agents resolve disagreements on required destinations before inference.

- Report single-destination accuracy and multi-destination exact match separately. Show macro-F1, support and critical-class recall alongside both. Keep abstentions, invalid and missing responses in planned denominators. A valid `unknown` is a routing decision. Abstention consumes human capacity.
- Require minimum critical-class recall and a review volume the team can staff. Among qualifying pairs, compare correct automatic routes per minute at the queue's p95 latency limit. Publish the traffic mix, counts and intervals so readers can change that limit.
- Render the [existing confusion counts](../../experiments/categorization/README.md#scores-and-denominators) as a row-normalized heatmap with counts and failure columns. For multi-label tasks show misses and extra labels per class. Link each cell to redacted case IDs.

## Summarization

**Which system produces meeting notes an editor can approve fastest?** [Laguna XS 2.1 on LM Studio](../results/summarization/campaign-20261210T235810Z-dd2a93c4-summarization-summarization-1/summarization-summary.json) passes two of four sources, with all four awaiting review. The [next four](../RANKINGS.md#summarization) pass one each. All five match 18 of 22 annotated facts. A single source separates first and second place.

A reproducible counterexample shows why that margin needs review. In the [meeting-actions fixture](../../experiments/summarization/workloads/original-v1.json), change “Mina will send” to “Mina will not send” and keep the citations. The [scorer](../../src/llm_eval/experiments/summarization/metrics.py) still passes the response with six of six facts and full citation coverage. This constructed check reverses an assignment while preserving the required phrases and known segment IDs.

**Next comparison.** Run Laguna and the Kimi runner-up on identical held-out meetings, then use the same Dr. Tulu JSON variant on both servers to isolate serving differences. Include revised deadlines, corrections to earlier decisions, similar names, amounts and long documents with evidence near the end. Pair edited transcripts with their speech-recognition versions. Split by meeting and report the gap between input versions. Freeze segmentation, prompt, output budget and truncation policy.

- Blind two reviewers to model and runtime. Mark each claim supported, contradicted or unverifiable against its cited span. Independently check required actions, owners, dates and amounts for omissions. Adjudicate disagreements and publish agreement and aggregate labels under the [output retention rules](../../experiments/summarization/README.md#output-and-scoring-contract).
- Count malformed, missing and timed-out summaries as unapproved. Keep pending reviews visible and withhold an editorial recommendation until adjudication is complete. Require critical-fact recall and contradiction limits set by editors. Rank qualifying systems by approved documents per staff-hour, including correction and fallback time. Show p95 generation latency by source length.
- Plot paired correction minutes per meeting for the two finalists. Label critical errors and link to a redacted claim-to-source comparison. Retain automated proxy scores as diagnostics.

## Visual analysis

**Can a service extract orders reliably, or track changes across frames?** These decisions need separate evidence. Twenty of 25 eligible pairs achieve perfect task accuracy. The [leading run](../results/visual-analysis/campaign-20261210T223648Z-ea0c8425-visualanalysis-visual-analysis-1/visual-analysis-summary.json) has ten measured requests for five tasks and 14 fields. The [suite](../../experiments/visual-analysis/workloads/original-v1.json) has four synthetic stills and one three-frame sequence. The [prompt](../../src/llm_eval/experiments/visual_analysis/workload.py) supplies frame times, so a correct elapsed time demonstrates arithmetic even if the motion was misread.

The two Ollama variants in the same report illustrate a choice between typical and tail latency. The unsuffixed variant finishes sooner at the median (151 vs 169 ms), while the JSON variant finishes sooner at p95 (262 vs 270 ms). With ten observations per variant this reversal warrants a larger replay before choosing either setting.

**Next comparison.** Match Gemma 4 26B across Ollama and LM Studio. Their [reported medians](../RANKINGS.md#visual-analysis) are 151 and 217 ms. Verify matching vision projector, image resolution, crop policy and frame order. Pin the response schema and test constrained generation separately. Log preprocessing, transfer, server time and peak device memory per resolution and frame count.

- Hold out receipt templates, chart layouts and recording sessions. Include glare, rotated scans, decimal totals and visually similar order IDs. Change one digit while preserving layout. Reverse motion with increasing timestamps and updated gold answers. Test a blank-image control for guesses from prompt wording.
- Require complete, correctly typed records for automatic import. The [field score](../../src/llm_eval/experiments/visual_analysis/metrics.py) can credit every expected value despite an extra key that breaks the contract. Separate invalid schema, wrong values and missing replies. Keep all in the task denominator. Report critical amount errors and reversal consistency separately from timestamp handling.
- Require the critical-field target and p95 upload-to-valid-result budget at expected concurrency. Compare usable records per minute for qualifying pairs. Show exact successes over attempts in a resolution-by-task heatmap, with paired thumbnails and expected versus returned values for cleared examples.

## Transcription

**Does the work queue need to keep pace with incoming audio?** The [nine-clip comparison](../results/index/recommended/raider-windows/transcription.md) changes interpretation immediately with that constraint. Real-time factor (RTF) divides processing seconds by audio seconds.

| Windows pipeline | Word errors / 227 | RTF | Decision under an illustrative batch limit of RTF ≤ 1 |
|---|---:|---:|---|
| Whisper large v3 FP16 | 10 | 1.054 | Lowest observed error rate, exceeds limit |
| Whisper large v3 Turbo FP16 | 12 | 0.6315 | Lowest error rate meeting limit |
| Granite Speech 5.0 2B Q8 on Ollama CLI | 13 | 0.0553 | One more error than Turbo, substantially faster |

Across [December 2](../results/transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/transcription-summary.json) and [December 3](../results/transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/transcription-summary.json), all five pipelines made zero errors on the 22-word address. The other 205 words come from [one audiobook speaker](../../experiments/transcription/README.md#test-data). Every word error separating the candidates comes from that speaker.

**Next comparison.** Replay identical, independently transcribed calls across the three pipelines above. Hold out speakers and sessions. Balance accents, channels, overlap, names, numbers and long pauses. Freeze resampling, language hints, chunk boundaries and normalization. Score silence separately as invented words per silent minute because the [suite](../../src/llm_eval/experiments/transcription/suite.py) requires nonempty references.

- Publish corpus word error rate alongside average per-speaker error, critical-entity substitutions and failed audio minutes. [Current scoring](../../experiments/transcription/README.md#metrics-and-report-interpretation) covers returned first transcripts. Require complete coverage for a quality comparison and show failed pipelines separately.
- Split wrapper launch and model load from sustained throughput. Retain end-to-end RTF for batch selection. For live captions require a streaming test of p95 time to stable words and backlog under continuous input.
- Extend the existing scatterplot with a labeled RTF = 1 line and speaker-level uncertainty intervals when enough speakers exist. Link each point to the runtime settings and category counts.
