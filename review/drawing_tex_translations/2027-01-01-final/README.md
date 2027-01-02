# Final frozen-source drawing scope

German TeX/SVG payloads are imported from publication commit
`df833f1490150020648c1a26252191dcdc1fa832`.

| Drawing | Source change | Extracted text candidates |
| --- | --- | ---: |
| 342 | Modified | 1 |
| 1082 | Modified | 6 |
| 1130 | Modified | 2 |
| 10102 | Modified | 3 |
| 10107 | Added | 0 |
| 10108 | Added | 3 |
| 10109 | Added | 4 |

`candidates.csv` is produced by the maintained TeX candidate extractor using the
applied source-import audit. FR/IT localization and SVG regeneration for the release are recorded in
`label-translations.json` and `render.json`. Review the candidates with their full TeX context before
selection: mathematical symbols, circuit identifiers and quantities are protected.
Descriptions follow the ordinary content translation pipeline separately.
Verify source TeX/SVG correspondence and resulting target SVGs visually; zero
extracted text candidates is not proof of an automatically validated graphic.

## Release localization — 2 January 2027

All seven drawings now have FR/IT TeX and SVG assets (14 localized variants).
Exact label substitutions are recorded in `label-translations.json`. Formulas,
quantities and geometry remain those of the frozen German source. Drawing 10107
contains no visible text and keeps the same geometry in all languages.
`compilation.log` records all 14 successful compilations; its final reporting
path error occurred after SVG writes. A subsequent successful maintained-renderer
verification is recorded in `render.json` (14 up-to-date outputs, zero failures).
Descriptions use the separately approved content translation import.
