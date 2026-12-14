# Run an experiment

## Try the workflow on any development machine

From the repository root with Python 3.11 or newer, run:

```sh
python -m pip install -e ".[reporting,telemetry]"
python -m llm_eval quickstart
python -m llm_eval quickstart --preset summarization --run
```

The first invocation describes the default routing fixture without creating a run. The second creates a campaign directory, runs the scheduler, checks the generated bundle hashes and prints the report path. Fixture scores exercise the software. Select `--preset hardware-fit` to try a capacity projection. Use `--help` for the full list. A measured offload study requires a real artifact and configured engine. [Matched offloading walkthrough](../experiments/model-offloading/matched/README.md)

On GitHub, open **Actions → Try an experiment fixture → Run workflow**, choose a preset and download **experiment-fixture-report**. This manual workflow runs on a hosted CPU runner, needs read access to repository contents and retains the result for seven days. A maintainer can run it after merging the workflow onto the default branch.

## Measure a real machine

Use the walkthrough for the operating system running the server. Choose [PowerShell on Windows](WINDOWS_RAIDER_WALKTHROUGH.md), [Bash on WSL2](WSL_RAIDER_WALKTHROUGH.md) or [Bash on native Ubuntu](UBUNTU_RAIDER_WALKTHROUGH.md). Record the host and the OS separately when the client and server run in different environments.

| Checkpoint | Where | Evidence to keep | If blocked |
|---|---|---|---|
| Plan | Development checkout | Resolved jobs, target IDs, expected cost and publication mode | Review [cases and inventory](CAMPAIGNS.md#configuration-model) before installing anything. |
| Prepare | Each target OS | Readiness output, engine version, artifact hashes and free space | Check [exit status](READINESS.md#controls-and-exit-status), fix the missing prerequisite and recheck. |
| Measure | Target or SSH coordinator | Printed campaign directory with `plan.json` and `campaign.json` | [Inspect and resume](CAMPAIGNS.md#run-and-recover) the same run. Confirm remote worker state first. |
| Review | Report checkout | [Report, manifest and raw evidence](RESULTS.md#outputs) with sample counts | Check omissions and export restrictions. Preview publication before sharing. |
| Compare | Merged results | [Environment and workload](../README.md#measured-results) and the [ranking rules](RESULTS.md#how-the-top-five-are-selected) | Use [reproduction steps](REPRODUCE.md) to check unmatched controls. |

### Prepare your local campaign

1. Copy the matching [example](../configs/examples) into a local configuration directory and bind the inventory, endpoint, weights or modality assets and expected revisions. Keep your chosen local dataset and licensed inputs on the target. The [platform guide](PLATFORMS.md) covers supported combinations.
2. Use the [readiness checker](READINESS.md) on each target. For example, use `bash scripts/readiness.sh --campaign configs/local/study/campaign.json --check-only` on Ubuntu/WSL or `powershell -NoProfile -File .\scripts\readiness.ps1 --campaign configs/local/study/campaign.json --check-only` on Windows. For a multi-profile campaign pass its hardware ID to the checker.
3. Preview and run the same file. Setup is optional for already provisioned engines.

```sh
python -m llm_eval quickstart --campaign configs/local/study/campaign.json
python -m llm_eval quickstart --campaign configs/local/study/campaign.json --setup --run
```

On a provisioned local target, combine the read-only prerequisite check with execution using `python -m llm_eval quickstart --campaign configs/local/study/campaign.json --check-ready --run`. Add `--hardware-config ID` for the local target of a multi-profile campaign. A failed check stops before engine setup or measurement.

A custom campaign retains its configured publication policy. For local-only trials, leave automatic publication disabled. Keep the printed campaign directory. To recover an interrupted run use `llm-eval status --campaign-dir DIR` then `llm-eval resume --campaign-dir DIR`. Add `--retry-failed` after fixing a failed job. Starting a fresh quickstart creates a new run. Reports include planned coverage, errors and missing measurements. [Campaign controls](CAMPAIGNS.md) · [Submitting a result](../CONTRIBUTING.md)

## Automate repeated measurements

| Location | Recommended use | What to retain |
|---|---|---|
| Hosted GitHub Actions | Run a fixture after changing a suite, scorer or adapter. Use the manual workflow to reproduce a failure without local setup. Keep hosted timing in the fixture lane. | Versioned plan inputs, fixture report, status and test output. |
| Owner-operated Raider, DGX or Mac | Run the same checked-out campaign locally through a native scheduler or opt-in, trusted self-hosted runner. First pin the commit and check target readiness and free disk. Use one physical-host lock across OS profiles. | Hardware profile, power mode, input and artifact locks, exact runtime, measured report and error logs. |
| Scheduled comparisons | Curate finalists first. Run a short deterministic smoke, then matched quality jobs and timing of qualifying configurations. Resume the existing campaign on interruption. Use a manual dispatch for expensive or cold-start runs. | Run ID, coverage and acceptance decision, unchanged reference run and comparison evidence. |

For a shared project runner, keep public pull-request code on hosted runners. Dispatch reviewed commits on the owner's allowlisted hardware labels. Bound runtime, disk and parallel jobs. Keep model caches on the host and publish only the reviewed public bundle. This preserves the existing fork-based result submission workflow.
