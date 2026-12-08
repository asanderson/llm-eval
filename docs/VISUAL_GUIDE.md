# A visual guide to llm-eval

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

This snapshot covers the MSI Raider 18 HX AI through December 3, 2026 UTC. Columns are three OS configurations of the same physical laptop. Each count is a published job. Failed jobs are included in the preceding counts and shown separately. A dash means there was no published job for that cell.

<!-- coverage:start -->

| Experiment | Native Windows | WSL2 | Native Ubuntu |
|---|---|---|---|
| [Hardware fit](results/index/experiment/hardware-fit.md) | — | 11 model runs · 2 projections · 1 failed | — |
| [Model offloading](results/index/experiment/model-offloading.md) | 106 model runs · 6 failed | 54 model runs · 2 failed | — |
| [Decision models](results/index/experiment/decision-models.md) | 4 model runs | 22 model runs | 1 fixture |
| [Legal models](results/index/experiment/legal-models.md) | 1 score-only · 1 fixture · 2 model runs | 1 score-only · 1 fixture · 2 model runs | — |
| [Summarization](results/index/experiment/summarization.md) | 9 model runs · 2 failed | — | — |
| [Categorization](results/index/experiment/categorization.md) | 18 model runs · 4 failed | — | — |
| [Visual analysis](results/index/experiment/visual-analysis.md) | 6 model runs | — | — |
| [Transcription](results/index/experiment/transcription.md) | 5 model runs | — | — |

<!-- coverage:end -->

The native Ubuntu routing fixture checks the protocol. A measured run on that OS would fill a different evidence gap. A model run can use a small authored workload. For example, the offloading jobs in this snapshot used category smoke tests. Open a row to inspect the workload before drawing an accuracy conclusion. [Current, complete hardware inventory](results/README.md#what-ran-on-this-hardware)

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
| Code generation | Tasks that pass their hidden tests against output tokens per second, one point for each model and server, in one panel for each tier, with the placement verdict as the symbol. | Same frozen suite, graded jobs only, the tier from the locked weight bytes, and failed loads and invalid replies shown as such. The [tier diagram](../diagrams/code-generation-tiers.md) shows the five tiers, their lanes and the stages of a job. |

Use motion where sequence carries meaning. Keep comparison charts static so readers can inspect two values simultaneously. Use labels or symbols as well as color, supply a table or text equivalent, and link the underlying run. The dated examples and graphics can be regenerated from the repository root with the reporting extra installed and `python scripts/render_reader_visuals.py`.
