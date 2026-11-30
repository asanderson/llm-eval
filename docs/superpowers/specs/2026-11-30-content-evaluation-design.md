# Local content evaluation

Visual analysis, summarization and categorization reuse the existing local HTTP
adapters and campaign/report pipeline. Task plugins own validated, hash-pinned
workloads, prompts and distinct quality metrics. A small shared runner owns only
settings, streaming requests, warmups/repetitions, telemetry and durable records.

Original fixtures exercise the pipeline offline. Their inference measurements are
null and they never claim model quality. Real cases require declared model,
template, backend, quantization and placement provenance before network access.
Existing worker hardware preflight remains authoritative. No server is launched.

Every task has a first measured attempt for quality, including failures; repeated
requests measure timing without inflating the task sample size. A pre-request
task manifest preserves denominators after interruptions. Raw outputs require
opt-in and use the existing report redaction key. Prompts contain source inputs
and task instructions, never gold references or fixture responses.

The three PRs share the same helper commit so each can run independently. Each
plugin has its own fixtures, documentation, OS campaign examples and tests.
Transcription uses a separate local command contract for dedicated ASR runtimes.
