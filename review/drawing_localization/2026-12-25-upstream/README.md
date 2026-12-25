# Direct drawing localization — 25 December 2026

## Scope and authorization

ISQ authorized direct FR/IT translations of the trivial drawing labels and
canonical integration independently of the description translation pipeline.
The five German objects were imported through the maintained scoped importer
from frozen commit `715e51029c79c02140537ccc2bd4cbf01ff9262a`.
See `review/source_imports/2026-12-25-drawings/` for the applied import audit,
review workbook and the four deferred description translations.
No source sections, slides, static pages or structures were imported.

| Drawing | Change | Localized labels |
|---|---|---|
| 648 | Correct input/output frequencies | Existing approved FR/IT retained exactly; only f1/f2 values change |
| 668 | DL1FLO becomes HB9ARK | Remote → À distance / Remota; Internet and callsign preserved |
| 744 | TV becomes DAB+ radio, 174–230 MHz | Radio and DAB+ in both target languages |
| 745 | Radio interference: 21.2 MHz and 106 MHz | Radio retained, UKW → FM in FR/IT |
| 10106 | New right-hand three-finger rule | Pouce / Pollice; Index / Indice; Majeur (vers l’observateur) / Medio (verso l’osservatore) |

The German files are imported unchanged. Mathematical symbols, figures,
coordinates, styling and line breaks remain those of the German TeX.
No AI-provider request or glossary modification was made.

## Deterministic preparation and validation

`candidates-extracted.csv` contains all 17 extracted candidates from the scoped
applied source-import audit. `candidates.csv` selects the four simple drawings;
`reviewed-translations.csv` records direct translations and unchanged technical
labels. The maintained importer and structural validator handle these eight
localized files, with expected output reconstructed before writing.
`special-compounds.csv` is an empty explicit input.

Drawing 648 is intentionally separate: the generic reinserter does not preserve
its complex nested formatting and protected-token placement. No such generic
output was applied to this drawing. `prepare_648.py` reuses the approved
5 October exact-fragment helper, adapting the new source frequency assignments.
Both outputs were validated before writing against the pre-operation localized
files with only the two explicit frequency substitutions. See
`648-validation.json`. This preserves all existing translated wording, spacing,
line breaks, bold text and mathematical fragments.

`dry-run.json`, `label-import.json` and `structure-validation.json` record the
simple import; `render.json` records the ten scoped SVG compilations.
`verification.json` records source equality, scope, unchanged target descriptions,
final hashes and model/visual checks.
Temporary compilation and preview artifacts stay under orchestrator scratch;
the maintained renderer itself is unchanged.

## Description pipeline remains pending

The changed/new descriptions **668, 744, 745, 10106** are not translated here.
Existing target descriptions are byte-identical; new 10106 target descriptions
remain absent. Their German descriptions are imported so the objects match the
source. Do not infer translation completion from FR/IT SVG availability.
Carry `review/source_imports/2026-12-25-drawings/pending-descriptions.json` into
the next content translation preparation. It must not be lost because the next
source comparison already sees these German assets as synchronized.

The updated local drawing-review export is a preview, not a release publication.
No site/PDF build, review-branch change, full content import or deployment is
included in this operation. Human visual review remains distinct from the
agent's visual inspection.
