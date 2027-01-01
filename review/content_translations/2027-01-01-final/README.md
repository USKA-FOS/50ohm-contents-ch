# Final frozen-source translation preparation

The applied German import is
`review/source_imports/2027-01-01-final/german-source-import.json`, from frozen
publication source `df833f1490150020648c1a26252191dcdc1fa832`. Use that applied
audit as the translation scope; do not select an evolving review branch or all
canonical content. Question translation is excluded. BD211 publication overrides
are already applied in DE/FR/IT and must remain in the source used for translation.

The maintained extractor selects 283 imported content/media objects and eight
curriculum nodes, then splits the actual text into bounded translation units:

| Language | Units | Batches (5 items / 7,000 characters) | German source characters |
| --- | ---: | ---: | ---: |
| FR | 854 | 251 | 809,219 |
| IT | 851 | 250 | 809,165 |

Units include HTML text segments/accessibility labels and split long Markdown;
they are not a count of new pages. `preparation.json` records exact unit IDs,
field keys and sizes. The maximum prepared-unit size is 12,000 characters. This
is read-only preparation: no provider calls, target application or review claim.

Follow the established sequence: glossary/prompt checks, DeepSeek translation,
deterministic validation, independent Luna review, arbitration, human decisions,
then guarded canonical application. Retain the explicit French rule
`Vorlesung` → `cours`, not `cours magistral`.

Separate scopes not covered by those canonical text-unit totals:

- Seven changed/new TeX drawings. The maintained extractor's 19 text candidates
  across six drawings are in
  `review/drawing_tex_translations/2027-01-01-final/candidates.csv`. Drawing 10107
  has no extracted translatable text; verify its rendered asset nonetheless.
  Descriptions are covered by the ordinary canonical translation scope.
- FR/IT runtime home-page templates: align new German home-page text, layout,
  carousel/credits and links. The generic canonical extractor does not include
  these external runtime templates. Do not declare them translated because the
  canonical batch finished.
- FR/IT `morse_play_label` values before fresh review initialization.
- Final deterministic marker/anchor audit, including the retained seven-case
  checklist; final legal/general-page and image review remains required.

Keep question-pool/generated metadata from the same current snapshot when the
translated sites are built. Publication, review-branch recreation and workflow
database reset are separate steps; this preparation authorizes none of them.
