# Visual Analysis Implementation Plan

> **For agentic workers:** Implement in the assigned visual-analysis worktree using the agreed shared content runner. The user has authorized implementation and a separate pull request; root coordinates shared ancestry and publication.

**Goal:** Add reproducible local image and ordered-frame evaluation with deterministic original fixtures and honest evidence reporting.

**Architecture:** The plugin validates and freezes PNG assets, builds multimodal messages, scores strict JSON answers, and supplies a task-level report supplement. The common content runner owns local HTTP inference, provenance, telemetry, repetitions, and attempt files.

**Tech Stack:** Python 3.11 standard library, existing HTTPAdapter/Sampler, unittest, existing campaign/report hooks.

**Spec:** User-authorized visual-analysis experiment and the existing contract in `docs/NEW_EXPERIMENT.md`.

## Global Constraints

- No model downloads, server launches, fabricated measurements, or historical result edits.
- Shared API: `validate_settings(case, mode, *, allowed_fields=(), required_fields=())` and `execute_tasks(job, output, root, tasks, *, benchmark, messages, score, fixture_response)`.
- Frozen media paths and hashes; ordered sequences retain timestamps.
- Synthetic fixtures have no performance/token measurements; failed first measured repetitions remain in task denominators.
- Local Ollama and OpenAI-compatible LM Studio; externally loaded models with explicit provenance and placement.
- Separate Windows, WSL and Ubuntu example campaigns; preserve the existing physical-host lock identity.

## Review Focus

- Asset mutation, escape paths, symlinks, and mislabeled PNG dimensions fail before inference.
- Duplicate/nonfinite JSON, wrong scalar types, absent/extra keys, and malformed output cannot score as correct.
- Warmups and later successful retries cannot erase a failed first measured request.
- Frame timestamps and image bytes reach both local protocol payloads without gold answers.
- Report exports retain numeric evidence and provenance without embedding raw image payloads.

## Tasks

### 1. Frozen workload and scoring contract

- [x] Write `tests/test_visual_analysis.py` for workload validation, asset pinning, strict JSON scoring, and protocol messages; observe missing-plugin failure.
- [x] Add `scripts/generate_visual_fixtures.py`, original assets/suite under `experiments/visual-analysis/workloads`, and `src/llm_eval/experiments/visual_analysis/workload.py`.
- [x] Implement scoring and first-measured task aggregation in `metrics.py`; verify focused tests.

### 2. Campaign and report integration

- [x] Add integration tests for fixture execution, both loopback protocols, planner asset hashes, report supplement export, and placeholder refusal.
- [x] Add plugin hooks and manifest/cases; use shared runner after root merges its commit.
- [x] Add original-fixture and per-OS local endpoint campaigns, README instructions, and registry/top-level experiment links.
- [x] Run focused tests and the complete project test suite; inspect generated assets and report output.

### 3. Handoff

- [x] Confirm only intended source/config/docs/assets changed and historical results are untouched.
- [x] Report validation evidence and remaining hardware limitations to root; commit only after the shared helper ancestry arrives.

## Validation evidence

- Initial missing-plugin tests failed before implementation; each subsequent missing-task/report feature was verified red then green.
- Visual focused suite: 20 tests passed, including loopback HTTP requests and fixture scheduler/report integration.
- Complete project suite: 864 tests passed with one Windows-only PowerShell parser skip on Linux (213.521 seconds).
- Shared label-identity follow-up: 9 common tests and all 20 visual tests passed after the latest shared commit.
- Generated PNGs were visually inspected; local documentation links and `git diff --check` passed. No real model or GPU evaluation was performed.
