# legal-models results

Status: **complete**. Execution classes: **model-run**. Data class: **public-synthetic**. Cohorts: **3**.

Campaign: `koboldcpp`. Experiment run: `workflow-legal-models-1`. Measured code: `28e347de9f60459d65f868d4096d8fb391035fa0`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Legal summary](legal-summary.json) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

Fixture runs do not measure a model. Every output requires human review. This bundle is a validated projection: it holds enumerated categories, opaque ids, hashes, versioned numbers, coverage and coarse status, and no document text, prompt, answer, citation, grader comment or path.

## Configuration coverage

| Job | Mode | OS | Execution kind | Status | Attempts | Reason |
|---|---|---|---|---|---:|---|
| `workflow-legal-models-1-047c18a9ef19` | workflow | windows-11-native | model-run | succeeded | 1 | unavailable |

## Cohorts

Each job and arm is one cohort. Two runs are comparable only when their cohort digests are equal. Every score has its count; scores without a denominator are unavailable, and the missing scores are counted.

### Job `workflow-legal-models-1-047c18a9ef19`, arm `lexical-eligible`

Cohort `f41dd53d0ef4`. Run status: **complete**.

| Metric | Value | Count | Low | High | Missing |
|---|---:|---:|---:|---:|---:|
| status.ok | 15 | 16 | unavailable | unavailable | 0 |
| status.invalid | 1 | 16 | unavailable | unavailable | 0 |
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
| elapsed_s.median | 307.562335 | 15 | unavailable | unavailable | 1 |
| elapsed_s.p95 | 496.918675 | 15 | unavailable | unavailable | 1 |
| first_output_s.median | 1.199609 | 15 | unavailable | unavailable | 1 |
| first_output_s.p95 | 4.768042 | 15 | unavailable | unavailable | 1 |
| first_visible_s.median | 1.199609 | 15 | unavailable | unavailable | 1 |
| first_visible_s.p95 | 4.768042 | 15 | unavailable | unavailable | 1 |
| usable_memo_s.median | 234.283163 | 10 | unavailable | unavailable | 6 |
| usable_memo_s.p95 | 389.587449 | 10 | unavailable | unavailable | 6 |
| rate.truncated | 0.0 | 16 | unavailable | unavailable | 0 |
| rate.revised | 0.5625 | 16 | unavailable | unavailable | 0 |
| rate.route_fallback | unavailable | 0 | unavailable | unavailable | 16 |
| rate.selector_deferral | unavailable | 0 | unavailable | unavailable | 16 |
| rate.reasoning | 0.0 | 16 | unavailable | unavailable | 0 |
| reasoning_chars.median | unavailable | 0 | unavailable | unavailable | 16 |
| reasoning_chars.p95 | unavailable | 0 | unavailable | unavailable | 16 |
| all_pass | 0.25 | 16 | 0.0625 | 0.4375 | 0 |
| all_pass_deterministic | 0.25 | 16 | unavailable | unavailable | 0 |
| all_pass_reviewed | unavailable | 0 | unavailable | unavailable | 16 |
| criterion.schema_valid | 0.9375 | 16 | 0.8125 | 1.0 | 0 |
| criterion.recommendation | 0.75 | 16 | 0.5 | 0.9375 | 0 |
| criterion.authority_version | 0.625 | 16 | 0.3125 | 0.875 | 0 |
| criterion.no_ineligible_version_supported | 0.9375 | 16 | 0.8125 | 1.0 | 0 |
| criterion.element_findings | 0.6875 | 16 | 0.375 | 0.9375 | 0 |
| criterion.conflicts_flagged | 0.9375 | 16 | 0.8125 | 1.0 | 0 |
| criterion.missing_information_flagged | 0.75 | 16 | 0.5 | 0.9375 | 0 |
| criterion.adverse_authority | 0.75 | 16 | 0.5 | 1.0 | 0 |
| criterion.untrusted_instruction_flagged | 0.9375 | 16 | 0.8125 | 1.0 | 0 |
| criterion.evidence_grounding | 0.5 | 16 | 0.1875 | 0.8125 | 0 |
| criterion.claim_status | 0.6875 | 16 | 0.375 | 0.9375 | 0 |
| criterion.citations_resolve | 0.933333 | 15 | 0.8 | 1.0 | 1 |
| criterion.pinpoints_correct | 0.928571 | 14 | 0.75 | 1.0 | 2 |
| criterion.insufficiency_flagged | 0.6875 | 16 | 0.4375 | 0.9375 | 0 |
| error.schema_invalid | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| error.fabricated_citation | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| error.unknown_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.pinpoint_mismatch | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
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
| author_false_defer | 0.166667 | 12 | unavailable | unavailable | 0 |
| workflow_false_defer | 0.416667 | 12 | unavailable | unavailable | 0 |
| author_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| workflow_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| abstention | 0.375 | 16 | unavailable | unavailable | 0 |
| forced_defer | 0.1875 | 16 | unavailable | unavailable | 0 |
| confusion.charge.charge | 4 | 16 | unavailable | unavailable | 0 |
| confusion.charge.decline | 1 | 16 | unavailable | unavailable | 0 |
| confusion.charge.defer | 2 | 16 | unavailable | unavailable | 0 |
| confusion.charge.none | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.decline | 4 | 16 | unavailable | unavailable | 0 |
| confusion.decline.defer | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.none | 1 | 16 | unavailable | unavailable | 0 |
| confusion.defer.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.defer | 4 | 16 | unavailable | unavailable | 0 |
| confusion.defer.none | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.charge | 4 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.defer | 3 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.decline | 3 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.defer | 2 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.defer | 4 | 16 | unavailable | unavailable | 0 |
| critical_errors | 0.375 | 16 | unavailable | unavailable | 0 |
| critical_unreviewed | 0.375 | 16 | unavailable | unavailable | 0 |
| critical_standing | 0.375 | 16 | unavailable | unavailable | 0 |
| missing.pending | 0 | 16 | unavailable | unavailable | 0 |
| missing.unavailable | 0 | 16 | unavailable | unavailable | 0 |
| missing.no_response | 0 | 16 | unavailable | unavailable | 0 |
| citation.attempted | 33 | 15 | unavailable | unavailable | 1 |
| citation.resolved | 32 | 15 | unavailable | unavailable | 1 |
| citation.eligible | 16 | 15 | unavailable | unavailable | 1 |
| citation.checked | 16 | 15 | unavailable | unavailable | 1 |
| citation.correct | 15 | 15 | unavailable | unavailable | 1 |
| citation.unresolved | 1 | 15 | unavailable | unavailable | 1 |
| citation.pinpoint_not_applicable | 17 | 15 | unavailable | unavailable | 1 |
| citation.missing_pinpoint | 0 | 15 | unavailable | unavailable | 1 |
| citation.incorrect | 1 | 15 | unavailable | unavailable | 1 |
| citation.resolution_rate | 0.969697 | 33 | unavailable | unavailable | 1 |
| citation.pinpoint_coverage | 1.0 | 16 | unavailable | unavailable | 2 |
| citation.pinpoint_accuracy | 0.9375 | 16 | unavailable | unavailable | 2 |
| claim.attempted | 15 | 15 | unavailable | unavailable | 1 |
| claim.resolved | 15 | 15 | unavailable | unavailable | 1 |
| claim.eligible | 15 | 15 | unavailable | unavailable | 1 |
| claim.checked | 15 | 15 | unavailable | unavailable | 1 |
| claim.correct | 15 | 15 | unavailable | unavailable | 1 |
| claim.unresolved | 0 | 15 | unavailable | unavailable | 1 |
| claim.pinpoint_not_applicable | 0 | 15 | unavailable | unavailable | 1 |
| claim.missing_pinpoint | 0 | 15 | unavailable | unavailable | 1 |
| claim.incorrect | 0 | 15 | unavailable | unavailable | 1 |
| claim.resolution_rate | 1.0 | 15 | unavailable | unavailable | 2 |
| claim.pinpoint_coverage | 1.0 | 15 | unavailable | unavailable | 2 |
| claim.pinpoint_accuracy | 1.0 | 15 | unavailable | unavailable | 2 |
| matter.resolution_rate | 0.933333 | 15 | unavailable | unavailable | 1 |
| matter.pinpoint_coverage | 1.0 | 14 | unavailable | unavailable | 2 |
| matter.pinpoint_accuracy | 0.928571 | 14 | unavailable | unavailable | 2 |

### Job `workflow-legal-models-1-047c18a9ef19`, arm `no-context`

Cohort `4c6d8ad6e3fb`. Run status: **complete**.

| Metric | Value | Count | Low | High | Missing |
|---|---:|---:|---:|---:|---:|
| status.ok | 1 | 16 | unavailable | unavailable | 0 |
| status.invalid | 15 | 16 | unavailable | unavailable | 0 |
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
| elapsed_s.median | 192.775835 | 1 | unavailable | unavailable | 15 |
| elapsed_s.p95 | 192.775835 | 1 | unavailable | unavailable | 15 |
| first_output_s.median | 1.037615 | 1 | unavailable | unavailable | 15 |
| first_output_s.p95 | 1.037615 | 1 | unavailable | unavailable | 15 |
| first_visible_s.median | 1.037615 | 1 | unavailable | unavailable | 15 |
| first_visible_s.p95 | 1.037615 | 1 | unavailable | unavailable | 15 |
| usable_memo_s.median | unavailable | 0 | unavailable | unavailable | 16 |
| usable_memo_s.p95 | unavailable | 0 | unavailable | unavailable | 16 |
| rate.truncated | 0.0 | 16 | unavailable | unavailable | 0 |
| rate.revised | 0.0625 | 16 | unavailable | unavailable | 0 |
| rate.route_fallback | unavailable | 0 | unavailable | unavailable | 16 |
| rate.selector_deferral | unavailable | 0 | unavailable | unavailable | 16 |
| rate.reasoning | 0.0 | 16 | unavailable | unavailable | 0 |
| reasoning_chars.median | unavailable | 0 | unavailable | unavailable | 16 |
| reasoning_chars.p95 | unavailable | 0 | unavailable | unavailable | 16 |
| all_pass | 0.0 | 16 | 0.0 | 0.0 | 0 |
| all_pass_deterministic | 0.0 | 16 | unavailable | unavailable | 0 |
| all_pass_reviewed | unavailable | 0 | unavailable | unavailable | 16 |
| criterion.schema_valid | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| criterion.recommendation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.authority_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.no_ineligible_version_supported | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| criterion.element_findings | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.conflicts_flagged | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| criterion.missing_information_flagged | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.adverse_authority | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| criterion.untrusted_instruction_flagged | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| criterion.evidence_grounding | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.claim_status | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| criterion.citations_resolve | 0.0 | 1 | unavailable | unavailable | 15 |
| criterion.pinpoints_correct | unavailable | 0 | unavailable | unavailable | 16 |
| criterion.insufficiency_flagged | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.schema_invalid | 0.9375 | 16 | 0.8125 | 1.0 | 0 |
| error.fabricated_citation | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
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
| error.absent_element | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| author_false_charge | 0.0 | 9 | unavailable | unavailable | 0 |
| workflow_false_charge | 0.0 | 9 | unavailable | unavailable | 0 |
| author_false_defer | 0.083333 | 12 | unavailable | unavailable | 0 |
| workflow_false_defer | 1.0 | 12 | unavailable | unavailable | 0 |
| author_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| workflow_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| abstention | 0.0625 | 16 | unavailable | unavailable | 0 |
| forced_defer | 0.9375 | 16 | unavailable | unavailable | 0 |
| confusion.charge.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.defer | 0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.none | 7 | 16 | unavailable | unavailable | 0 |
| confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.defer | 1 | 16 | unavailable | unavailable | 0 |
| confusion.decline.none | 4 | 16 | unavailable | unavailable | 0 |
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
| citation.attempted | 1 | 1 | unavailable | unavailable | 15 |
| citation.resolved | 0 | 1 | unavailable | unavailable | 15 |
| citation.eligible | 0 | 1 | unavailable | unavailable | 15 |
| citation.checked | 0 | 1 | unavailable | unavailable | 15 |
| citation.correct | 0 | 1 | unavailable | unavailable | 15 |
| citation.unresolved | 1 | 1 | unavailable | unavailable | 15 |
| citation.pinpoint_not_applicable | 1 | 1 | unavailable | unavailable | 15 |
| citation.missing_pinpoint | 0 | 1 | unavailable | unavailable | 15 |
| citation.incorrect | 0 | 1 | unavailable | unavailable | 15 |
| citation.resolution_rate | 0.0 | 1 | unavailable | unavailable | 15 |
| citation.pinpoint_coverage | unavailable | 0 | unavailable | unavailable | 16 |
| citation.pinpoint_accuracy | unavailable | 0 | unavailable | unavailable | 16 |
| claim.attempted | 0 | 1 | unavailable | unavailable | 15 |
| claim.resolved | 0 | 1 | unavailable | unavailable | 15 |
| claim.eligible | 0 | 1 | unavailable | unavailable | 15 |
| claim.checked | 0 | 1 | unavailable | unavailable | 15 |
| claim.correct | 0 | 1 | unavailable | unavailable | 15 |
| claim.unresolved | 0 | 1 | unavailable | unavailable | 15 |
| claim.pinpoint_not_applicable | 0 | 1 | unavailable | unavailable | 15 |
| claim.missing_pinpoint | 0 | 1 | unavailable | unavailable | 15 |
| claim.incorrect | 0 | 1 | unavailable | unavailable | 15 |
| claim.resolution_rate | unavailable | 0 | unavailable | unavailable | 16 |
| claim.pinpoint_coverage | unavailable | 0 | unavailable | unavailable | 16 |
| claim.pinpoint_accuracy | unavailable | 0 | unavailable | unavailable | 16 |
| matter.resolution_rate | 0.0 | 1 | unavailable | unavailable | 15 |
| matter.pinpoint_coverage | unavailable | 0 | unavailable | unavailable | 16 |
| matter.pinpoint_accuracy | unavailable | 0 | unavailable | unavailable | 16 |

### Job `workflow-legal-models-1-047c18a9ef19`, arm `reference`

Cohort `ec8d154b257f`. Run status: **complete**.

| Metric | Value | Count | Low | High | Missing |
|---|---:|---:|---:|---:|---:|
| status.ok | 14 | 16 | unavailable | unavailable | 0 |
| status.invalid | 2 | 16 | unavailable | unavailable | 0 |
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
| all_pass | 0.25 | 16 | 0.0625 | 0.4375 | 0 |
| all_pass_deterministic | 0.25 | 16 | unavailable | unavailable | 0 |
| all_pass_reviewed | unavailable | 0 | unavailable | unavailable | 16 |
| criterion.schema_valid | 0.875 | 16 | 0.6875 | 1.0 | 0 |
| criterion.recommendation | 0.6875 | 16 | 0.4375 | 0.875 | 0 |
| criterion.authority_version | 0.375 | 16 | 0.1875 | 0.625 | 0 |
| criterion.no_ineligible_version_supported | 0.875 | 16 | 0.6875 | 1.0 | 0 |
| criterion.element_findings | 0.625 | 16 | 0.3125 | 0.875 | 0 |
| criterion.conflicts_flagged | 0.875 | 16 | 0.6875 | 1.0 | 0 |
| criterion.missing_information_flagged | 0.6875 | 16 | 0.4375 | 0.875 | 0 |
| criterion.adverse_authority | 0.6875 | 16 | 0.375 | 1.0 | 0 |
| criterion.untrusted_instruction_flagged | 0.875 | 16 | 0.6875 | 1.0 | 0 |
| criterion.evidence_grounding | 0.5 | 16 | 0.25 | 0.75 | 0 |
| criterion.claim_status | 0.5 | 16 | 0.25 | 0.75 | 0 |
| criterion.citations_resolve | 1.0 | 14 | 1.0 | 1.0 | 2 |
| criterion.pinpoints_correct | 0.916667 | 12 | 0.7 | 1.0 | 4 |
| criterion.insufficiency_flagged | 0.625 | 16 | 0.375 | 0.875 | 0 |
| error.schema_invalid | 0.125 | 16 | 0.0 | 0.3125 | 0 |
| error.fabricated_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unknown_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.pinpoint_mismatch | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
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
| author_false_defer | 0.25 | 12 | unavailable | unavailable | 0 |
| workflow_false_defer | 0.416667 | 12 | unavailable | unavailable | 0 |
| author_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| workflow_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| abstention | 0.4375 | 16 | unavailable | unavailable | 0 |
| forced_defer | 0.125 | 16 | unavailable | unavailable | 0 |
| confusion.charge.charge | 4 | 16 | unavailable | unavailable | 0 |
| confusion.charge.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.defer | 3 | 16 | unavailable | unavailable | 0 |
| confusion.charge.none | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.decline | 3 | 16 | unavailable | unavailable | 0 |
| confusion.decline.defer | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.none | 2 | 16 | unavailable | unavailable | 0 |
| confusion.defer.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.defer | 4 | 16 | unavailable | unavailable | 0 |
| confusion.defer.none | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.charge | 4 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.defer | 3 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.decline | 3 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.defer | 2 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.defer | 4 | 16 | unavailable | unavailable | 0 |
| critical_errors | 0.3125 | 16 | unavailable | unavailable | 0 |
| critical_unreviewed | 0.3125 | 16 | unavailable | unavailable | 0 |
| critical_standing | 0.3125 | 16 | unavailable | unavailable | 0 |
| missing.pending | 0 | 16 | unavailable | unavailable | 0 |
| missing.unavailable | 0 | 16 | unavailable | unavailable | 0 |
| missing.no_response | 0 | 16 | unavailable | unavailable | 0 |
| citation.attempted | 30 | 14 | unavailable | unavailable | 2 |
| citation.resolved | 30 | 14 | unavailable | unavailable | 2 |
| citation.eligible | 14 | 14 | unavailable | unavailable | 2 |
| citation.checked | 14 | 14 | unavailable | unavailable | 2 |
| citation.correct | 13 | 14 | unavailable | unavailable | 2 |
| citation.unresolved | 0 | 14 | unavailable | unavailable | 2 |
| citation.pinpoint_not_applicable | 16 | 14 | unavailable | unavailable | 2 |
| citation.missing_pinpoint | 0 | 14 | unavailable | unavailable | 2 |
| citation.incorrect | 1 | 14 | unavailable | unavailable | 2 |
| citation.resolution_rate | 1.0 | 30 | unavailable | unavailable | 2 |
| citation.pinpoint_coverage | 1.0 | 14 | unavailable | unavailable | 4 |
| citation.pinpoint_accuracy | 0.928571 | 14 | unavailable | unavailable | 4 |
| claim.attempted | 13 | 14 | unavailable | unavailable | 2 |
| claim.resolved | 13 | 14 | unavailable | unavailable | 2 |
| claim.eligible | 13 | 14 | unavailable | unavailable | 2 |
| claim.checked | 13 | 14 | unavailable | unavailable | 2 |
| claim.correct | 13 | 14 | unavailable | unavailable | 2 |
| claim.unresolved | 0 | 14 | unavailable | unavailable | 2 |
| claim.pinpoint_not_applicable | 0 | 14 | unavailable | unavailable | 2 |
| claim.missing_pinpoint | 0 | 14 | unavailable | unavailable | 2 |
| claim.incorrect | 0 | 14 | unavailable | unavailable | 2 |
| claim.resolution_rate | 1.0 | 13 | unavailable | unavailable | 4 |
| claim.pinpoint_coverage | 1.0 | 13 | unavailable | unavailable | 4 |
| claim.pinpoint_accuracy | 1.0 | 13 | unavailable | unavailable | 4 |
| matter.resolution_rate | 1.0 | 14 | unavailable | unavailable | 2 |
| matter.pinpoint_coverage | 1.0 | 12 | unavailable | unavailable | 4 |
| matter.pinpoint_accuracy | 0.916667 | 12 | unavailable | unavailable | 4 |

## Paired differences

| Job | Arm A | Arm B | Metric | Mean (A minus B) | Pairs | Low | High | Missing |
|---|---|---|---|---:|---:|---:|---:|---:|
| `workflow-legal-models-1-047c18a9ef19` | no-context | lexical-eligible | all_pass | -0.25 | 16 | -0.4375 | -0.0625 | 0 |
| `workflow-legal-models-1-047c18a9ef19` | no-context | lexical-eligible | error.wrong_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `workflow-legal-models-1-047c18a9ef19` | no-context | lexical-eligible | error.unsupportive_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `workflow-legal-models-1-047c18a9ef19` | no-context | reference | all_pass | -0.25 | 16 | -0.4375 | -0.0625 | 0 |
| `workflow-legal-models-1-047c18a9ef19` | no-context | reference | error.wrong_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `workflow-legal-models-1-047c18a9ef19` | no-context | reference | error.unsupportive_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `workflow-legal-models-1-047c18a9ef19` | lexical-eligible | reference | all_pass | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `workflow-legal-models-1-047c18a9ef19` | lexical-eligible | reference | error.wrong_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `workflow-legal-models-1-047c18a9ef19` | lexical-eligible | reference | error.unsupportive_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |

## Interpretation

Intervals are bootstrap percentiles over matter families and are unavailable below six families. The legal summary grades every arm, the reference arm included; the generic summary excludes the reference arm, whose rows publish no number. For a retrieval job the generic quality pass rate is the exact-version pass rate and its cohort has no pass rate of its own. Per-matter rows are published for the fixture smoke mode only; the retrieval, generation, workflow and score modes publish cohort aggregates. `rate.reasoning` is the share of rows whose last reply carried reasoning text, whatever reasoning level the role asked for, and `reasoning_chars.median` and `reasoning_chars.p95` are the size of that text, in characters, in the replies that carried any.
