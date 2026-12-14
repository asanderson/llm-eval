# Documentation review and reader tests

A reader choosing a setup needs to answer three questions quickly. Has anyone measured my workload on this host? Which model and server met my constraints? Can I inspect the exact run? Keep the first two answers close together and give every claim a short path back to the third.

This review uses revision `be26a3e` as a fixed baseline. The shorter [project overview](../README.md), [hardware and workload map](../README.md#measured-results) and links into the evidence are the first proposed changes. Other recommendations describe follow-up work. Counts describe the baseline, even when linked pages have since changed.

## What the archive tells us

I inventoried all 621 tracked Markdown files (9,703,890 bytes) using `git ls-tree -r` and the Markdown files from `git archive be26a3e`. I reviewed headings and navigation across the corpus, read the guides and reporting code, and sampled generated pages across families, including failed runs, task scores and legal reports with redacted inputs. This was a documentation review. I did not independently verify every measurement, test external URLs or run a reader study.

| Markdown family | Files | Reader purpose |
|---|---:|---|
| Root and contribution guides, example READMEs, diagram sources | 14 | Enter the project, choose a path or copy a template |
| Guides in `docs/`, candidate reviews, experiment documents | 45 | Understand methods, setup, data and limitations |
| Results landing page and executive summary redirect | 2 | Interpret the findings |
| Generated indexes | 184 | Browse 126 model, 20 date, 9 experiment, 9 harness, 3 hardware and 1 origin pages, 15 setup evidence pages and the index home |
| Published report READMEs | 359 | Inspect a specific run and its artifacts |
| Historical plans and specs, archived report copies | 17 | Recover design context or earlier outputs |

For a link check, I removed fenced examples and HTML comments, extracted inline Markdown link and image targets, stripped queries and fragments, decoded paths and resolved them relative to each file. Of 43,022 local references, 37 unresolved matches were confined to four historical plans. This check omits reference-style links, HTML navigation and rendered anchor validation.

A breadth-first walk from the root through inline Markdown file links reached **419 other pages directly** and 183 more through intermediate pages. Of the 19 outside that graph, six were historical plans or specs, five were archived copies, one was a redirect and four were diagram sources. The revised guides now link the [embedding license](../experiments/embedding-models/workloads/LICENSE.md) and [summarization license](../experiments/summarization/workloads/LICENSE.md) from [test data](TEST_DATA.md). A further improvement would be to link the [packet rebuild instructions](../experiments/legal-models/workloads/original-packets/README.md) from the [legal guide](../experiments/legal-models/README.md).

## Change the path through the evidence

**First priority — help readers select an environment.** The root's generated recommendations occupied 264,395 of 276,393 bytes (95.7%). “Start here” began at source line 1,050. Collapsing detail helps on screen but leaves hundreds of links in search, source views and diffs. The [results overview](results/README.md) occupied another 882,085 bytes and the [full index](results/index/README.md) 480,623. Reserve complete job tables for the index. Keep the results overview focused on findings, limits and dated campaign notes. Preserve existing inbound anchors when moving sections.

The [hardware guide](HARDWARE.md) listed three measured Windows experiments while the [setup evidence](results/index/recommended/README.md) contained nine Windows experiment pages. Derive coverage from published jobs, preserving the distinction between fixture, projection, failed run and eligible measurement. The [visual guide](VISUAL_GUIDE.md) previously froze coverage at eight experiments on December 3, 2026. The revised guide links to current coverage and preserves the dated vision example. Its six Windows vision runs and the archive's 48 published Windows vision jobs answer different questions.

**Second priority — make a recommendation traceable.** The [rankings](RANKINGS.md) showed 58 rows with 73 source links. The [renderer](../src/llm_eval/reporting/rankings.py) puts job IDs in hover titles. A row with two identical score links is ambiguous on touchscreens. Display the workload and a short job suffix in each link, retain the full ID in selectable text on the evidence page and link to the exact report. Put a short explanation of eligibility and excluded runs beside each table. Keep “most recent” and “highest ranked” visibly distinct on [setup pages](results/index/recommended/raider-windows/categorization.md).

Use a consistent reading order on all ten experiment pages. Open with the decision, unit of evaluation, one failure example and the limits of the current data. Offer separate paths to rankings, [scoring rules](RESULTS.md#how-the-top-five-are-selected), [workloads](TEST_DATA.md) and a runnable example. End with the full protocol. Use the checklist in [adding an experiment](NEW_EXPERIMENT.md).

## What to show at each level

The [visual guide's chart plan](VISUAL_GUIDE.md#which-result-graphic-should-come-next) already covers all ten experiments. At baseline only three graphics lived in the generated [summary directory](../diagrams/results/summary), two fit plots and a speech comparison. Use those as patterns. Keep detailed comparisons on the corresponding evidence page, one panel per compatible workload and environment. Apply the [methodology controls](METHODOLOGY.md) before drawing comparisons. Start with the speech and fit views where exact values are already available.

| Reader question | Proposed view and stopping rule |
|---|---|
| Will it fit and respond? | For [hardware fit](results/index/recommended/raider-wsl/hardware-fit.md), plot observed prompt length against free GPU memory with distinct symbols for confirmed and inferred placement. List load failures separately. For [offloading](../experiments/model-offloading/matched/README.md), connect only measured pairs with the same artifact, inputs and controls. |
| Can I finish within my deadline? | On [Windows speech](results/index/recommended/raider-windows/transcription.md), label the real-time boundary at 1. Whisper large v3 made 10 errors in 227 words at 1.054 times audio duration. Turbo made 12 at 0.632. Turbo finished faster with two extra errors on these nine clips. [Eight clips share a speaker](TEST_DATA.md), so retest on fresh voices. |
| Where did answers fail? | Reuse the vision task matrix for exact, malformed, wrong and missing responses. Show single-label categorization as confusion counts with invalid responses, multi-label as per-label precision and recall. For summaries show facts missed per document alongside unsupported claims when reviewed. Label unreviewed claims explicitly. |
| Does an extra stage help? | Compare routing and a fixed generator on the same downstream tasks, with load and routing time separated. For legal work, show matter counts entering retrieval, generation and human review. Keep rescoring and fixture runs separate. Stop at the last observed stage. |
| Can I sustain the workload? | For [retrieval](results/index/recommended/raider-windows/embedding-models.md), plot nDCG@10 against query latency and show indexing throughput separately. Split by suite. For [code](../experiments/code-generation/README.md), separate tiers and show tested tasks passing against time to a graded result. Until qualifying runs exist, show the [tier diagram](../diagrams/code-generation-tiers.md) and explicit evidence gap. |

## Improve the supporting guides next

| Area | Problem and proposed change |
|---|---|
| Setup and recovery | The [Windows](WINDOWS_RAIDER_WALKTHROUGH.md), [WSL2](WSL_RAIDER_WALKTHROUGH.md) and [Ubuntu](UBUNTU_RAIDER_WALKTHROUGH.md) guides span 523–689 lines each. Use the shared checkpoint table in [Run an experiment](RUN_AN_EXPERIMENT.md) with shell, host, expected file and recovery link per stage. Send readers to [readiness](READINESS.md) for the preflight check and [interactive workflows](WORKFLOWS.md) for installation options. Keep shell-specific commands in the walkthroughs. Point [example templates](../configs/examples/) to the relevant checkpoint. |
| Architecture and trust | Annotate the [campaign diagram](../diagrams/campaign-architecture.md) with the host reservation, local or SSH worker, private output and public bundle boundary. Link each transition to [recovery](CAMPAIGNS.md), [privacy review](SECURITY.md) or [publication](RESULTS.md). Show the manual legal review branch explicitly. Pair rendered workflow images with links to their [editable sources](../diagrams/). |
| Model selection | [Discovery](MODEL_DISCOVERY.md), [candidate reviews](MODEL_CANDIDATES.md), the [catalog](MODELS.md) and [platform compatibility](PLATFORMS.md) answer different questions. Use [qualification](CANDIDATE_QUALIFICATION.md) to distinguish a proposed or compatible configuration from a measured or ranked one. Give each status a date and an evidence link. Keep upstream [LiveBench](LIVEBENCH.md) scores in their own column. |
| Contributor and historical material | Link [contribution steps](../CONTRIBUTING.md) to [hardware participation](HARDWARE_PARTICIPATION.md) and [reproduction](REPRODUCE.md) at the point of submission. Follow [validation history](VALIDATION.md) by marking old plans with revision and current implementation links. Keep archived bundle copies outside the measured index. |

## Keep the pages reliable

- Change [index generation](../src/llm_eval/reporting/index.py) and [setup evidence generation](../src/llm_eval/reporting/recommend.py) at the source. The index directory is rebuilt. Preserve [verified bundles](../src/llm_eval/reporting/integrity.py) and generate navigation around them. Keep the [dated illustration script](../scripts/render_reader_visuals.py) independent of current counts.
- Extend [index tests](../tests/test_results_index.py) and [ranking tests](../tests/test_rankings.py) with empty profiles, failed jobs, two workloads sharing a score and fixture-only profiles. Regenerate twice in a disposable checkout and compare outputs. Verify relative links and anchors in changed pages. Check rankings against the same revision when the [nightly refresh](../.github/workflows/experiment-rankings.yml) proposes its update.
- Give every chart a takeaway, units, direction of improvement, independent sample count, date and source table. Use direct labels and shapes as well as color. Test narrow screens, grayscale and keyboard access. Provide text equivalents for Mermaid and images, use relative links and keep animation optional like the vision storyboard.

## Reader acceptance tests

Ask a new reader to start at the project overview without using search. Record clicks, wrong turns and unsupported conclusions. Aim for two links to reach the relevant evidence overview and one more to inspect a report.

1. Find native Ubuntu routing and explain why the fixture cannot establish a model winner.
2. Pick the faster of the two Whisper variants above and recover the error difference from the table with images disabled.
3. Identify the WSL2 Inkling fit job on LM Studio. Distinguish its 8,192-token context setting from the observed 27–56 prompt tokens. Find the [inspection commands](REPRODUCE.md) without downloading weights.
4. Locate the legal publication instructions and explain what remains private before preparing a contribution.

Repeat these tasks after navigation changes. Treat a confident conclusion from the wrong environment or a fixture as a failed test even if the reader reached a page quickly.
