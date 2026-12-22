# German review-source import — 6 December 2026

Source: `f125dc9286b70649ca5be0f3a1a6494d85d2f3be` (`review/de/main`).
Previous accepted source: `8e5925e10df365fc226cc93562d9ed548061b5aa`.
Canonical baseline: `bb61575896861a77c5733e31015f4d5a5ec8ff7d`.
Recovery tag: `before-german-source-import-2026-12-06` (local).

ISQ authorized documenting the 23 local differences in German and importing all
remaining candidates. The full review workbook contains 254 rows, with 231
import decisions and 23 preservation decisions. The importer used the complete
source snapshot; no object-ID scope filter was used.

Result: 230 content/media objects and the HB curriculum structure imported,
including 12 new objects. No object removal. The 23 excluded objects retain all
pre-import files byte for byte. Post-import comparison finds only these 23
remaining differences, with no other incoming modeled changes. Validation has
zero errors and zero warnings.

The accepted manifest selects 230 translation objects and one structure node.
No translation, SVG regeneration, site build, deployment or real Git branch
merge has been performed. Existing FR/IT text/media remains in place; target
HTML skeleton and curriculum title alignment performed by the importer are
recorded and require translation in the next stage.

## Files

- `operator-decisions.json`: explicit scope, preservation decisions and overlap resolutions.
- `german-source-import.review.xlsx`: the exact decision workbook consumed by apply.
- `german-source-import.json`: accepted applied audit; downstream scope contains imported entries only.
- `post-import-verification.json`: full model validation, residual source differences and target-file changes.
- `upstream-orphan-AJ203.md`: source evidence from `contents/AJ203.md`, outside configured input families and not referenced in source content/TOC. It is not treated as a published solution. The active `contents/solutions/AJ203.md` was imported separately.

German handover for source reviewers:
`docs/GERMAN_CANONICAL_LOCAL_CORRECTIONS_2026-12-06.de.md`.

The upstream orphan is retained to account for every changed source path under
`contents/` and `toc/`, rather than silently losing an unmodeled file. Git source
identity and the recovery tag preserve the complete before/source snapshots.

## Archived preflight inventory

The [detailed alignment inventory](alignment-inventory.md) records the original
6 December comparison and applied scope. It was retained during primary-checkout
reconciliation; its statuses describe that dated operation, not current work.
