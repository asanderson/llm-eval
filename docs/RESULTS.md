# Experiment reports and results pull requests

At the conclusion of an experiment run, the coordinator generates one report covering all its selected cases and hardware configurations. Failed/cancelled runs produce incomplete reports. A phase waiting for an OS or disconnected worker remains unfinished. Finalization runs when safe for local measurement isolation; remote experiments can finish/report while other remote workers continue.

```bash
python scripts/report_experiment.py --experiment-dir results/campaign-ID/experiments/RUN_ID
python scripts/report_experiment.py --experiment-dir results/campaign-ID/experiments/RUN_ID --publish-pr
llm-eval publish-results --input results/campaign-ID/experiments/RUN_ID/report --dry-run
llm-eval publish-results --input results/campaign-ID/experiments/RUN_ID/report
```

Install the `reporting` extra for PNG chart rendering. Legacy `llm-eval report --input DIR` still reads v1 measurement directories. Campaign reports use a separate versioned envelope; historical results are not rewritten.

First-time contributors can prepare a local results branch, review it, and open a pull request from a personal fork. See [Contributing a measurement or reporting a failure](../CONTRIBUTING.md).

## Outputs

The local `report/bundle/` mirrors the eventual repository layout:

| Destination | Contents |
|---|---|
| `docs/results/EXPERIMENT/PUBLICATION/README.md` | Status, hardware/platform coverage, metrics, chart and reproduction guidance |
| `raw/measurements.jsonl.gz` | Per-request records, telemetry, grades, configuration/provenance and attempt outcomes |
| `summary.json`, `summary.csv` | Job/category cohorts, counts, missing/error coverage, latency percentiles, decision accuracy/F1/confusion and other applicable metrics |
| `benchmark-summary.json`, `benchmark-summary.csv` | Upstream benchmark score tables with their original job/source cohorts; empty when no upstream tables exist |
| `manifest.json`, `resolved-config.json` | Input/provenance hashes, export inventory, filtering, checksums and reproducibility settings |
| `diagrams/results/EXPERIMENT/PUBLICATION/latency.png` | Chart embedded directly in the report |

Each report lists its configuration coverage and measurements **by harness and model** (the serving platform and the model it serves or routes with); the opaque job ID is kept as the last column.

## Denominators in a report

The measurements table of a report has two kinds of count. **Tasks** and **Quality passes by task** count each task once, by its first measured request: with one seed at temperature 0 the further repetitions repeat one answer. **Requests**, **Errors or missing** and the times count every measured request, since each is a timing sample. A row whose requests name no task shows `unavailable` for the task columns. `summary.json` and `summary.csv` keep their request counts (`quality_check_n`, `quality_pass_rate`), and the experiment's own summary holds the task counts. A [variability lane](METHODOLOGY.md#repetitions-and-the-variability-lane) is the only place where the repetitions of a task are trials that can differ.

## Navigating published results

The [results overview](results/README.md) links findings to the measured workload, hardware, execution class and supporting jobs. The [setup evidence](results/index/recommended/README.md) pages distinguish direct comparisons within a matched protocol from evidence that can only support a single observation. Hardware-fit estimates, measured service timings, synthetic checks and legal cohorts each have their own interpretation. See the [reproduction guide](REPRODUCE.md) to inspect a bundle and check its recorded inputs.

Run `llm-eval index-results` to regenerate `docs/results/index/`, including hardware, experiment, harness, model and date pages, the setup evidence and comparison manifests. The command also updates summary charts under `diagrams/results/summary/`, the three generated blocks of the results README, and the findings block of the repository README. The publisher stages these changes with the bundle. The results README lists every published job by hardware configuration and experiment. A model and harness can appear more than once when the archive contains reruns. The status, evidence type, publication date and job ID identify each observation.

Every index table has a Precision column. It shows the `quantization` that a job recorded, which is the operator's declaration; jobs of experiments that record none show a dash. The setup evidence files (`index/recommended/HARDWARE/EXPERIMENT.json`) carry it as `precision`. For a job that loaded a file of a declared [precision ladder](METHODOLOGY.md#precision-ladders) they also carry `ladder`: the ladder, the rung and whether it is the reference rung.

## How the top five are selected

The [top five by experiment and environment](RANKINGS.md) are starting points for a replication on your hardware. The tables compare complete setups. A change in model, quantization, prompt format, sampling or server version can change the outcome. Use the [matched comparisons](results/index/recommended/README.md) to check which factors were held fixed and the [accuracy-first protocol](METHODOLOGY.md) before choosing a deployment.

1. **Separate the machines and operating systems.** Within each experiment, use the published hardware configuration and OS. A new profile gets its own section. Fixtures, projections, replay, failed jobs, unscored jobs, stand-alone rescoring and the sampled trials of a [variability lane](METHODOLOGY.md#repetitions-and-the-variability-lane) cannot earn a place. All measured requests must have completed. Warmups do not count.
2. **Compare like workloads.** Match the mode, suite hashes, task and repetition schedule, and recorded context and output limits. Where versions differ, use the version with the most distinct eligible model/server pairs. The smallest comparison digest breaks a tie. This keeps a one-off short run from displacing the main comparison. The individual reports keep the complete settings.
3. **Use the latest eligible run** for each published model ID and server on each workload. Break a publication-time tie by the last report path and job ID in lexical order. For categorization require both single-label and multi-label tasks. For retrieval require `embedding-original-v1`, `legal-summarization-test` and `scifact-test`. Show each workload and comparison version separately in the expandable tables, including new suites. Publish a combined ranking only when the most widely covered versions of the required workloads have matching recorded context and output limits. Average their scores and median request times with equal weight per workload. The linked scores are in workload order. An incomplete comparison earns no combined rank.
4. **Sort by task quality first.** Use the unrounded metrics in column order, then lower median wall time per measured request. Missing times sort last on a quality tie. Model ID and server name settle exact ties. Keep the highest ranked variant of a model on each server, using the model SHA-256 when available, otherwise the configured model ID or published ID. Thus plain and JSON responses from the same weights cannot take two places. The same model can appear on different servers. A job that loaded a rung of a [precision ladder](METHODOLOGY.md#precision-ladders) other than its reference rung earns no place: the rungs are one model, and `python scripts/precision_ladder.py` compares them. `python -m llm_eval rank-results --ladder-rungs` prints this guide with those rungs included and leaves the page as it is.
5. **Show up to five pairs.** The best-quality count uses all distinct eligible pairs after variant selection. It counts exact matches to the first pair on every unrounded quality metric before timing. A large tie can signal a test that is too easy. See the [experiment review](EXPERIMENT_REVIEW.md) for follow-up studies. Each report link identifies its job in the link title. Use the full run history for failed attempts, older versions, and other workloads. A small score or timing difference on these pilots need not persist on new inputs.

| Experiment | How to read the quality columns |
|---|---|
| Categorization | Macro-F1, then exact accuracy across labels or label sets. |
| Code generation | Hidden tests passed per planned task, then static pass rate. Compare generation jobs with a grade status for every task within each size tier and placement verdict. A status can include `not_run`. Check [execution coverage](review/SPECIALIZED.md#code-generation) before interpreting a grade. |
| Decision models | Correct SystemOne router decisions over all labeled requests in decision mode. |
| Embedding models | nDCG@10, then Recall@10 on the same judged query sets. |
| Entity recognition | Micro-F1 over all mentions, then the share of texts whose mentions are all right. Each test suite has a table of its own. |
| Financial analysis | Questions answered correctly out of all questions of the suite, those that the report cannot answer included. Each test suite has a table of its own. |
| Hardware fit and model offloading | Passing checks over all measured smoke requests, including repetitions. Fit also requires an in-VRAM verdict. These runs do not establish LiveBench accuracy. |
| Legal models | Candidates for human review on fictional matters only. Use the measured generation arm with retrieved, eligible context (`lexical-eligible`), requiring a valid response on every matter in that arm. Match the suite, scorer, split, rubric, policy, retrieval and prompt template. Rank positive deterministic all-pass rates, then fewer critical errors. This uses the public cohort aggregates. Human review and workflow outcomes remain separate. |
| Summarization | Proxy pass rate, then key fact recall. Check the source for omissions and unsupported claims. |
| Tool use | Tasks that pass on their first measured trial out of all planned tasks, then tasks that pass on every repetition. Each test suite has a table of its own. Read the lane and placement verdicts with them: the protocol checks describe the server, not the model. |
| Transcription | Lower corpus word error rate, then lower real-time factor. Require matching audio, references and normalization. |
| Visual analysis | Exact task accuracy, then field accuracy. |

To rebuild only this guide from a checkout with the package installed, run the following from the repository root. Add `--check` to the second command for a read-only comparison. The regular results publisher updates the full index separately, so a new report can be reviewed independently of its effect on the top five.

```bash
python -m llm_eval verify-results
python -m llm_eval rank-results
```

## Verify a fresh clone

```bash
python -m llm_eval verify-results
```

The command checks the file inventory of every committed bundle, including charts, and compares checkout bytes to the Git object IDs in HEAD. It validates each manifest fingerprint and every file SHA-256. A nonzero exit identifies the first unexpected change. This verifies the published bytes. It does not establish the accuracy of a measurement or recover an unavailable model or runtime.

At archive revision `ee8c7b56f09adc9ef83007ecd27534e33175b928`, 95 manifests listed 744 files. **493 files matched their manifest directly.** Another **251 files in 87 bundles** had been hashed with CRLF before Git committed LF. Restoring CRLF reproduced all 251 original SHA-256 values. The [versioned compatibility map](result-integrity-v1.json) records each exact path, original SHA-256, committed blob ID, and checkout SHA-256, and pins the historical manifest objects. The verifier checks the map's own digest and accepts only these exact historical pairs. The other eight bundles had zero discrepancies. Historical manifests, raw records and charts retain their original bytes.

New public reports serialize JSON, Markdown and CSV with UTF-8 and LF. Both contribution routes check the exact staged and committed files against the validated manifest before any push. Newly prepared reports receive no historical exception. If an unpublished report from an older harness fails the blob check, rebuild the local report from its experiment directory with `llm-eval report --input EXPERIMENT_DIR`, inspect the regenerated export, and retry.

Raw records retain warmups and every attempt. Summaries use the latest attempt of each job and exclude warmups. Synthetic measurements remain explicitly labeled. Upstream LiveBench judgments and CSV reports are separate raw record types; their scores are not recomputed as smoke-test pass rates. Report fingerprints and compressed exports are deterministic for unchanged source artifacts.

Decision accuracy measures the router's choice independently of a later generator failure. End-to-end success and answer pass rates retain those failures in their denominators. Latency percentiles describe successful requests, with error/missing counts alongside them.

Default exports omit credentials, endpoint/private path fields and prompt/answer bodies. `reporting.include_outputs: true` keeps the body fields (`messages`, `prompt`, `output`, `text`, `response`, `question`, `answer`, `choices`, `explanation`, `reasoning`, `completion`) in the raw records of the generic scan; no workload publication policy is consulted, and credentials, endpoints and private path fields are removed either way. It changes nothing for an experiment with a report projection, such as `legal-models`. The manifest records removed fields. Preserve the original local artifacts; the public export is intentionally sanitized. Review results PRs before merging.

## Automatic publication

Configure a campaign with:

```json
{
  "reporting": {
    "on_experiment_end": true,
    "raw_format": "jsonl.gz",
    "summary_formats": ["markdown", "json", "csv"],
    "publish": {
      "mode": "pull-request",
      "repository": "asanderson/llm-eval",
      "base_branch": "main",
      "docs_root": "docs/results"
    }
  }
}
```

Set `GH_TOKEN` or `GITHUB_TOKEN` in the coordinator environment with repository contents/pull-request permissions. Tokens are never saved in campaign JSON. Git and the GitHub API use these credentials; publication has no `gh` dependency. `origin` must match the configured repository. Measurement workers do not need GitHub publication credentials.

The publisher validates staged and committed bundle files against the manifest, checks a configurable size limit (40 MiB by default), creates an isolated Git worktree, commits only the result bundle, the generated index and charts, and the generated blocks of the results README and the repository README, pushes `results/EXPERIMENT/PUBLICATION`, and opens a PR. Incomplete runs open draft PRs. It never merges the PR or overwrites the user's working tree.

A retry finds an already pushed branch/open PR. Changed results add a commit to the same open results branch; an amendment after merge gets a new fingerprint-suffixed branch. Index regeneration preserves other reports from the current base. Conflicts outside the generated index, charts and README blocks stop publication for review; a conflicting README is taken from the base and its blocks are regenerated. Pushes never force-update a shared branch.

Network/authentication failures retain the full local report, mark publication failed/pending, and can be retried with `publish-results` without rerunning models. Oversized bundles also remain local; the script never silently drops raw data or chooses an external upload service. Measurement success remains distinct from publication status.

## Legal models reports

**113 legal result bundles have been published, none automatically.** Four are the `generation`, `workflow`, `score` and `retrieval` runs of the approved public-synthetic fixture suite `legal-original-smoke` on the Windows host, run on 2026-11-15 and published on 2026-11-17. Four more are the same four runs in WSL2 on the same machine, run on 2026-11-18; the conditions of their serving are in the [results README](results/README.md#legal-benchmark-in-wsl2-of-2026-11-18). Sixty are `generation`, `workflow` and `score` runs of version 2 of the experiment on the same suite, with five models whose weights come from US developers, on Ollama, LM Studio and KoboldCpp on the Windows host. They ran from 2026-12-07 to 2026-12-10 and were authorized for publication on 2026-12-10; their conditions are in the [results README](results/README.md#legal-models-five-us-models-on-ollama-lm-studio-and-koboldcpp-windows-2026-12-07-to-2026-12-10). The other 45 are the same kinds of run with the same models on llama.cpp and ik_llama.cpp on the Windows host. They ran on 2026-12-16 and 2026-12-17 (UTC) and were authorized on 2026-12-16 (local time); their conditions are in the [results README](results/README.md#legal-models-on-llamacpp-and-ik_llamacpp-windows-2026-12-15-to-2026-12-17). The [legal-models index](results/index/experiment/legal-models.md) lists all of them. Each needed its own authorization of the run, recorded from the operator's written instruction. No bundle holds private matter. Human review of their outputs is pending. A correction from that review is a new bundle with its own authorization and pull request. The plan stays as written: "No authorization to access private matter inputs or publish a results bundle is implied by this plan." The rules are stated once, in the [experiment README](../experiments/legal-models/README.md#classification-gates-and-the-report-projection); this section quotes them or links to them, and the [walkthrough](LEGAL_MODELS_WALKTHROUGH.md) shows where each applies.

**Correction of 2026-12-06: six of the eight bundles of 2026-11 measure a prompt defect in one arm.** The `generation`, `workflow` and `score` bundles of both hosts rest on replies to version 1 of the experiment, whose prompt template (`legal-screening-1`) listed each authority only by its passage label `authority_id@version`, while a reply cites `authority_id` and `version` as two fields. In the Windows runs the served model copied the label in all 69 authority citations of the `lexical-eligible` arm, so every row of that arm carried `fabricated_citation` and none could pass; the WSL2 runs, and the `score` bundles that grade the stored generation replies again, report the same `fabricated_citation` rate of 1.0 in that arm. Those `lexical-eligible` scores therefore say nothing about the model's legal quality. The `no-context` arm shows no authority, so any authority it cites is fabricated whatever the template, and its zero pass rate is not explained by this defect. The two `retrieval` bundles are fixture runs that render no prompt and are not affected. The bundles stay as recorded. Version 2 of the experiment names `authority_id` and `version` in each authority's header line; see "Version 2" under [Generation, workflow and score](../experiments/legal-models/README.md#generation-workflow-and-score). The 105 bundles of 2026-12 ran version 2.

**Projection instead of the generic scan.** A `legal-models` report is built by the plugin's `report_projection`, never by the scan of the attempt directories described above; `reporting.include_outputs` changes nothing for it.

> A legal report is the projection, never the generic scan: a strict recursive allowlist of enumerated categories, opaque ids, hashes, versioned numbers, approved settings, coverage and coarse status.

**Layout.** `report/` holds `publication.json` and `bundle/`; the seven bundle files (`README.md`, `manifest.json`, `summary.json`, `summary.csv`, `resolved-config.json`, `legal-summary.json`, `raw/measurements.jsonl.gz`) are under `bundle/docs/results/legal-models/PUBLICATION_ID/`. There is no chart and no benchmark summary.

**Exact fixture export and reduced projection.** Which rows leave, and how a suite outside the approved list is reduced, is stated under "The projection" in the README.

> Per-matter rows leave for the `smoke` mode only: exactly, for an approved suite with `fixture_export` (its matter ids and `expected_choice` are fixture data), and reduced otherwise (ids replaced by salted pseudonyms from `projection-salt` beside `experiment.json`, which never enters a bundle; scenarios become `all`; decision, quality, hash and token keys dropped; the strings of the lock omitted).

**Small cohorts.** The rule is in the README under "Small cohorts" (`MIN_COHORT`: fewer than 5 distinct matters).

> Differencing is not prevented: two reduced runs over overlapping subsets (five matters and the same five plus a sixth) can be subtracted to give the sixth matter's result.

**Canonical bytes.** The legal plugin specifies the byte format of its projection under "The projection" in the experiment README. Both generic and projected publications verify staged and committed Git blobs. `verify-results` checks the published archive against the historical compatibility map described above.

**Cohorts and the index.** `llm-eval index-results` classifies each job of a projected bundle as `fixture`, `measured` (execution kind `model-run`) or `score-only`; a bundle with more than one experiment identity is `invalid`, and a bundle of a projected experiment without the projection is `legacy`; neither is ranked. Legal results stay out of the generic top-combinations ranking (`GENERIC_RANKING = False`) and appear in their own "Results by class and cohort" section, one row per job: the row lists every cohort of the job, and its count is the job's total over all of them, because the summary rows of a job name no cohort. Per-cohort numbers are in the linked report. What a cohort covers is listed under "The projection" in the README.

**Classification and gates.** One classification (`approved`, `declared`, `refused`) decides what a legal job may do, and six gates enforce it; see the README and the messages in the [walkthrough](LEGAL_MODELS_WALKTHROUGH.md#trust-boundaries).

**Manual publication.** `publish.mode: pull-request` is refused at plan time for a legal campaign (`automatic_publication_unavailable`). `llm-eval publish-results` publishes a legal report only when `reporting.verify_publication` passes; its codes, in the order it checks them: `provenance_missing`, `legacy_report`, `plan_changed`, `unverified`, `not_approved`, `not_approved_upstream`, `receipt_mismatch`, `bundle_mismatch`, `not_authorized`. The README states each check under "Publication".

> A report manifest's own labels authorize nothing.

**Bundles of other experiments.** A routing or offload bundle built from a legal export is refused by `publish-results` when it carries a legal benchmark name (`Publication identity mismatch: the bundle carries a legal benchmark name`) or legal content the plugin recognises (`Publication identity mismatch: the bundle carries content of legal-models (<class>)`), and a report below a campaign directory whose record names the legal experiment is refused too (`Publication identity mismatch: the campaign record names legal-models`). The legal benchmark names are the plugin's own (`legal-smoke`, `legal-routing`, `legal-shaped` and the benchmark ids of approved suites): a public legal benchmark under a generic experiment, such as a `model-offloading` or `decision-models` bundle that measures `LegalBench`, is publishable, and a bundle that carries one of the plugin's own names or other legal content is refused. The content check has limits: see [Known limits](VALIDATION.md#known-limits).

**Two behaviour changes outside the legal models experiment.** They are listed in [VALIDATION.md](VALIDATION.md#behaviour-outside-the-legal-models-experiment): generic bundles with legal marks are refused, and a `job.json` without `experiment_id` at or above a collected path refuses collection.

**Threat model.** As the README states it:

> The gates stop mistakes, lazy relabels and partial edits by an operator, and let no unapproved or private suite's numbers out through this code without a deliberate forgery of several files. They do not stop a person who rewrites every file by hand.

> Review of the publication pull request is the remaining control.
