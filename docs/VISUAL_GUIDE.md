# A visual guide to llm-eval

[Hardware coverage](#where-do-we-have-hardware-evidence) · [Response deadlines](#how-long-can-the-user-wait) · [Retrieval workloads](#what-should-a-search-team-compare) · [Answer format](#why-do-answer-format-and-accuracy-get-separate-scores)

Start with the question you want to answer. A fixture helps you learn the software. Choosing a deployment requires scored answers on the target hardware. [Experiment guides](../README.md#experiments) · [All models and harnesses by hardware](results/README.md#what-ran-on-this-hardware)

## Which setup path should I take?

![Two paths. A fixture leads to checking a report. A deployment study compares answers on the same items, records failed criteria, collects more evidence for inconclusive results, and compares speed for qualifying setups.](../diagrams/reader-guide/choose-a-path.png)

- **Try the workflow.** [Plan and run the routing fixture](../CONTRIBUTING.md#try-the-reporting-workflow). Inspect its report and manifest. The [campaign architecture](../diagrams/campaign-architecture.md) explains how a case becomes a job.
- **Choose a local setup.** [Check the host](READINESS.md), bind the actual weights and local inputs, and run the same held-out tasks on each configuration. Apply the [quality and coverage criteria](METHODOLOGY.md#choose-a-configuration-when-accuracy-comes-first) before comparing latency or throughput. [How to reproduce a run](REPRODUCE.md)

<details><summary>Where should I run setup and execution?</summary>

| Where | Action | What you get |
|---|---|---|
| Development checkout | Plan a campaign and inspect its cases, runtime, hardware IDs and input bindings. | The list of jobs and their prerequisites. |
| Target Windows, WSL2 or Linux environment | Check readiness, provide pinned assets, run the campaign and retain the printed campaign directory. | A recorded attempt on the intended hardware. After interruption, inspect status and resume the same directory. |
| Report checkout | Inspect the job status, unique graded tasks, score and timing. Verify hashes before sharing the bundle. | A traceable result that another operator can inspect and reproduce. |

[Campaign execution and recovery](CAMPAIGNS.md#run-and-recover) · [Readiness scripts by OS](READINESS.md)

</details>

## Where do we have hardware evidence?

[Open the current experiment and hardware table](../README.md#measured-results). Read across a row to see which operating systems have published runs. Select a cell to see model, server, settings and failures. Select the experiment name to open the top five. The [full inventory](results/README.md#what-ran-on-this-hardware) includes every job.

A fixture verifies software. A projection estimates capacity. A successful job completes a run. To choose a setup, check the workload, the score denominator and whether the evidence meets your requirements. These two worked examples use fixed historical reports so the calculations can be reproduced even as the rankings change.

## How long can the user wait?

![GPT-OSS on Windows. Ollama leads at one second, LM Studio at two. Both eventually deliver 24 correct responses in 27 attempts.](../diagrams/reader-guide/correct-by-deadline.png)

With a one-second deadline, Ollama delivers six more correct replies than LM Studio. At two seconds LM Studio leads by three. Both pass the same number of checks overall. The example gives late and incorrect replies zero credit. It uses client wall time on the latest attempt, excluding warmups.

<!-- deadline:start -->

| Server | Within 1 s | Within 2 s | Any time |
|---|---:|---:|---:|
| Ollama | 21/27 | 21/27 | 24/27 |
| LM Studio | 15/27 | 24/27 | 24/27 |
| KoboldCpp | 15/27 | 15/27 | 15/27 |

[Report](results/hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md) · [Raw requests](results/hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/raw/measurements.jsonl.gz)

<!-- deadline:end -->

These thresholds illustrate a service requirement. Choose yours before the experiment. Nine prompts repeated three times provide limited evidence about new inputs. Check [how placement was verified](../experiments/hardware-fit/README.md#reading-a-fit-record) before assuming the whole workload stayed on GPU.

## What should a search team compare?

![Four Windows retrieval configurations. BGE-M3 leads on the original collection, Voyage on legal, EmbeddingGemma on SciFact and Nemotron on the three-suite mean.](../diagrams/reader-guide/retrieval-by-collection.png)

A search team retrieving scientific evidence would start with EmbeddingGemma 2. A team searching the legal collection would start with Voyage 4 Nano. The equally weighted average favors a fourth configuration. Read **down a column** to compare systems on the same queries. nDCG@10 rewards placing the most relevant results near the top.

<!-- retrieval:start -->

| Model and server | Original | Legal | SciFact | Equal mean |
|---|---:|---:|---:|---:|
| bge-m3 · LM Studio | **[97.98%](results/embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/README.md "Job embed-embedding-models-1-2a1759ed347e")** | [63.13%](results/embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/README.md "Job embed-embedding-models-1-2fd2043ae213") | [64.35%](results/embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/README.md "Job embed-embedding-models-1-a7cb812899e5") | 75.15% |
| voyage-4-nano · Ollama | [97.17%](results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md "Job embed-embedding-models-1-5db683d638e1") | **[72.12%](results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md "Job embed-embedding-models-1-60eec540309f")** | [74.97%](results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md "Job embed-embedding-models-1-906d42008477") | 81.42% |
| embeddinggemma-2 · Ollama | [97.76%](results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md "Job embed-embedding-models-1-0c9069efb513") | [62.14%](results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md "Job embed-embedding-models-1-966ee337afb6") | **[86.60%](results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md "Job embed-embedding-models-1-e44f8a0eb004")** | 82.17% |
| llama-nemotron-embed-1b-v2 · Ollama | [97.94%](results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md "Job embed-embedding-models-1-a92e620e7775") | [71.06%](results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md "Job embed-embedding-models-1-c143880b6771") | [77.63%](results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md "Job embed-embedding-models-1-190db6647eaf") | **82.21%** |

<!-- retrieval:end -->

Each percentage in a collection column opens its source report. The four rows show the first pair for each column after the [quality and timing tie breaks](RESULTS.md#how-the-top-five-are-selected). All 21 compared pairs completed all three collections. Several servers tie on quality. Validate on held-out queries and check [query latency, recall and indexing speed](../experiments/embedding-models/README.md#scores-and-denominators) before selecting a server.

## Why do answer format and accuracy get separate scores?

![Per-task outcomes for six Windows Ollama model configurations. Gemma 3 12B had five invalidly formatted responses in default mode and five exact responses in JSON mode. The text table below gives every outcome.](../diagrams/reader-guide/visual-task-results.png)

Each cell is one distinct authored task from the Windows vision pilot through December 3. **Exact** means every required field had the right type and value. **Wrong value** means the response followed the format and at least one value was wrong. **Invalid format** means the response failed the output contract. **Default** means the caller did not explicitly request Ollama JSON mode. The task still asked for structured output.

<details><summary>Exact values and source report for every visual job</summary>

<!-- visual-results:start -->

| Model / mode | Count | Position | Chart | Read text | Sequence | Source job |
|---|---|---|---|---|---|---|
| gemma3:12b / Default | Invalid format | Invalid format | Invalid format | Invalid format | Invalid format | [`6ae833efba7f`](results/visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/README.md) |
| gemma3:12b / JSON | Exact | Exact | Exact | Exact | Exact | [`2ab761c79ff7`](results/visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/README.md) |
| gemma4:31b / Default | Exact | Exact | Exact | Exact | Exact | [`ee57b8111787`](results/visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/README.md) |
| granite3.2-vision:2b / Default | Exact | Wrong value | Exact | Invalid format | Wrong value | [`bd0ad458daec`](results/visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/README.md) |
| muse-glimmer:30b / Default | Exact | Exact | Exact | Exact | Exact | [`08b7edcefd94`](results/visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/README.md) |
| nemotron3:33b / Default | Exact | Exact | Exact | Exact | Exact | [`bc8cee0da84b`](results/visual-analysis/campaign-20261203T035704Z-e2784aeb-visualanalysis-visual-analysis-1/README.md) |

<!-- visual-results:end -->

</details>

Gemma 3 12B returned zero exact responses in its default-mode run and five in its JSON-mode run. Both used the same declared model revision. These were separate runs on five simple tasks. This is evidence for testing the format setting on fresh scenes. A claim about visual perception needs independent scenes and a separate semantic grade. [Vision scoring protocol](../experiments/visual-analysis/README.md)

## What does an ordered-frame task actually give the model?

![Three original frames at 0, 1,000 and 2,000 ms show a red circle moving from left to right across a vertical line.](../diagrams/reader-guide/sequence-a.png)

[Play the three-frame example once (GIF)](../diagrams/reader-guide/sequence-a.gif?raw=true) · [Original frames, timestamps and expected answer](../experiments/visual-analysis/workloads/original-v1.json)

The model receives three images in order and their timestamps. The position and direction answers depend on image content. The 2,000 ms answer follows from the supplied timestamps. The animation preserves the original samples at one-second intervals and holds the final frame for one second. The storyboard above contains the same information without motion.

## Which result graphic should come next?

| Experiment | Recommended display | Evidence needed to interpret it |
|---|---|---|
| Hardware fit | Observed input tokens versus peak GPU memory, with the reserve marked. Use distinct symbols for backend-confirmed placement and inferred fit. | Exact artifact, observed context and placement, separate failed or missing points. The [current fit page](results/index/recommended/raider-wsl/hardware-fit.md) already charts short-prompt headroom. |
| Model offloading | Paired differences in quality and end-to-end latency for two layer splits, with a common baseline. | Same GGUF, workload, scorer, context and power settings. Start with the [matched study](../experiments/model-offloading/matched/README.md). |
| Decision models | Paired final-answer accuracy for the router and best fixed local generator. Add routing, loading and generation time below. | Live downstream answers on the same held-out families. Label replay estimates and oracle ceilings separately. |
| Legal models | A horizontal count by review stage, from eligible matters to blinded review and adjudicated disposition. | Per-stage matter denominators, including zero reviewed. Show retrieval and rescoring separately. Use the existing [legal workflow](LEGAL_MODELS_WALKTHROUGH.md) for architecture. |
| Summarization | Critical facts covered and unsupported material claims by document. Expand into a source-by-claim grid when human ratings exist. | Separate automatic proxies and human judgments. Put the number of documents beside every result. |
| Categorization | A single-label confusion matrix with counts, label support and an abstain/invalid column. For multi-label runs, show per-label precision and recall instead. | Same taxonomy and disjoint source documents. Include rare and absent labels and a denominator for each rate. |
| Visual analysis | The task-level matrix above. Add scene-level intervals once there are independent scenes per category. | Exactness, format validity and failed requests on the same task set. |
| Transcription | Word-error rate versus real-time factor, with the real-time boundary at 1 and exact counts beside the plot. | Same audio, references and normalization, full coverage, and independent speakers for uncertainty. [Windows speech evidence](results/index/recommended/raider-windows/transcription.md) |
| Embedding models | nDCG@10 versus passages indexed per second, one point for each model and server, with the published score of the same model marked. | Same frozen suite, prefixes as each model card gives them, inputs cut, and queries scored out of queries planned. |
| Financial analysis | Accuracy for each answer type (number, yes or no, text, unanswerable), one bar group for each model, with invalid, failed and missing questions stacked beside it. | Same frozen suite, prompt and output cap, the stated number tolerance, and questions scored out of questions planned. |
| Entity recognition | Precision versus recall, one point for each model, with micro-F1 contours and the text-only F1 beside each point. | Same frozen suite and type descriptions, support for each type, unsupported and undeclared-type mentions, and texts scored out of texts planned. |
| Code generation | Tasks that pass their hidden tests against output tokens per second, one point for each model and server, in one panel for each tier, with the placement verdict as the symbol. | Same frozen suite, graded jobs only, the tier from the locked weight bytes, and failed loads and invalid replies shown as such. The [tier diagram](../diagrams/code-generation-tiers.md) shows the five tiers, their lanes and the stages of a job. |
| Tool use | Four views of one round: tasks passed against median seconds of a trial (one point for each model and server), pass^k against k, first failures by reason code, and retention at each stress level. | Same frozen suite, qualified lanes only, the tier and placement verdict, and tasks scored out of tasks planned. A fixture run is not a result. |

Use motion where sequence carries meaning. Keep comparison charts static so readers can inspect two values simultaneously. Use labels or symbols as well as color, supply a table or text equivalent, and link the underlying run. The dated examples and graphics can be regenerated from the repository root with the reporting extra installed and `python scripts/render_reader_visuals.py`.
