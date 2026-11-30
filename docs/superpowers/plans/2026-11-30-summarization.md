# Summarization experiment plan

1. Write score and validation tests first: known ROUGE-L values, strict JSON,
   phrase boundaries, citation validity, input pins and reference leakage.
2. Implement bounded source-segment suites and a source-only prompt. Define
   lexical/citation/length proxies explicitly; factuality remains human review.
3. Reuse the local content runner, preserve first-measured and missing-task
   denominators, and export a distinct summary supplement without generic ranks.
4. Add four original fixtures, real model provenance templates, separate runtime
   campaigns for all three operating environments, and operator documentation.
5. Exercise offline planning and the real fixture worker/report/resume path.
   Run focused and repository tests, obtain independent review and open a PR.
