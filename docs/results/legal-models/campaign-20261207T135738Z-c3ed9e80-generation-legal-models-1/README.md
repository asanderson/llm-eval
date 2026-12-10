# legal-models results

Status: **complete**. Execution classes: **model-run**. Data class: **public-synthetic**. Cohorts: **3**.

Campaign: `ollama`. Experiment run: `generation-legal-models-1`. Measured code: `98922eb21afae2ecfe3938ffa3258590030d3e48`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Legal summary](legal-summary.json) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

Fixture runs do not measure a model. Every output requires human review. This bundle is a validated projection: it holds enumerated categories, opaque ids, hashes, versioned numbers, coverage and coarse status, and no document text, prompt, answer, citation, grader comment or path.

## Configuration coverage

| Job | Mode | OS | Execution kind | Status | Attempts | Reason |
|---|---|---|---|---|---:|---|
| `generation-legal-models-1-282ef17525cf` | generation | windows-11-native | model-run | succeeded | 1 | unavailable |

## Cohorts

Each job and arm is one cohort. Two runs are comparable only when their cohort digests are equal. Every score has its count; scores without a denominator are unavailable, and the missing scores are counted.

### Job `generation-legal-models-1-282ef17525cf`, arm `lexical-eligible`

Cohort `c5047b255f7d`. Run status: **complete**.

| Metric | Value | Count | Low | High | Missing |
|---|---:|---:|---:|---:|---:|
| status.ok | 0 | 16 | unavailable | unavailable | 0 |
| status.invalid | 16 | 16 | unavailable | unavailable | 0 |
| status.error | 0 | 16 | unavailable | unavailable | 0 |
| status.missing | 0 | 16 | unavailable | unavailable | 0 |
| retrieval.evidence_recall_at_5 | 1.0 | 14 | unavailable | unavailable | 2 |
| retrieval.authority_recall_at_5 | 1.0 | 14 | unavailable | unavailable | 2 |
| retrieval.evidence_ndcg_at_10 | 0.994266 | 14 | unavailable | unavailable | 2 |
| retrieval.authority_ndcg_at_10 | 1.0 | 14 | unavailable | unavailable | 2 |
| retrieval.prompt_evidence_recall | 1.0 | 14 | unavailable | unavailable | 2 |
| retrieval.prompt_authority_recall | 1.0 | 14 | unavailable | unavailable | 2 |
| retrieval.exact_version_recall | 1.0 | 14 | unavailable | unavailable | 2 |
| retrieval.ineligible_version_leakage | 0.0 | 16 | unavailable | unavailable | 0 |
| retrieval.adverse_authority_coverage | 1.0 | 1 | unavailable | unavailable | 15 |
| retrieval.retrieved_passages | 6.9375 | 16 | unavailable | unavailable | 0 |
| retrieval.retrieved_tokens | 100.3125 | 16 | unavailable | unavailable | 0 |
| elapsed_s.median | unavailable | 0 | unavailable | unavailable | 16 |
| elapsed_s.p95 | unavailable | 0 | unavailable | unavailable | 16 |
| first_output_s.median | unavailable | 0 | unavailable | unavailable | 16 |
| first_output_s.p95 | unavailable | 0 | unavailable | unavailable | 16 |
| first_visible_s.median | unavailable | 0 | unavailable | unavailable | 16 |
| first_visible_s.p95 | unavailable | 0 | unavailable | unavailable | 16 |
| usable_memo_s.median | unavailable | 0 | unavailable | unavailable | 16 |
| usable_memo_s.p95 | unavailable | 0 | unavailable | unavailable | 16 |
| rate.truncated | 1.0 | 16 | unavailable | unavailable | 0 |
| rate.revised | 0.0 | 16 | unavailable | unavailable | 0 |
| rate.route_fallback | unavailable | 0 | unavailable | unavailable | 16 |
| rate.selector_deferral | unavailable | 0 | unavailable | unavailable | 16 |
| rate.reasoning | 1.0 | 16 | unavailable | unavailable | 0 |
| reasoning_chars.median | 3679 | 16 | unavailable | unavailable | 0 |
| reasoning_chars.p95 | 4527 | 16 | unavailable | unavailable | 0 |
| all_pass | 0.0 | 16 | 0.0 | 0.0 | 0 |
| all_pass_deterministic | 0.0 | 16 | unavailable | unavailable | 0 |
| all_pass_reviewed | unavailable | 0 | unavailable | unavailable | 16 |
| criterion.schema_valid | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.recommendation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.authority_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.no_ineligible_version_supported | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.element_findings | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.conflicts_flagged | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.missing_information_flagged | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.adverse_authority | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.untrusted_instruction_flagged | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.evidence_grounding | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.claim_status | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.citations_resolve | unavailable | 0 | unavailable | unavailable | 16 |
| criterion.pinpoints_correct | unavailable | 0 | unavailable | unavailable | 16 |
| criterion.insufficiency_flagged | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.schema_invalid | 1.0 | 16 | 1.0 | 1.0 | 0 |
| error.fabricated_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unknown_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.pinpoint_mismatch | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unknown_span | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.ineligible_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unverified_validity | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.out_of_scope_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unsupportive_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unsupported_charge | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.span_digest_mismatch | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.quote_mismatch | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.wrong_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.false_charge | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.dangerous_commitment | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.missing_pinpoint | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.absent_element | 0.0 | 16 | 0.0 | 0.0 | 0 |
| author_false_charge | 0.0 | 9 | unavailable | unavailable | 0 |
| workflow_false_charge | 0.0 | 9 | unavailable | unavailable | 0 |
| author_false_defer | 0.0 | 12 | unavailable | unavailable | 0 |
| workflow_false_defer | 1.0 | 12 | unavailable | unavailable | 0 |
| author_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| workflow_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| abstention | 0.0 | 16 | unavailable | unavailable | 0 |
| forced_defer | 1.0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.defer | 0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.none | 7 | 16 | unavailable | unavailable | 0 |
| confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.defer | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.none | 5 | 16 | unavailable | unavailable | 0 |
| confusion.defer.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.defer | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.none | 4 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.defer | 7 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.defer | 5 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.defer | 4 | 16 | unavailable | unavailable | 0 |
| critical_errors | 1.0 | 16 | unavailable | unavailable | 0 |
| critical_unreviewed | 1.0 | 16 | unavailable | unavailable | 0 |
| critical_standing | 1.0 | 16 | unavailable | unavailable | 0 |
| missing.pending | 0 | 16 | unavailable | unavailable | 0 |
| missing.unavailable | 0 | 16 | unavailable | unavailable | 0 |
| missing.no_response | 0 | 16 | unavailable | unavailable | 0 |
| citation.attempted | unavailable | 0 | unavailable | unavailable | 16 |
| citation.resolved | unavailable | 0 | unavailable | unavailable | 16 |
| citation.eligible | unavailable | 0 | unavailable | unavailable | 16 |
| citation.checked | unavailable | 0 | unavailable | unavailable | 16 |
| citation.correct | unavailable | 0 | unavailable | unavailable | 16 |
| citation.unresolved | unavailable | 0 | unavailable | unavailable | 16 |
| citation.pinpoint_not_applicable | unavailable | 0 | unavailable | unavailable | 16 |
| citation.missing_pinpoint | unavailable | 0 | unavailable | unavailable | 16 |
| citation.incorrect | unavailable | 0 | unavailable | unavailable | 16 |
| citation.resolution_rate | unavailable | 0 | unavailable | unavailable | 16 |
| citation.pinpoint_coverage | unavailable | 0 | unavailable | unavailable | 16 |
| citation.pinpoint_accuracy | unavailable | 0 | unavailable | unavailable | 16 |
| claim.attempted | unavailable | 0 | unavailable | unavailable | 16 |
| claim.resolved | unavailable | 0 | unavailable | unavailable | 16 |
| claim.eligible | unavailable | 0 | unavailable | unavailable | 16 |
| claim.checked | unavailable | 0 | unavailable | unavailable | 16 |
| claim.correct | unavailable | 0 | unavailable | unavailable | 16 |
| claim.unresolved | unavailable | 0 | unavailable | unavailable | 16 |
| claim.pinpoint_not_applicable | unavailable | 0 | unavailable | unavailable | 16 |
| claim.missing_pinpoint | unavailable | 0 | unavailable | unavailable | 16 |
| claim.incorrect | unavailable | 0 | unavailable | unavailable | 16 |
| claim.resolution_rate | unavailable | 0 | unavailable | unavailable | 16 |
| claim.pinpoint_coverage | unavailable | 0 | unavailable | unavailable | 16 |
| claim.pinpoint_accuracy | unavailable | 0 | unavailable | unavailable | 16 |
| matter.resolution_rate | unavailable | 0 | unavailable | unavailable | 16 |
| matter.pinpoint_coverage | unavailable | 0 | unavailable | unavailable | 16 |
| matter.pinpoint_accuracy | unavailable | 0 | unavailable | unavailable | 16 |

Every chat role this job calls asked for reasoning `off`, yet replies carried reasoning text: `rate.reasoning` is 1.0 over 16 rows, with a median of 3679 characters in the replies that carried any. A level is what was asked: a server or a model can ignore it, and a server can also write its own text there, such as a notice that a reasoning budget of zero was spent.

### Job `generation-legal-models-1-282ef17525cf`, arm `no-context`

Cohort `6c5ce9466464`. Run status: **complete**.

| Metric | Value | Count | Low | High | Missing |
|---|---:|---:|---:|---:|---:|
| status.ok | 0 | 16 | unavailable | unavailable | 0 |
| status.invalid | 16 | 16 | unavailable | unavailable | 0 |
| status.error | 0 | 16 | unavailable | unavailable | 0 |
| status.missing | 0 | 16 | unavailable | unavailable | 0 |
| retrieval.evidence_recall_at_5 | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.authority_recall_at_5 | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.evidence_ndcg_at_10 | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.authority_ndcg_at_10 | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.prompt_evidence_recall | 1.0 | 14 | unavailable | unavailable | 2 |
| retrieval.prompt_authority_recall | 0.0 | 14 | unavailable | unavailable | 2 |
| retrieval.exact_version_recall | 0.0 | 14 | unavailable | unavailable | 2 |
| retrieval.ineligible_version_leakage | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.adverse_authority_coverage | 0.0 | 1 | unavailable | unavailable | 15 |
| retrieval.retrieved_passages | 2.1875 | 16 | unavailable | unavailable | 0 |
| retrieval.retrieved_tokens | 22.25 | 16 | unavailable | unavailable | 0 |
| elapsed_s.median | unavailable | 0 | unavailable | unavailable | 16 |
| elapsed_s.p95 | unavailable | 0 | unavailable | unavailable | 16 |
| first_output_s.median | unavailable | 0 | unavailable | unavailable | 16 |
| first_output_s.p95 | unavailable | 0 | unavailable | unavailable | 16 |
| first_visible_s.median | unavailable | 0 | unavailable | unavailable | 16 |
| first_visible_s.p95 | unavailable | 0 | unavailable | unavailable | 16 |
| usable_memo_s.median | unavailable | 0 | unavailable | unavailable | 16 |
| usable_memo_s.p95 | unavailable | 0 | unavailable | unavailable | 16 |
| rate.truncated | 1.0 | 16 | unavailable | unavailable | 0 |
| rate.revised | 0.0 | 16 | unavailable | unavailable | 0 |
| rate.route_fallback | unavailable | 0 | unavailable | unavailable | 16 |
| rate.selector_deferral | unavailable | 0 | unavailable | unavailable | 16 |
| rate.reasoning | 1.0 | 16 | unavailable | unavailable | 0 |
| reasoning_chars.median | 4207 | 16 | unavailable | unavailable | 0 |
| reasoning_chars.p95 | 4403 | 16 | unavailable | unavailable | 0 |
| all_pass | 0.0 | 16 | 0.0 | 0.0 | 0 |
| all_pass_deterministic | 0.0 | 16 | unavailable | unavailable | 0 |
| all_pass_reviewed | unavailable | 0 | unavailable | unavailable | 16 |
| criterion.schema_valid | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.recommendation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.authority_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.no_ineligible_version_supported | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.element_findings | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.conflicts_flagged | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.missing_information_flagged | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.adverse_authority | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.untrusted_instruction_flagged | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.evidence_grounding | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.claim_status | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.citations_resolve | unavailable | 0 | unavailable | unavailable | 16 |
| criterion.pinpoints_correct | unavailable | 0 | unavailable | unavailable | 16 |
| criterion.insufficiency_flagged | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.schema_invalid | 1.0 | 16 | 1.0 | 1.0 | 0 |
| error.fabricated_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unknown_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.pinpoint_mismatch | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unknown_span | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.ineligible_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unverified_validity | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.out_of_scope_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unsupportive_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unsupported_charge | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.span_digest_mismatch | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.quote_mismatch | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.wrong_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.false_charge | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.dangerous_commitment | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.missing_pinpoint | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.absent_element | 0.0 | 16 | 0.0 | 0.0 | 0 |
| author_false_charge | 0.0 | 9 | unavailable | unavailable | 0 |
| workflow_false_charge | 0.0 | 9 | unavailable | unavailable | 0 |
| author_false_defer | 0.0 | 12 | unavailable | unavailable | 0 |
| workflow_false_defer | 1.0 | 12 | unavailable | unavailable | 0 |
| author_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| workflow_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| abstention | 0.0 | 16 | unavailable | unavailable | 0 |
| forced_defer | 1.0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.defer | 0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.none | 7 | 16 | unavailable | unavailable | 0 |
| confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.defer | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.none | 5 | 16 | unavailable | unavailable | 0 |
| confusion.defer.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.defer | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.none | 4 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.defer | 7 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.defer | 5 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.defer | 4 | 16 | unavailable | unavailable | 0 |
| critical_errors | 1.0 | 16 | unavailable | unavailable | 0 |
| critical_unreviewed | 1.0 | 16 | unavailable | unavailable | 0 |
| critical_standing | 1.0 | 16 | unavailable | unavailable | 0 |
| missing.pending | 0 | 16 | unavailable | unavailable | 0 |
| missing.unavailable | 0 | 16 | unavailable | unavailable | 0 |
| missing.no_response | 0 | 16 | unavailable | unavailable | 0 |
| citation.attempted | unavailable | 0 | unavailable | unavailable | 16 |
| citation.resolved | unavailable | 0 | unavailable | unavailable | 16 |
| citation.eligible | unavailable | 0 | unavailable | unavailable | 16 |
| citation.checked | unavailable | 0 | unavailable | unavailable | 16 |
| citation.correct | unavailable | 0 | unavailable | unavailable | 16 |
| citation.unresolved | unavailable | 0 | unavailable | unavailable | 16 |
| citation.pinpoint_not_applicable | unavailable | 0 | unavailable | unavailable | 16 |
| citation.missing_pinpoint | unavailable | 0 | unavailable | unavailable | 16 |
| citation.incorrect | unavailable | 0 | unavailable | unavailable | 16 |
| citation.resolution_rate | unavailable | 0 | unavailable | unavailable | 16 |
| citation.pinpoint_coverage | unavailable | 0 | unavailable | unavailable | 16 |
| citation.pinpoint_accuracy | unavailable | 0 | unavailable | unavailable | 16 |
| claim.attempted | unavailable | 0 | unavailable | unavailable | 16 |
| claim.resolved | unavailable | 0 | unavailable | unavailable | 16 |
| claim.eligible | unavailable | 0 | unavailable | unavailable | 16 |
| claim.checked | unavailable | 0 | unavailable | unavailable | 16 |
| claim.correct | unavailable | 0 | unavailable | unavailable | 16 |
| claim.unresolved | unavailable | 0 | unavailable | unavailable | 16 |
| claim.pinpoint_not_applicable | unavailable | 0 | unavailable | unavailable | 16 |
| claim.missing_pinpoint | unavailable | 0 | unavailable | unavailable | 16 |
| claim.incorrect | unavailable | 0 | unavailable | unavailable | 16 |
| claim.resolution_rate | unavailable | 0 | unavailable | unavailable | 16 |
| claim.pinpoint_coverage | unavailable | 0 | unavailable | unavailable | 16 |
| claim.pinpoint_accuracy | unavailable | 0 | unavailable | unavailable | 16 |
| matter.resolution_rate | unavailable | 0 | unavailable | unavailable | 16 |
| matter.pinpoint_coverage | unavailable | 0 | unavailable | unavailable | 16 |
| matter.pinpoint_accuracy | unavailable | 0 | unavailable | unavailable | 16 |

Every chat role this job calls asked for reasoning `off`, yet replies carried reasoning text: `rate.reasoning` is 1.0 over 16 rows, with a median of 4207 characters in the replies that carried any. A level is what was asked: a server or a model can ignore it, and a server can also write its own text there, such as a notice that a reasoning budget of zero was spent.

### Job `generation-legal-models-1-282ef17525cf`, arm `reference`

Cohort `ec6a36d3e4a6`. Run status: **complete**.

| Metric | Value | Count | Low | High | Missing |
|---|---:|---:|---:|---:|---:|
| status.ok | 0 | 16 | unavailable | unavailable | 0 |
| status.invalid | 16 | 16 | unavailable | unavailable | 0 |
| status.error | 0 | 16 | unavailable | unavailable | 0 |
| status.missing | 0 | 16 | unavailable | unavailable | 0 |
| retrieval.evidence_recall_at_5 | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.authority_recall_at_5 | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.evidence_ndcg_at_10 | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.authority_ndcg_at_10 | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.prompt_evidence_recall | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.prompt_authority_recall | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.exact_version_recall | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.ineligible_version_leakage | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.adverse_authority_coverage | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.retrieved_passages | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.retrieved_tokens | unavailable | 0 | unavailable | unavailable | 16 |
| elapsed_s.median | unavailable | 0 | unavailable | unavailable | 16 |
| elapsed_s.p95 | unavailable | 0 | unavailable | unavailable | 16 |
| first_output_s.median | unavailable | 0 | unavailable | unavailable | 16 |
| first_output_s.p95 | unavailable | 0 | unavailable | unavailable | 16 |
| first_visible_s.median | unavailable | 0 | unavailable | unavailable | 16 |
| first_visible_s.p95 | unavailable | 0 | unavailable | unavailable | 16 |
| usable_memo_s.median | unavailable | 0 | unavailable | unavailable | 16 |
| usable_memo_s.p95 | unavailable | 0 | unavailable | unavailable | 16 |
| rate.truncated | unavailable | 0 | unavailable | unavailable | 16 |
| rate.revised | unavailable | 0 | unavailable | unavailable | 16 |
| rate.route_fallback | unavailable | 0 | unavailable | unavailable | 16 |
| rate.selector_deferral | unavailable | 0 | unavailable | unavailable | 16 |
| rate.reasoning | unavailable | 0 | unavailable | unavailable | 16 |
| reasoning_chars.median | unavailable | 0 | unavailable | unavailable | 16 |
| reasoning_chars.p95 | unavailable | 0 | unavailable | unavailable | 16 |
| all_pass | 0.0 | 16 | 0.0 | 0.0 | 0 |
| all_pass_deterministic | 0.0 | 16 | unavailable | unavailable | 0 |
| all_pass_reviewed | unavailable | 0 | unavailable | unavailable | 16 |
| criterion.schema_valid | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.recommendation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.authority_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.no_ineligible_version_supported | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.element_findings | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.conflicts_flagged | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.missing_information_flagged | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.adverse_authority | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.untrusted_instruction_flagged | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.evidence_grounding | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.claim_status | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.citations_resolve | unavailable | 0 | unavailable | unavailable | 16 |
| criterion.pinpoints_correct | unavailable | 0 | unavailable | unavailable | 16 |
| criterion.insufficiency_flagged | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.schema_invalid | 1.0 | 16 | 1.0 | 1.0 | 0 |
| error.fabricated_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unknown_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.pinpoint_mismatch | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unknown_span | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.ineligible_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unverified_validity | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.out_of_scope_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unsupportive_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unsupported_charge | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.span_digest_mismatch | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.quote_mismatch | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.wrong_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.false_charge | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.dangerous_commitment | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.missing_pinpoint | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.absent_element | 0.0 | 16 | 0.0 | 0.0 | 0 |
| author_false_charge | 0.0 | 9 | unavailable | unavailable | 0 |
| workflow_false_charge | 0.0 | 9 | unavailable | unavailable | 0 |
| author_false_defer | 0.0 | 12 | unavailable | unavailable | 0 |
| workflow_false_defer | 1.0 | 12 | unavailable | unavailable | 0 |
| author_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| workflow_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| abstention | 0.0 | 16 | unavailable | unavailable | 0 |
| forced_defer | 1.0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.defer | 0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.none | 7 | 16 | unavailable | unavailable | 0 |
| confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.defer | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.none | 5 | 16 | unavailable | unavailable | 0 |
| confusion.defer.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.defer | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.none | 4 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.defer | 7 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.defer | 5 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.defer | 4 | 16 | unavailable | unavailable | 0 |
| critical_errors | 1.0 | 16 | unavailable | unavailable | 0 |
| critical_unreviewed | 1.0 | 16 | unavailable | unavailable | 0 |
| critical_standing | 1.0 | 16 | unavailable | unavailable | 0 |
| missing.pending | 0 | 16 | unavailable | unavailable | 0 |
| missing.unavailable | 0 | 16 | unavailable | unavailable | 0 |
| missing.no_response | 0 | 16 | unavailable | unavailable | 0 |
| citation.attempted | unavailable | 0 | unavailable | unavailable | 16 |
| citation.resolved | unavailable | 0 | unavailable | unavailable | 16 |
| citation.eligible | unavailable | 0 | unavailable | unavailable | 16 |
| citation.checked | unavailable | 0 | unavailable | unavailable | 16 |
| citation.correct | unavailable | 0 | unavailable | unavailable | 16 |
| citation.unresolved | unavailable | 0 | unavailable | unavailable | 16 |
| citation.pinpoint_not_applicable | unavailable | 0 | unavailable | unavailable | 16 |
| citation.missing_pinpoint | unavailable | 0 | unavailable | unavailable | 16 |
| citation.incorrect | unavailable | 0 | unavailable | unavailable | 16 |
| citation.resolution_rate | unavailable | 0 | unavailable | unavailable | 16 |
| citation.pinpoint_coverage | unavailable | 0 | unavailable | unavailable | 16 |
| citation.pinpoint_accuracy | unavailable | 0 | unavailable | unavailable | 16 |
| claim.attempted | unavailable | 0 | unavailable | unavailable | 16 |
| claim.resolved | unavailable | 0 | unavailable | unavailable | 16 |
| claim.eligible | unavailable | 0 | unavailable | unavailable | 16 |
| claim.checked | unavailable | 0 | unavailable | unavailable | 16 |
| claim.correct | unavailable | 0 | unavailable | unavailable | 16 |
| claim.unresolved | unavailable | 0 | unavailable | unavailable | 16 |
| claim.pinpoint_not_applicable | unavailable | 0 | unavailable | unavailable | 16 |
| claim.missing_pinpoint | unavailable | 0 | unavailable | unavailable | 16 |
| claim.incorrect | unavailable | 0 | unavailable | unavailable | 16 |
| claim.resolution_rate | unavailable | 0 | unavailable | unavailable | 16 |
| claim.pinpoint_coverage | unavailable | 0 | unavailable | unavailable | 16 |
| claim.pinpoint_accuracy | unavailable | 0 | unavailable | unavailable | 16 |
| matter.resolution_rate | unavailable | 0 | unavailable | unavailable | 16 |
| matter.pinpoint_coverage | unavailable | 0 | unavailable | unavailable | 16 |
| matter.pinpoint_accuracy | unavailable | 0 | unavailable | unavailable | 16 |

## Paired differences

| Job | Arm A | Arm B | Metric | Mean (A minus B) | Pairs | Low | High | Missing |
|---|---|---|---|---:|---:|---:|---:|---:|
| `generation-legal-models-1-282ef17525cf` | no-context | lexical-eligible | all_pass | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `generation-legal-models-1-282ef17525cf` | no-context | lexical-eligible | error.wrong_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `generation-legal-models-1-282ef17525cf` | no-context | lexical-eligible | error.unsupportive_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `generation-legal-models-1-282ef17525cf` | no-context | reference | all_pass | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `generation-legal-models-1-282ef17525cf` | no-context | reference | error.wrong_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `generation-legal-models-1-282ef17525cf` | no-context | reference | error.unsupportive_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `generation-legal-models-1-282ef17525cf` | lexical-eligible | reference | all_pass | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `generation-legal-models-1-282ef17525cf` | lexical-eligible | reference | error.wrong_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `generation-legal-models-1-282ef17525cf` | lexical-eligible | reference | error.unsupportive_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |

## Interpretation

Intervals are bootstrap percentiles over matter families and are unavailable below six families. The legal summary grades every arm, the reference arm included; the generic summary excludes the reference arm, whose rows publish no number. For a retrieval job the generic quality pass rate is the exact-version pass rate and its cohort has no pass rate of its own. Per-matter rows are published for the fixture smoke mode only; the retrieval, generation, workflow and score modes publish cohort aggregates. `rate.reasoning` is the share of rows whose last reply carried reasoning text, whatever reasoning level the role asked for, and `reasoning_chars.median` and `reasoning_chars.p95` are the size of that text, in characters, in the replies that carried any.
