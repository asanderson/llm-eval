# Automate an experiment from setup to review

Use the existing campaign coordinator on the machine you want to measure. Let hosted CI test the protocol and refresh rankings from reviewed results. Keep setup privileges and credentials for publishing off the measurement job.

[Try a fixture](RUN_AN_EXPERIMENT.md) · [Campaign controls](CAMPAIGNS.md) · [Publication rules](RESULTS.md) · [Rankings](RANKINGS.md)

```mermaid
flowchart TD
    A[Review revision and campaign] --> B{Host ready?}
    B -->|No| C[Approve setup and recheck]
    C --> B
    B -->|Yes| D{Existing run for this slot?}
    D -->|Yes| E[Inspect journal and reconcile]
    D -->|No| F[Record path and start jobs]
    E --> G{Complete and comparable?}
    F --> G
    G -->|No| H[Keep diagnostics locally]
    G -->|Yes| I{Export allowed and reviewed?}
    I -->|No| H
    I -->|Yes| J[Submit results PR]
    J -->|Merged| K[Verify archive and refresh rankings]
```

## What to automate first

| Stage | What works today | Recommended change and acceptance test |
|---|---|---|
| Setup | [Readiness](READINESS.md) probes each host and offers installation. Campaign setup deduplicates engine recipes. | Run installation in a separate maintenance window. Cache by OS, platform, revision and artifact digest. A second check must pass without another install. |
| Configuration | The [wizard](WORKFLOWS.md) and examples produce JSON. Planning resolves aliases, checks compatibility and hashes inputs. | Keep a reviewed list of allowed cases and host profiles. Generate local files from it and review the resolved jobs, skipped cases and API reservation. Reject drift in the model, server, suite or workload before starting. |
| Execution | The coordinator reserves hosts and journals attempts. A new launch creates a unique directory. | Use a stable file per scheduled slot, including across retries. Test interruption and recovery before enabling a timer. Completed jobs must retain their attempt counts. |
| Publication | Reports can open PRs automatically for eligible campaigns. A report may also cover failed or missing measurements. | Default to local generation. Require complete coverage, export checks and reviewer approval before a separate publisher receives credentials. Replaying a submission should reuse its open PR. |
| Rankings | [Nightly refresh](../.github/workflows/experiment-rankings.yml) uses the committed archive. | Keep ranking refresh separate from data collection. Confirm a merged eligible result can change the guide and an identical guide generates no PR. |

## Rehearse the handoff without a model

From a Git checkout with the [harness installed](RUN_AN_EXPERIMENT.md), use a fresh filename for this practice run.

```sh
python -m llm_eval quickstart --preset summarization --run --require-no-publish --run-path-file results/practice.txt
```

* `--require-no-publish` rejects automatic PR publication before setup or execution. It preserves the campaign. Network access, remote inference and API charges still depend on the campaign.
* `--run-path-file` requires `--run`. It writes the absolute campaign directory as one UTF-8 line after initialization and before jobs start. A pre-existing file stops a new launch. Keep this path private. The journal in that directory remains authoritative after a resume.

Read the file only for the intended slot. After an error, inspect it and the launch log before taking action. A file can point to an unfinished campaign. Never select a run by the newest directory timestamp.

**Bash on Ubuntu or WSL**

```bash
IFS= read -r run < results/practice.txt
python -m llm_eval status --campaign-dir "$run"
```

**PowerShell on Windows**

```powershell
$run = Get-Content -LiteralPath results/practice.txt -Encoding utf8
python -m llm_eval status --campaign-dir "$run"
```

The fixture exercises report creation and verification. Its scores and timings provide no evidence for choosing a model. The [manual hosted workflow](../.github/workflows/experiment-smoke.yml) offers a similar rehearsal with selected artifacts retained for seven days.

## Prepare a measured campaign

Copy the matching example directory from [configs/examples](../configs/examples) into `configs/local/`. Follow the walkthrough for local paths, model licenses, artifact locks, serving and hardware observations. Use a clean, reviewed revision across workers. Set `reporting.on_experiment_end` to `true`, `reporting.include_outputs` to `false` and `reporting.publish.mode` to `none`.

| Host | Read-only prerequisite check from the checkout |
|---|---|
| [Windows](WINDOWS_RAIDER_WALKTHROUGH.md) | `powershell -NoProfile -File .\scripts\readiness.ps1 --campaign configs/local/raider-windows/campaign.json --check-only --json-output results/check-windows.json` |
| [WSL2](WSL_RAIDER_WALKTHROUGH.md) | `bash scripts/readiness.sh --campaign configs/local/raider-wsl/campaign.json --check-only --json-output results/check-wsl.json` |
| [Native Ubuntu](UBUNTU_RAIDER_WALKTHROUGH.md) | `bash scripts/readiness.sh --campaign configs/local/raider-ubuntu/campaign.json --check-only --json-output results/check-ubuntu.json` |

Use the same `physical_host_id` and lock directory for Windows and WSL, for example `C:/llm-eval-locks` and `/mnt/c/llm-eval-locks`. Replace the WSL placeholder before planning. Check each remote host separately. In a multi-profile campaign, `--hardware-config ID` selects the local readiness check only. Execution still schedules the full plan.

Stop on any failed check. Review proposed installs interactively by omitting `--check-only`. For a planned engine installation, use `python -m llm_eval setup --campaign FILE` during provisioning, then recheck. Quickstart runs `--check-ready` before `--setup`. Prepare weights separately and probe externally managed deployments for the expected model, revision and serving settings.

## Schedule only after a supervised measurement

Run these commands one at a time for the prepared Ubuntu example. Substitute the matching campaign and slot filename on other hosts. The last command performs real work.

```sh
python -m llm_eval plan --campaign configs/local/raider-ubuntu/campaign.json
python -m llm_eval quickstart --campaign configs/local/raider-ubuntu/campaign.json --check-ready --require-no-publish
python -m llm_eval quickstart --campaign configs/local/raider-ubuntu/campaign.json --check-ready --require-no-publish --run --run-path-file results/raider-ubuntu-trial-01.txt
```

1. Pilot one model and server against a stable reference. Match task IDs, seed, quantization, context, output cap, warmups and concurrency. Log power mode and available memory. Run the workload on each intended OS. Keep cold starts separate from steady-state latency.
2. Once recovery works, use Windows Task Scheduler or a Linux timer with the checkout as working directory and the virtual environment's absolute Python path. In WSL ensure the distribution is running. Use a slot name derived from host, study and scheduled UTC time. Disable overlapping invocations, cap API spend, runtime and disk usage, and alert on nonzero exits or missed slots. Leave expensive sweeps opt-in.
3. Run only trusted revisions on owner hardware. Keep unreviewed pull requests on hosted runners. Follow the [execution and privacy boundaries](SECURITY.md) for graders, restricted data and credentials.

## Recover and publish

Use `python -m llm_eval status --campaign-dir DIR` with the saved directory. Its JSON describes the run. A successful status query alone says nothing about job success.

| Observation | Action |
|---|---|
| No valid path file | Inspect setup and launch logs. Check for an initialized directory before retrying. A write failure stops execution before jobs launch. |
| Interrupted, blocked or lost | Check the coordinator and worker first. Use `python -m llm_eval resume --campaign-dir DIR` with the original inputs and revision. Keep active reservations. Use `--enable-target ID` only after the target is available. |
| Failed or cancelled | Correct the cause, check remaining budget and explicitly add `--retry-failed` to resume. A changed workload needs a new campaign. |
| Successful run | Check each job, including skips, and each report receipt. Compare expected requests with completed and graded counts. Keep partial results out of automated recommendations. |
| Publication failed | Retain the report and retry publication separately. Avoid paying for another inference run. |

For each `generated` receipt in `reports`, join its relative `report` path to the saved directory. Use that **report directory** as `REPORT` below. Keep disabled or restricted exports local unless their specific policy permits submission.

```sh
python -m llm_eval publish-results --input REPORT --dry-run
```

Review the file list, compressed raw records, summaries, configuration, charts and provenance for private data and licensing. A passing dry run checks the bundle and publication policy. Human review still matters. For ordinary public results follow the [fork submission steps](../CONTRIBUTING.md). [Legal projections](RESULTS.md#legal-models-reports) require their authorized manual route. If a trusted maintainer later automates submission, approve the exact manifest digest and recheck it in a separate publishing job before running `publish-results` without `--dry-run`. Never upload the entire campaign directory.

After merge, `python -m llm_eval verify-results` checks the committed archive. The 08:17 UTC scheduled refresh waits for completion of the earlier pin and discovery workflows, then checks the published archive for ranking changes and proposes a PR for review. If an earlier run is missing or delayed beyond the wait, check its outcome and [dispatch a dry run](WORKFLOWS.md#nightly-experiment-rankings) before retrying.
