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

## Independent Luna review

Offline verification on 1 January confirmed all 854 FR and 851 IT units are
present exactly once and pass strict source-format validation. Neither run
applied content to canonical. Reconstructing split fields produces 562 review
items. Nine fields have only one target-language candidate; the review checks
the available language, without inventing a missing translation. There are no
unmatched source fields or incomplete chunk groups.

Use the last successful review settings: `openai/gpt-5.6-luna`, one item per
batch and 7,000 characters. The character ceiling does not split a single long
item. Glossary filtering and the static system prompt remain enabled. From
`50ohm-ai-translation-tool`, run:

```bash
uv run --locked python -m question_pipeline.run_canonical_content_review \
  --config config/local.toml \
  --task-id content-review-df833f149-20270101-luna-v1 \
  --canonical-root ../50ohm-contents-ch/canonical \
  --translation-run-fr work/ai_output/runs/content-fr-df833f149-20270101-deepseek-v3.2-v1 \
  --translation-run-it work/ai_output/runs/content-it-df833f149-20270101-deepseek-v3.2-v1 \
  --model openai/gpt-5.6-luna \
  --batch-size 1 --max-batch-chars 7000 \
  --output work/ai_output/content_review/content-review-df833f149-20270101-luna-v1/review.json
```

This reviews candidate outputs against current German source without changing
canonical. Restart the exact command after interruption to reuse accepted
review checkpoints. Completion requires 562 assessed items and zero failures;
then perform arbitration and human approval before guarded canonical import.
No Luna call was made during preparation. Image decisions are settled: EB203 and AC516 indepth remain unchanged.
Seven scoped drawings are localized separately in the drawing review audit.

Luna has now completed 562/562 items without failure. The semantic arbitration
is in `ARBITRATION.md` and `arbitration.xlsx`: 412 retained findings, 94 rejected,
369 consolidated field replacements, no unresolved findings. Human validation is recorded in `arbitration.xlsx` (`Validation!C13 = Validé`).
Canonical application is tracked by the subsequent applied import audits.

## Applied release preparation — 2 January 2027

Human approval is confirmed (`Validation!C13 = Validé`). The guarded candidate
imports and 369 consolidated review corrections are applied and audited in
`applied-fr.json`, `applied-it.json` and `review-applied.json`. Six historical
translated directive anchors are restored in `final-marker-repairs.json`; the
final directive audit has zero findings across 2,310 language pairs. Runtime
home-page text and Morse labels are aligned in
`runtime-landing-translations.json`. No review branches or databases are reset.
