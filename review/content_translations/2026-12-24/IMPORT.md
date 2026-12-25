# Approved FR/IT content import — 25 December 2026

The accepted German source remains frozen at `e51a39799229b089861d88ab49173d47dbcd2b47`.
ISQ approved the arbitration and retained modulation in both compressor cases.

The existing two-stage procedure was used on a dedicated integration branch:
first reconstruct all approved candidates using the maintained canonical writer,
then apply the validated review corrections using the guarded review importer.
Each stage had a preflight/dry-run and a committed recovery baseline. The local
recovery tag is `before-content-translations-20261225`.

| Check | Result |
|---|---:|
| FR candidate units | 703 |
| IT candidate units | 702 |
| Retained Luna findings | 576 |
| Rejected Luna findings | 60 |
| Consolidated field corrections | 509 |
| Complete final fields verified against approved values | 1,031 |
| Unresolved decisions | 0 |
| Source-format hard errors in scope | 0 |
| Canonical model objects | 2,369 |
| Model errors / warnings | 0 / 0 |

The exact human workbook is preserved in `human_decisions.xlsx`;
`review_validated.xlsx` is the consolidated importer input. The original Luna
report is preserved in `review.original.json`. Candidate-validation, candidate
apply, review dry-run, review apply, final field, metadata and model reports
are retained beside this report.

German payloads and unrelated metadata are unchanged. Drawings and image assets
are unchanged. Only selected FR/IT title/abstract leaves changed in edition JSON.
The approved translations remain eligible for subsequent human content review;
this AI-review import does not constitute a human editorial review of all text.
The question pool and glossary were not modified. Intentional Markdown trailing
spaces and source line layout were retained rather than cosmetically rewritten.

Drawing 1113, the next source delta, site/review publication and the planned
review reset remain separate stages. No provider call was made during this import.
