# Legal models: qualification, evaluation, scoring and routing replay

Example campaign files for the three-experiment flow of the `legal-models` experiment. Nothing in this directory is a measurement: every number, revision and endpoint is a placeholder or a fixture default, an example value is not a measurement, and no result produced from these files has been recorded here.

Every inventory here names the target `raider` with `physical_host_id: raider`, like the generic Raider examples, so a legal campaign and every other Raider campaign exclude each other: `setup` and `run` of any campaign here reserve the `raider` host lock. What keeps a copied example from measuring by accident: every role's `model_revision` and `backend_version` is a `REPLACE_WITH_` value, so the `generation` and `workflow` jobs stop at `profiles.check_revisions` before any request, and `publish.mode` is `none`; the `retrieval` phase is a fixture run and does run. `qualification-campaign.json` is a real `model-offloading` campaign: `setup` installs the serving runtime its run file names. `llm-eval plan --campaign FILE` is read-only and may be run anywhere; `setup`, `run` and `resume` are for the operator on the target host, one campaign at a time. The [legal models walkthrough](../../../docs/LEGAL_MODELS_WALKTHROUGH.md) runs every stage.

## Files

| File | What it is |
|---|---|
| `inventory.json` | The Raider as one local target (Windows 11 native), the same shape as `configs/examples/raider-windows/inventory.json` |
| `inventory-separate-service.json` | The same, with a role served on another physical host; see "A role on another host" below. No campaign here uses it |
| `qualification-campaign.json`, `legal-offload-case.json`, `legal-offload-run.json` | `model-offloading` over the legal-shaped workload `experiments/legal-models/workloads/qualification/legal-shaped.json`, external serving. Plans as shipped |
| `evaluation-campaign.json`, `retrieval-case.json`, `generation-case.json`, `workflow-case.json` | The frozen legal evaluation: `retrieval` (a fixture run), then `generation`, then `workflow`. External, GPU-served roles on a loopback endpoint with placeholder revisions and `"qualification": null`. Plans as shipped; a run stops at the placeholder revisions |
| `score-campaign.json`, `score-case.json` | Template: `score` over the output manifest of an earlier generation or workflow attempt. Does not plan until `REPLACE_WITH_...` is filled |
| `routing-replay-campaign.json`, `routing-replay-case.json` | Template: a `decision-models` `replay` over an exported routing suite and a verified replay manifest. Does not plan until `REPLACE_WITH_...` is filled |
| `raider-windows/`, `raider-wsl/`, `raider-ubuntu/` | Per host OS: `inventory.json` (the hardware configuration of `configs/examples/raider-<os>/inventory.json` with the same target entry: target `raider`, `physical_host_id: raider`, and on WSL the `lock_root` placeholder `REPLACE_WITH_SHARED_WINDOWS_LOCK_ROOT` that [the WSL walkthrough](../../../docs/WSL_RAIDER_WALKTHROUGH.md#share-the-windows-physical-host-reservation) fills) and `legal-evaluation-campaign.json` (the phases of `evaluation-campaign.json` with the cases above, on that host's hardware configuration). Plan as shipped; the generation and workflow jobs of a run stop at the placeholder revisions |

Every campaign file has `"publish": {"mode": "none"}`.

## Order of the stages

1. **Qualify serving.** Plan, set up and run `qualification-campaign.json` with the exact model, backend build, template and placement filled in `legal-offload-run.json`. Then freeze a locked serving profile from that one attempt, naming every id and attesting the placement you observed:

   ```bash
   python -m llm_eval.experiments.legal_models.profiles freeze --campaign-dir CAMPAIGN_DIR --job-id JOB_ID --attempt-id ATTEMPT_ID --observed-placement OBSERVED_PLACEMENT --output PRIVATE_DIR/serving-profile.json
   ```

   `PRIVATE_DIR` is a directory outside any repository: the command refuses an output inside one.

   Nothing picks "the newest" campaign, job, attempt or measurement. A profile whose probe is not `passed` cannot qualify a role.
2. **Bind the roles.** Copy the profile next to the case and set `"qualification": {"serving_profile": "serving-profile.json"}` in the role; platform, backend version, artifact, quantization, template, tokenizer, context, output budget, placement and reasoning level (`reasoning`, `default` when absent) of the role must equal the profile's. The planner pins the file by digest; a changed byte stops the coordinator and the worker. The phase dependency only orders jobs; the profile is always passed by name.
3. **Evaluate.** Plan and run `evaluation-campaign.json`, or the `legal-evaluation-campaign.json` of your host OS copied under `configs/local/` with its host id filled in.
4. **Score.** Fill `score-case.json` with the attempt's `local/output-manifest.json`, then plan and run `score-campaign.json`.
5. **Routing replay (optional).** Export the routing suite of an approved fixture suite, build the replay manifest from scored attempts, and verify it:

   ```bash
   python -m llm_eval.experiments.legal_models.routing export --suite SUITE_LOCK --output PRIVATE_DIR/routing-suite.json
   python -m llm_eval.experiments.legal_models.routing replay --suite SUITE_LOCK --routing-suite PRIVATE_DIR/routing-suite.json --attempt ATTEMPT_DIR --candidates PRIVATE_DIR/candidates.json --output PRIVATE_DIR/replay.json
   python -m llm_eval.experiments.legal_models.routing verify --suite SUITE_LOCK --replay PRIVATE_DIR/replay.json --routing-suite PRIVATE_DIR/routing-suite.json --candidates PRIVATE_DIR/candidates.json --attempt ATTEMPT_DIR
   ```

   `verify` takes the same `--attempt` directories and rebuilds the manifest from their pinned outputs. Run `routing verify` before any replay campaign: the `decision-models` experiment itself checks only the suite hash, the candidate fingerprints and duplicates, and would accept a manifest built before a rubric or scorer change. Then fill `routing-replay-case.json` and plan `routing-replay-campaign.json`.

A selector threshold also needs a calibration: run a routed attempt (no threshold) and an attempt of its fallback arm on `original-packets`, `routing calibrate` them, and name the record, the suite and both output manifests in the case's `selector.calibration` block (`calibration_file`, `suite`, `routed.output_manifest`, `fallback.output_manifest`); planning re-derives the record from those attempts.

Exports are allowed only for the suites listed in `experiments/legal-models/approved-suites.json` (the two shipped fixture suites). A relocked copy of a shipped suite is refused, whatever its `data_class` says.

## A role on another host

A role served on another physical host names it in `resource_host`. Its `endpoint` must still be a loopback address: legal roles are local, so the operator reaches the other host through a local forward (an SSH tunnel to `127.0.0.1`, for example), and the profile it binds to must have been frozen on that host. The job then reserves that host only if the inventory lists it under `resource_hosts` of the job's target **and** has a target entry whose `physical_host_id` is that host (`inventory-separate-service.json` shows both). Without the reservation the legal run refuses to start (`Role host is not reserved by this job`); without the target entry the scheduler refuses to reserve it. The full physical-host lock and the shared Windows and WSL `lock_root` are unchanged.

## Operator rules nothing checks

- A served selector on the Raider beside the generator makes two large models active at once, which breaks the rule of a single active large model per Raider. Nothing in the code checks this: serve the selector elsewhere, or keep it small.
- `setup` on `qualification-campaign.json` installs the serving runtime its run file names, and `run` takes the `raider` lock, exactly like the `configs/examples/raider-*` campaigns. Run one campaign at a time on the Raider.
- The generation and workflow roles here are the qualification run's model, platform, endpoint and budgets, so a profile frozen from that run can bind once the placeholders and the role's template, tokenizer, artifact and quantization are filled with the profile's values.

## Publication

A routing or offload bundle built from a legal export cannot be published: its benchmark names (`legal-routing`, `legal-shaped`) start with `legal-`, which the legal plugin claims, so `publish-results` finds a second experiment identity in the bundle and refuses it. Local reports are unaffected. A legal result bundle is published only by the separately authorized step, never by a campaign: `publish.mode` is `none` in every campaign file here.
