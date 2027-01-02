# FR/IT content translation arbitration

The completed independent Luna review assessed all 562 prepared items, with
zero failures and zero orphan checkpoints. All findings were checked against
the exact German source, candidate translation, context and glossary.

| Outcome | Findings |
| --- | ---: |
| Retained | 412 |
| Rejected | 94 |
| Unresolved | 0 |

The retained findings consolidate into 369 complete field/language replacements.
Each selected replacement passes the strict source-format contract. The original
506 Luna findings and proposals remain unchanged in the review and workbook.
The workbook has been approved by ISQ (`Validation!C13 = Validé`).
Canonical application is recorded separately in the import audit.

## Decisions

- Correct grammar, missing translations, misplaced technical terms and glossary
  abbreviations where the glossary concept actually applies.
- Keep valid French collective nouns, Italian inflections and elisions. Reject
  capitalization changes and stylistic rewrites without a concrete defect.
- Keep `Operator` in spoken station-identification examples, and retain the
  technically appropriate `stazioni ripetitrici` and antenna feed-point impedance.
  Do not replace compound/contextual terms mechanically with generic entries.
- Correct the microwave-oven subject to French `qu’il génère`, not `qu’elles
  génèrent`. Retain plural I and Q components.
- Reject added backslashes and altered unit commands in Luna's proposals.
  Separately correct translated `\metro` commands to source `\meter` in the
  selected replacements. Localized words within `\text{...}` remain prose.
- Restore two altered Falstad simulation URLs exactly from German. Other links
  and all directive identities remain subject to strict validation.
- Preserve non-rendered comments and source-owned structure. Correct introduced
  emphasis without rewriting unrelated text or slide separators.
- Consolidate accepted findings on a shared field into one complete replacement,
  without competing versions or partial fragments.

## Human validation

Open `arbitration.xlsx`. The first sheet, `Validation`, provides the totals and
the global approval cell C13 (`Validé` or `À corriger`) with a comment field.
`Points examinés` summarizes consequential arbitration decisions. All 506
findings remain filterable in `Final validation`; original German/FR/IT texts
and Luna proposals are preserved, while `selected_correction` contains the
complete arbitrated replacement. Individual overrides require a reason.

After approval, consolidate human decisions, rerun the integrity checks and use
the established guarded candidate-import then reviewed-correction process.
No canonical body, review status, question, drawing or deployed site was changed
by this arbitration. No additional AI request was made.

The exact source report is retained as `luna-review.json`; decisions and hashes
are recorded in `arbitration-decisions.json` and `arbitration-manifest.json`.
The saved workbook was checked with the maintained importer: all original
finding identities, proposals and current values match, no decision remains
unresolved, and accepted replacements pass formatting validation. All 506 rows
and 18 columns were checked after export, with no truncation or cached Excel
errors. The rendering runtime stalled during preview generation; no visual
preview is claimed.

Image/TeX corrections, EB203 and AC516 indepth decisions remain separate and on
hold. Runtime home-page translation, publication and review-branch recreation
are also subsequent operations.
