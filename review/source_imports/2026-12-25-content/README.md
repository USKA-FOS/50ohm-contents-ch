# German content delta — 25 December 2026

Frozen source: `715e51029c79c02140537ccc2bd4cbf01ff9262a` on `review/de/main`.
This preparation follows the accepted German-source synchronization workflow;
no new provider run or publication is performed by this preparation.
The five drawings were integrated separately in `791a6f9c4` before this import.
Recovery reference: `before-content-delta-20261225`.

The maintained source importer dry-run reported 58 changed items, with no
blocking errors or ambiguities: 38 sections, 13 slide files, 3 static HTML
payloads, and 4 edition structures. The maintained review exporter produced
`source-review.xlsx`; all 58 German-source entries are accepted for import.
`german-source-import.json` records the applied operation. Source is imported,
not edited. The previous target Markdown stays unchanged; HTML target markup
and edition structure follow the maintained alignment logic pending translation.

`verification.json` and `model-validation.json` verify exact source payloads,
preserved drawing assets, preserved target Markdown and 2,370 valid canonical
objects, zero errors/warnings. The post-import dry-run in
`post-import-comparison.json` finds no remaining differences in the canonical
families and edition data handled by this importer at this frozen source.

## Translation selection

Use `review/content_translations/2026-12-25/translation-scope.json` rather than
only this audit: it combines this applied import with the four description
objects deferred by `review/source_imports/2026-12-25-drawings/`.
It is an explicit derived selection over actual applied audits, not a third
import. The descriptions for 668, 744, 745 and 10106 are included; drawing 648
is excluded because its description is unchanged. TeX/SVG are never translation
units in this content workflow. No provider run has been launched here.

## Extra content outside the canonical importer

The two German `generator_extra_content` differences are separate and are not
silently considered synchronized by this operation:

- `labels.json`: added `morse_play_label`. FR/IT values and post-reset functional
  checks remain in the existing issue #10/reset checklist.
- `templates/html/index.html`: hero01 becomes the first carousel image with
  credit HB9DWW/HB9ZGF/HB9UF; hero06 moves to the final position; the former
  hero01/DB8KN credit slide is removed. This is primarily image ordering/credits,
  not a DeepSeek content translation. Swiss templates/assets must be checked
  separately before publication.

The frozen source must not be confused with any later upstream tip. No source
fetch after `715e51029` is included, and no FR/IT review export, release or PDF
build is performed here.
