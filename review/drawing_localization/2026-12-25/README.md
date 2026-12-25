# Drawing localization — 25 December 2026

## Scope and decision

The accepted German import `review/source_imports/2026-12-23/german-source-import.json`
freezes source commit `e51a39799229b089861d88ab49173d47dbcd2b47`.
Its scoped extractor identifies exactly one changed TeX drawing: **1113**
(`dr_69da6883c65d`). The three visible German labels are unchanged.
The source update enlarges labels/formulas and replaces fraction presentation
with `\dfrac`. No new translation or provider call is needed.

`reviewed-translations.csv` preserves the existing French and Italian labels.
The maintained importer reconstructs both localized TeX files from the new
German source. Only the three approved text fragments differ from German;
all mathematics, coordinates and presentation options remain identical.

## Evidence and verification

- `baseline.json`: clean canonical recovery commit and original drawing hashes.
- `candidates.csv`: extraction scoped by the accepted German import.
- `reviewed-translations.csv`: exact existing localized label mappings.
- `special-compounds.csv`: empty input; no special compound handling needed.
- `dry-run.json`: expected output reconstructed using the maintained validator,
  independently compared with the German file plus three exact substitutions.
- `import.json`: maintained importer output, one FR and one IT TeX file.
- `structure-validation.json`: two localized files checked, zero issues.
- `render.json`: scoped maintained SVG renderer result.
- `verification.json`: final hashes, unchanged German assets and scope checks.

Tools used: `extract_drawing_tex_translation_candidates.py`,
`import_drawing_tex_translations.py`,
`validate_localized_drawing_tex_structure.py`,
`render_localized_drawing_svgs.py` and `prepare_drawing_svg_review.py`.
Pass the dated CSV/report inputs explicitly and scope rendering to
`canonical/drawings/dr_69da6883c65d`, languages `fr` and `it`.
The importer writes directly; its expected output was validated before execution.

The renderer ran with `--force --no-copy-review`. A runtime wrapper only redirects
its temporary compilation directories into the orchestrator scratch directory;
no renderer code was changed. The initial render completed both SVGs but failed
while recording an out-of-repository log path. It was rerun with a supported
repository-relative log destination; the final report records the completed run.

Agent visual inspection of DE/FR/IT previews found readable labels, no overlap
and consistent formulas/layout. Human visual approval is not implied.
A local drawing-review export is refreshed separately; no release publication
or review-branch refresh is part of this operation.

## New photo 1010

`ph_e82e83123664/1010.de.png` is a Maidenhead locator map. Its raster includes
locator codes and geographical names in multiple local languages (including
Schweiz/Suisse/Svizzera/Svizra). It is not a German-labelled TeX drawing.
Keep the shared image unchanged. The French and Italian descriptions were
already integrated through the approved content translation workflow.
