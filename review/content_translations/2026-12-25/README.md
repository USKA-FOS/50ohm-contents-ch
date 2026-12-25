# Content translation delta — 25 December 2026

The German delta is imported from frozen source
`715e51029c79c02140537ccc2bd4cbf01ff9262a`. The combined applied-import selection
in `translation-scope.json` includes 38 sections, 13 slide files, 3 static HTML
payloads, changed text in 4 edition structures (8 selected nodes), and the four
deferred drawing descriptions (668, 744, 745, 10106).
The scope is the union of two actual applied import audits pinned by SHA-256;
it is a derived translation selector, not a third source-import operation.
German drawing labels/TeX/SVG and question-pool content are excluded.

Offline preparation: **508 FR units, 507 IT units**, 120 planned batches per
language, respectively 211,632 / 211,604 source characters. Segmentation and HTML
slots mean unit counts are not document counts. The one-unit language difference
comes from source/target segment alignment; each language's actual inventory is
recorded independently in `preparation.json`.
No provider run or canonical target translation was performed during preparation.
New task IDs avoid reusing the previous source cache. Do not add `--apply` to
translation commands before the usual review and explicit human approval.

The extra-content Morse label and carousel-image/credit changes are outside this
canonical-object pipeline; see the source-import README. No claim is made that
those resources are already synchronized.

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
  --task-id content-fr-715e51029-20261225-deepseek-v3.2-v1 \
  --canonical-root ../50ohm-contents-ch/canonical \
  --source-import-audit ../50ohm-contents-ch/review/content_translations/2026-12-25/translation-scope.json \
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
  --task-id content-it-715e51029-20261225-deepseek-v3.2-v1 \
  --canonical-root ../50ohm-contents-ch/canonical \
  --source-import-audit ../50ohm-contents-ch/review/content_translations/2026-12-25/translation-scope.json \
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

## 2. Independent review after both translations finish

Use the last successful Luna settings: one item per request (the preceding run
finished after resuming with batch size 1), maximum 7,000 batch characters.
The model is `openai/gpt-5.6-luna`; the maintained command uses temperature 0.0.
Do not review old canonical targets instead of these candidate run directories.

```bash
pushd /home/jjcarron/proj/50-Ohms/ham-translator >/dev/null
pushd 50ohm-ai-translation-tool >/dev/null
uv run --locked python -m question_pipeline.run_canonical_content_review \
  --config config/local.toml \
  --task-id content-review-715e51029-20261225-luna-filtered-v1 \
  --canonical-root ../50ohm-contents-ch/canonical \
  --translation-run-fr work/ai_output/runs/content-fr-715e51029-20261225-deepseek-v3.2-v1 \
  --translation-run-it work/ai_output/runs/content-it-715e51029-20261225-deepseek-v3.2-v1 \
  --model openai/gpt-5.6-luna --batch-size 1 --max-batch-chars 7000 \
  --output work/ai_output/content_review/content-review-715e51029-20261225-luna-filtered-v1/review.json
popd >/dev/null
popd >/dev/null
```

## 3. Codex arbitration

After complete review/checkpoints are verified, Codex examines each finding
against German, the glossary, technical data and formatting. The maintained
`question_pipeline.arbitrate_canonical_content_review` prepares the workbook;
its deterministic triage is not semantic arbitration. Produce `arbitration.xlsx`
and a manifest here, retain complete fields, and submit only unresolved cases
with explanations. Do not overwrite subsequent operator edits.

## 4. Human validation

ISQ validates the workbook. Preserve the exact operator input and consolidate
its approved choices in `review_validated.xlsx`, with hashes and zero unresolved
decisions. No canonical translation apply is authorized by the provider output
alone. The prior modulation decisions remain contextual, not a global rewrite.

## 5. Guarded canonical integration

After explicit approval, follow the verified two-layer import used on 25 December
(`review/content_translations/2026-12-24/IMPORT.md`): validate every accepted
candidate/checkpoint against this frozen source, reconstruct the accepted base
translations in a clean committed canonical worktree, then run
`question_pipeline.apply_canonical_content_review` without `--apply`, inspect
its audit, and apply only those identical approved inputs with `--apply`.
Archive input hashes, decision evidence, candidate apply, dry-run/apply audits,
model/format validation and primary-checkout reconciliation here. Commit the
accepted targets and audits. Do not bypass the candidate reconstruction layer
or apply review corrections directly to old target text. Preserve unrelated
Morse-reset documentation edits. Site/review/PDF publications are separate.

## Current review status

Both translations and Luna review are complete and verified: FR 508/508,
IT 507/507, Luna 303/303, zero failures. Codex arbitration is in `ARBITRATION.md`
and `arbitration.xlsx`: 165 retained findings consolidated into 157 full-field
corrections, 20 rejected, 2 language rows concerning one malformed source-HTML
fragment left for ISQ. No target import has been performed. Preserve human
edits to the delivered workbook; do not regenerate it over their decisions.

## Human approval and source-issue deferral

ISQ approved integration and requested commit/push followed by a complete local
intermediate release. The cosmetic malformed HTML fragment is deliberately
deferred; ISQ will report it and it must be checked at the next synchronization.
The two pending rows are consolidated as Rejected in review_validated.xlsx.
Final decisions: 165 retained findings, 22 rejected, zero unresolved decisions.
The exact open operator workbook is preserved as human_decisions.xlsx and was
not modified in place. Authorization and hashes are in human-validation.json;
the German source follow-up is recorded in deferred-source-issue.json.

The approved canonical integration is complete; see IMPORT.md and final-import-verification.json. The four deferred drawing descriptions are translated. A no-op comment-only finding was omitted without changing approved output. The original workbook remains preserved.
