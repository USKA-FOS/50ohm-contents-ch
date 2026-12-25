# Content translation arbitration — 25 December 2026

Luna completed all 505 items with zero failures. The operator resumed the final
pending items with batch size 1 after the initial batch size 3; earlier accepted
results were preserved. The complete review has 636 findings.

## Decisions

- 576 findings retained, covering 509 distinct field/language replacements.
- 58 findings rejected as incorrect, unnecessary or without an actual replacement.
- 2 rows need one shared terminology decision for the compressor explanation (FR and IT).

All competing retained corrections to the same field are merged into one
complete replacement, repeated consistently in `selected_correction`. No merge
conflict or hard source-format error remains in retained corrections.

## Human validation

Open `arbitration.xlsx`. `Cas à décider` contains the two rows needing a choice.
Choose `Take_Proposal` to use the displayed proposal or `Rejected` to keep the
current field. For another formulation, choose `Custom` and provide it in
`Commentaire`. The choices will be consolidated into `Final validation` before
any import. Approve or amend the other Codex decisions as well; they are
proposals, not human-approved changes. All 636 original Luna proposals and full
source/current fields remain available in `Final validation`.

## Significant corrections to Luna's proposals

The arbitration preserves correct formulae, macro names, figure identifiers and
German mathematical indices. It repairs double-escaped formula copies only
when the original formula is recovered verbatim. It rejects the erroneous ERP
equation change, translating meter to mètre, I/Q components treated as hardware,
insulating materials called insulators, and literal glossary matches that change
technical meaning. Mittelanzapfung retains the central tap (point milieu / presa
centrale). Existing translated unit macro metro is restored to source meter in
affected retained fields. Added source-absent markup is removed through the
maintained normalization rules. Original provider responses are unchanged.

Glossary follow-up, without changing the glossary: Digital/digital versus
numérique; Relais/relè versus radio repeaters; generic Taste versus Morse keys;
Feed as a feed antenna; generic term matches inside technical compounds. These
are not additional automatic canonical changes.

## Traceability and remaining stages

`arbitration-decisions.json` records each decision, final replacement, source,
current and proposal hashes, and arbiter modifications. `arbitration-manifest.json`
pins source/canonical/tool/glossary state and the original review hash. The
original Luna review and raw responses remain in their task directory. The
three asymmetric HTML fields were examined separately and reflect existing
language-specific segments, not missing translation units.

Canonical files are unchanged. Drawing 1113 remains in the separate TeX-label
workflow. Human approval, guarded dry-run/import, builds and review-branch
initialization/reset remain subsequent authorized stages.
