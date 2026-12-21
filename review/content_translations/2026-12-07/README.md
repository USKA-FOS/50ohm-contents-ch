# Content translation campaign — 7 December 2026

## Scope and integration policy

Translate only the accepted German source import
`review/source_imports/2026-12-06/german-source-import.json` from source
`f125dc9286b70649ca5be0f3a1a6494d85d2f3be`. The 23 preserved local corrections
are excluded. Later upstream changes have not been imported and are not silently
added to this campaign. Questions and generator code are outside scope.

The preparation manifest records the audit hash, source-payload hashes, glossary
and prompt hashes, tool revisions, selection counts and settings. The imported
canonical is currently uncommitted; candidate generation is read-only and must
not be described as running against a committed canonical snapshot.

ISQ requests a clean integration PR at the end. After arbitration and human
validation, create a separate integration branch targeting
`design/object-centric-canonical`. Commit the reviewed German import and its
audits there before guarded translation application. Apply only validated
translations on that branch with the existing review importer, archive decisions
and audits, validate and open a focused PR. Do not commit/push these changes
directly to the target branch, include unrelated dirty files or merge the PR
without an instruction. Keep substantive commits separate from unrelated style
or documentation cleanup. The separate German-source PR76 remains independent.

## Confirmed parameters and preflight

- Translation: `deepseek/deepseek-v3.2`, independent FR and IT runs.
- Batches: at most 5 items, 7000 source characters per batch where possible.
- Derived source-unit ceiling: 12000 characters. Existing batching isolates a
  larger unit rather than breaking its structure: 12 singleton batches per
  language exceed 7000 characters; largest unit is 11200 characters.
- FR: 464 units, 162 batches; IT: 463 units, 161 batches.
- Scope: 230 object IDs and one structure-node ID. These are selection IDs,
  not a promise that every selected object has generic translatable text.
- Independent review: `openai/gpt-5.6-luna`, batches of 3, 7000 characters.
- Historical reports do not record temperature. Proposed translation temperature
  is explicitly 0.1, confirmed by the operator launching both commands. The existing generic-content
  provider caller sends no explicit reasoning parameter; do not describe that
  as a guaranteed provider-side disabled-reasoning mode.

## 1. Candidate translation — operator launch

Run each block in a separate terminal; the languages are independent and may
run in parallel. The temperature is confirmed as 0.1. These
commands do not apply any translation to canonical. All provider responses and
checkpoints must be retained in the named task directories.

```bash
pushd /home/jjcarron/proj/50-Ohms/ham-translator >/dev/null
pushd 50ohm-ai-translation-tool >/dev/null
uv run --locked python -m question_pipeline.run_canonical_content_translation \
  --config config/local.toml \
  --task-id content-fr-f125dc928-20261207-deepseek-v3.2-v1 \
  --canonical-root ../50ohm-contents-ch/canonical \
  --source-import-audit ../50ohm-contents-ch/review/source_imports/2026-12-06/german-source-import.json \
  --source-language de --target-language fr \
  --model deepseek/deepseek-v3.2 \
  --max-batch-items 5 --max-batch-chars 7000 \
  --max-unit-source-chars 12000 --temperature 0.1
popd >/dev/null
popd >/dev/null
```

```bash
pushd /home/jjcarron/proj/50-Ohms/ham-translator >/dev/null
pushd 50ohm-ai-translation-tool >/dev/null
uv run --locked python -m question_pipeline.run_canonical_content_translation \
  --config config/local.toml \
  --task-id content-it-f125dc928-20261207-deepseek-v3.2-v1 \
  --canonical-root ../50ohm-contents-ch/canonical \
  --source-import-audit ../50ohm-contents-ch/review/source_imports/2026-12-06/german-source-import.json \
  --source-language de --target-language it \
  --model deepseek/deepseek-v3.2 \
  --max-batch-items 5 --max-batch-chars 7000 \
  --max-unit-source-chars 12000 --temperature 0.1
popd >/dev/null
popd >/dev/null
```

The task identifiers are new. A repeated identical command resumes its existing
checkpoints; if source, glossary, prompt or settings change, use a new task ID.
The fixed import audit, not moving branch status or a manual list, controls scope.

## 2. Deterministic checks and independent review

Inspect completed reports and rejected responses first. Validate fidelity to
German technical expressions, numbers, units, DARCdown/Markdown/HTML, comments,
quotes, emphasis, links, references and complete-field output. Explain or resolve
hard failures before review/import; do not bypass guards to force acceptance.

After both runs finish, review their candidate directories, not the still-old
canonical FR/IT text. The operator launches the existing Luna command with
`--model openai/gpt-5.6-luna --batch-size 3 --max-batch-chars 7000`, using
`work/ai_output/runs/content-fr-f125dc928-20261207-deepseek-v3.2-v1` and the
corresponding IT run. Exact review command will be supplied after candidate
completeness checks. It remains read-only for canonical.

### Luna launch after translation completion

Verified FR464/464 and IT463/463 checkpoints, with no canonical application.
Review inventory:276items,222batches with3items/7000characters;one field has
only one supplied target language and is reviewed for that available language.

```bash
pushd /home/jjcarron/proj/50-Ohms/ham-translator >/dev/null
pushd 50ohm-ai-translation-tool >/dev/null
uv run --locked python -m question_pipeline.run_canonical_content_review \
  --config config/local.toml \
  --task-id content-review-f125dc928-20261207-luna-filtered-v1 \
  --canonical-root ../50ohm-contents-ch/canonical \
  --translation-run-fr work/ai_output/runs/content-fr-f125dc928-20261207-deepseek-v3.2-v1 \
  --translation-run-it work/ai_output/runs/content-it-f125dc928-20261207-deepseek-v3.2-v1 \
  --model openai/gpt-5.6-luna \
  --batch-size 3 --max-batch-chars 7000 \
  --output work/ai_output/content_review/content-review-f125dc928-20261207-luna-filtered-v1/review.json
popd >/dev/null
popd >/dev/null
```

This is one independent review of both completed translation runs. It uses the
filtered glossary/static system prompt, internal temperature0.0 and the new
review task ID. No canonical write. Results:review.json,review.csv,review.xlsx,
with checkpoints and raw responses retained under state/. Repeating the exact
command resumes the same contract. Codex arbitration follows completion.

## 3. Arbitration and human validation

Use the existing canonical content-review arbitration tool and inspect every
finding bilingually. Reject fragments and unsupported changes, resolve clear
cases with rationale, and present the remaining conflicts in the established
readable Excel workbook. Human decisions precede canonical import. Preserve
complete approved reports/workbooks and all provider responses/checkpoints.

## 4. Drawings — separate existing workflow

The generic content translator handles ordinary text slots/descriptions, not
embedded visible labels in TeX. The accepted audit selects 11 changed drawings.
Read-only extraction produced 68 candidate fragments:
`work/content-alignment-2026-12-07/drawing_tex_translation_candidates.csv`.
These are extraction candidates, not 68 confirmed German phrases to translate.
Classify labels versus formulas/identifiers and reuse validated translations
where applicable. The existing drawing translation/review/import workflow must
preserve technical TeX structure and geometry. No TeX translation, SVG generation
or new render has yet occurred for this campaign.

## 5. Validated integration PR

After human validation, create the integration branch as described above. Use
the existing guarded import dry-run before apply on clean canonical paths.
Capture accepted content/drawing audits and validate the complete selected
scope. Include the import audit, only related guard fixes/tests, accepted target
payloads, media when approved, and concise current documentation. The PR must
explain source revision, imported scope, translations, human decisions,
verification and remaining limitations. No abandoned experiments, historical
ballast, generated caches, raw provider work directories or unrelated local
files belong in it. Do not publish release sites as part of this stage.

## Resume after the quotation-typography rejection

The first FR/IT attempts stopped on locale quote style: FR responses used
U+202F instead of U+00A0; an IT response kept straight quotation marks. The
content pipeline now normalizes existing balanced quote typography after raw
response persistence and before the unchanged strict source-format check. It
does not change quoted words, formulas, source formatting rules or the prompt.
The 77 targeted tests pass, including raw-before-normalization persistence and
continued rejection of added/unbalanced quotes.

Offline recovery from saved responses added 5 valid FR checkpoints and 2 IT
checkpoints, preserving all 10 previously accepted IT checkpoints. No provider
call or canonical write occurred during recovery. Raw response hashes were
verified unchanged; recovery reports are under each run's `reports/` directory.
Rerun the exact commands above with the same task IDs. Expected pending counts
are FR459 and IT451 unless further valid checkpoints have been created meanwhile.
A process already running has the previous Python code loaded: restart that
process before resuming. No deletion or task reset is required.

### Luna Check

pushd /home/jjcarron/proj/50-Ohms/ham-translator >/dev/null
pushd 50ohm-ai-translation-tool >/dev/null

uv run --locked python -m question_pipeline.run_canonical_content_review \
  --config config/local.toml \
  --task-id content-review-f125dc928-20261207-luna-filtered-v1 \
  --canonical-root ../50ohm-contents-ch/canonical \
  --translation-run-fr work/ai_output/runs/content-fr-f125dc928-20261207-deepseek-v3.2-v1 \
  --translation-run-it work/ai_output/runs/content-it-f125dc928-20261207-deepseek-v3.2-v1 \
  --model openai/gpt-5.6-luna \
  --batch-size 3 --max-batch-chars 7000 \
  --output work/ai_output/content_review/content-review-f125dc928-20261207-luna-filtered-v1/review.json

popd >/dev/null
popd >/dev/null