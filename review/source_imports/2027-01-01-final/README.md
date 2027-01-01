# Frozen German public-beta source import

Source: `release/v1.0.0-beta.1-de`, frozen commit
`df833f1490150020648c1a26252191dcdc1fa832` (31 December 2026, 18:47:58 CET).
This is the source branch selected by ISQ for final synchronization, not a later
`review/de/main` tip. Retrieval time, source archive hash and canonical baseline
are recorded in the decision manifest and orchestration recovery record.

The maintained importer accepted 348 of 352 candidates. Four explicit
`keep_canonical` decisions preserve the approved 30 December question corrections:
the retired AA106 solution stays absent, AD426's solution and decibel slide keep
13 dB / 20 W, and the decibel section keeps its two-exercise count. The source
still contains the obsolete solution/calculations. These are retained exceptions,
not unresolved merge conflicts or silently overwritten source changes.

All other imported German family payloads match the frozen source byte for byte.
The canonical has 2,377 objects, zero validation errors and zero warnings. Target
text/media approvals were invalidated by the existing importer where required;
this import is not approval of the remaining French/Italian translations.
The effective selection contains 283 content/media objects and eight curriculum
nodes, before separating TeX/SVG processing from text translation.

Evidence:

- `source-dry-run.json`: full comparison and HTML alignment checks.
- `operator-decisions.json` and `source-review.xlsx`: import/retention decisions.
- `german-source-import.json`: actual applied scope and review transitions.
- `verification.json` and `model-validation.json`: source equality, preserved
  local exceptions, absent AA106 solution and canonical validation.

HTML alignment accepts translated accessibility/presentation attributes only.
Translations of unchanged source attributes are retained; changed source labels
remain for translation. Script bodies and functional attributes remain protected.

Question presentation files, runtime extra content and publication-specific
overrides are audited separately: the incremental family importer does not own
them. In particular, retain the AI307 rename rather than restoring duplicate
EI303. EI305/EI306 metadata are now imported in the question-pool's matching
presentation-update audit. BD211 is handled by the separate
`review/question_updates/2027-01-01-bd211/` audit; its final generated-site check
remains required. No site publication, review reset or provider call is performed
by this import.
