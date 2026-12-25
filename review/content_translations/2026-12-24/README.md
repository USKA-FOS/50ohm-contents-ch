# Scoped content translation — 24 December 2026

This preparation uses the accepted 23 December German import, frozen source
`e51a39799229b089861d88ab49173d47dbcd2b47`. Later `review/de/main` changes are
not included; keep their future import separate. Approved FR/IT translations
were imported on 25 December; German source text remains unchanged.

The applied source-import audit selects 445 objects and 42 structure nodes.
Only eligible text is extracted: no questions or drawing TeX. The existing
pipeline derives 703 FR units and 702 IT units, 216 planned batches each.
These are derived text units, not new documents. All 42 selected title/abstract
nodes are now covered even though FR/IT edition files already exist. The tool's
scoped-node extraction fix passed 23 regression tests and is recorded in
`preparation.json`. Drawing `1113` is handled separately in `review/drawing_localization/2026-12-25/`.

## 1. Independent translations

Use the previous content settings explicitly: DeepSeek v3.2, five items, 7,000
batch characters, 12,000 source characters per derived unit, temperature 0.1.
These provider commands are launched by the operator. They write candidates,
checkpoints and raw responses, never canonical files. Do not add `--apply`.

### FR

```bash
pushd /home/jjcarron/proj/50-Ohms/ham-translator >/dev/null
pushd 50ohm-ai-translation-tool >/dev/null
uv run --locked python -m question_pipeline.run_canonical_content_translation \
  --config config/local.toml \
  --task-id content-fr-e51a39799-20261224-deepseek-v3.2-v1 \
  --canonical-root ../50ohm-contents-ch/canonical \
  --source-import-audit ../50ohm-contents-ch/review/source_imports/2026-12-23/german-source-import.json \
  --source-language de --target-language fr \
  --model deepseek/deepseek-v3.2 \
  --max-batch-items 5 --max-batch-chars 7000 \
  --max-unit-source-chars 12000 --temperature 0.1
popd >/dev/null
popd >/dev/null
```

### IT

```bash
pushd /home/jjcarron/proj/50-Ohms/ham-translator >/dev/null
pushd 50ohm-ai-translation-tool >/dev/null
uv run --locked python -m question_pipeline.run_canonical_content_translation \
  --config config/local.toml \
  --task-id content-it-e51a39799-20261224-deepseek-v3.2-v1 \
  --canonical-root ../50ohm-contents-ch/canonical \
  --source-import-audit ../50ohm-contents-ch/review/source_imports/2026-12-23/german-source-import.json \
  --source-language de --target-language it \
  --model deepseek/deepseek-v3.2 \
  --max-batch-items 5 --max-batch-chars 7000 \
  --max-unit-source-chars 12000 --temperature 0.1
popd >/dev/null
popd >/dev/null
```

Both languages may run in separate terminals. Identical commands resume
persisted accepted units; retain failed/raw responses too. A new source, glossary,
model, prompt or settings requires a new task id. Candidate runs are under
`50ohm-ai-translation-tool/work/ai_output/runs/<task>/`.

## 2. Independent candidate review

After both translations complete, run Luna against these candidate directories,
using the previous content-review limits (three items, 7,000 batch characters):

```bash
pushd /home/jjcarron/proj/50-Ohms/ham-translator >/dev/null
pushd 50ohm-ai-translation-tool >/dev/null
uv run --locked python -m question_pipeline.run_canonical_content_review \
  --config config/local.toml \
  --task-id content-review-e51a39799-20261224-luna-filtered-v1 \
  --canonical-root ../50ohm-contents-ch/canonical \
  --translation-run-fr work/ai_output/runs/content-fr-e51a39799-20261224-deepseek-v3.2-v1 \
  --translation-run-it work/ai_output/runs/content-it-e51a39799-20261224-deepseek-v3.2-v1 \
  --model openai/gpt-5.6-luna --batch-size 3 --max-batch-chars 7000 \
  --output work/ai_output/content_review/content-review-e51a39799-20261224-luna-filtered-v1/review.json
popd >/dev/null
popd >/dev/null
```

## 3. Arbitration and human validation

Arbitration is prepared on 25 December: see [the arbitration report](ARBITRATION.md)
and `arbitration.xlsx`. Luna assessed all 505 items without failures after the
operator resumed with batch size 1. Codex retained 576 findings (509 consolidated
field/language replacements), rejected 58, and left two FR/IT rows concerning
compressor terminology for human decision. ISQ subsequently rejected both
proposals, keeping modulation; the validated import is complete. See IMPORT.md.
The decisions and input hashes are recorded in `arbitration-decisions.json` and
`arbitration-manifest.json`. Do not rerun workbook preparation over human edits.

Codex checks every finding against German, the glossary and deterministic
format/technical evidence. Preserve complete provider responses and original
workbooks. The existing arbitration command prepares the human decision workbook:

```bash
pushd /home/jjcarron/proj/50-Ohms/ham-translator >/dev/null
pushd 50ohm-ai-translation-tool >/dev/null
uv run --locked python -m question_pipeline.arbitrate_canonical_content_review \
  --config config/local.toml --canonical-root ../50ohm-contents-ch/canonical \
  --translation-run-fr work/ai_output/runs/content-fr-e51a39799-20261224-deepseek-v3.2-v1 \
  --translation-run-it work/ai_output/runs/content-it-e51a39799-20261224-deepseek-v3.2-v1 \
  --review work/ai_output/content_review/content-review-e51a39799-20261224-luna-filtered-v1/review.json \
  --output ../50ohm-contents-ch/review/content_translations/2026-12-24/arbitration.xlsx
popd >/dev/null
popd >/dev/null
```

The command performs deterministic integrity checks and workbook preparation;
it does not replace Codex's semantic arbitration or the operator's validation.
Do not create a validated workbook by copying an undecided workbook. The operator
must approve the actual decisions before the apply stage.

## 4. Guarded canonical import after approval

Only after validation, archive the final workbook as `review_validated.xlsx`
alongside this preparation. Capture a clean canonical baseline and recovery tag.
Run the exact accepted inputs without `--apply` first:

```bash
pushd /home/jjcarron/proj/50-Ohms/ham-translator >/dev/null
pushd 50ohm-ai-translation-tool >/dev/null
uv run --locked python -m question_pipeline.apply_canonical_content_review \
  --canonical-root ../50ohm-contents-ch/canonical \
  --translation-run-fr work/ai_output/runs/content-fr-e51a39799-20261224-deepseek-v3.2-v1 \
  --translation-run-it work/ai_output/runs/content-it-e51a39799-20261224-deepseek-v3.2-v1 \
  --review work/ai_output/content_review/content-review-e51a39799-20261224-luna-filtered-v1/review.json \
  --workbook ../50ohm-contents-ch/review/content_translations/2026-12-24/review_validated.xlsx \
  --audit-output ../50ohm-contents-ch/review/content_translations/2026-12-24/import-dry-run.json
popd >/dev/null
popd >/dev/null
```

Inspect that dry run and resolve any stale-source, missing-target or structural
conflict. Then rerun the same accepted command with `--apply`, replacing the audit
output filename by `import-applied.json`. Validate canonical/format/technical
consistency and commit the accepted translations with their audit before builds.
Do not overwrite a prior accepted audit or unrelated human changes.

This phase creates no release or FR/IT review export. Drawing-label translation,
SVG generation, the later German delta and site/review publication follow the
separate agreed stages. The complete synchronization plan remains
`docs/CONTENT_ALIGNMENT_TRANSLATION_REVIEW_PLAN.md`.

## Human validation — 25 December 2026

ISQ rejected both open compressor terminology proposals and explicitly confirmed
keeping modulation in French and Italian. The remaining arbitration decisions
are approved for canonical import. The exact operator workbook is preserved in
`human_decisions.xlsx`; `review_validated.xlsx` consolidates those choices into
the importer sheet. Final decisions: 576 retained findings, 60 rejected, none
unresolved. `human-validation.json` records the authorization and input hashes.

Import sequence: validate and stage all accepted candidate units, commit that
baseline, then dry-run and apply the reviewed field corrections with the existing
guarded importer. German and media remain unchanged; drawing 1113 follows the
separate TeX workflow. No release or review-branch reset is included.

## Imported and verified — 25 December 2026

The approved candidate layer (703 FR / 702 IT units) and 509 consolidated
complete-field corrections are integrated. The five hundred and nine field
corrections correspond to 576 retained findings; 60 findings were rejected.
All 1,031 complete review fields match the approved final values. Source-format
hard checks report no errors in this scope. The canonical model has 2,369
objects, zero errors and zero warnings. German text, drawings, image assets,
question pool and glossary are unchanged. Structure changes are limited to the
selected title/abstract fields (44 FR / 46 IT leaf values). Modulation is retained
in both languages. See verification.json and metadata-verification.json.

Drawing 1113 is now handled by the separate TeX workflow documented in
`review/drawing_localization/2026-12-25/`. No site build, review
reset, deployment, release tag or remote publication is included in this import.
