# Approved FR/IT content integration — 25 December 2026

Frozen German source: `715e51029c79c02140537ccc2bd4cbf01ff9262a`.
ISQ approved the arbitration and explicitly deferred the cosmetic malformed
HTML fragment in infos.html to the next source synchronization. The original
open workbook remains unchanged; its exact bytes are in human_decisions.xlsx.
The two pending language rows become Rejected in review_validated.xlsx.

The maintained two-layer import was applied on a clean integration worktree:
first reconstruct all 508 FR / 507 IT candidate units, then guarded dry-run/apply
of the approved review corrections. One accepted row only changed an internal
comment and its selected correction was already identical to the candidate.
The importer correctly refused this no-op. It was classified as Rejected in
the derivative importer workbook without changing any approved output text.
Original human approvals remain preserved. Effective importer decisions are
164 retained findings and 23 rejected, consolidated into 156 actual corrections.

Checks: all 605 complete reviewed fields verified against approved final values
(303 FR / 302 IT); zero hard source-format errors. German and nontext media files
are unchanged. All changes are restricted to selected target payloads and their
FR/IT metadata. Edition JSON differences are limited to selected title/abstract
leaves (8 per language). Canonical model: 2,370 objects, zero errors and warnings.
The four drawing descriptions 668/744/745/10106 are complete through the normal
pipeline; description-translation-completion.json closes their deferred queue.
No drawing TeX/SVG, question-pool content or glossary is modified by this import.

The remaining German source defect is recorded in deferred-source-issue.json.
Do not invent a missing href or repair only the translations. Check the next
German source revision and translate its correction normally. The two excluded
extra-content changes (Morse label/reset and carousel-image credits) remain
separate from this canonical-object translation import.

Candidate validation/apply, review dry-run/apply, full-field verification,
metadata checks and model validation are recorded in this directory. Local
recovery reference: before-approved-content-715e51029-20261225.
A generic LibreOffice lock ignore prevents the currently open review workbook's
ephemeral lock file from becoming project content or dirtying build provenance.
The actual workbook is tracked and preserved.
