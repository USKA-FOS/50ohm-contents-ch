# Content alignment, translation and human-review integration plan

For the first public beta, the 29 December FRV–ISQ decisions set the current
source freeze, release identity and publication schedule. Follow the orchestrator
`docs/PUBLIC_BETA_PUBLICATION_PLAN_2027-01-08.md`: final source is FRV's frozen
publication branch, public release is `v1.0.0-beta.1`, protected deployment is
6 January and opening/fresh FR/IT reviews are 8 January. Earlier snapshot notes
below remain provenance, not the new release's publication authority.

**Current staged synchronization: German source through 23 December is imported
and validated on `sync/german-content-20261223`, from frozen source
`e51a39799229b089861d88ab49173d47dbcd2b47`.** Steps 1–4 are complete; this branch
has not been merged into the canonical working branch or published. FR/IT
translations have not been refreshed. See the
[accepted import and verification](../review/source_imports/2026-12-23/README.md).
ISQ's next stages are separate question-pool corrections, a German site and
image-review output for inspection, then assessment of actual translation needs.
No translation provider calls or builds are authorized by completion of this stage.

**Previously integrated baseline: the validated German content snapshot of
7 December and its FR/IT translations are integrated into
`design/object-centric-canonical`.** The frozen
German source is `1e9aae9ecc2a90c046c1b212e5f35e5cdb3c793b`. Drawing localization,
SVG validation and the December release were completed. The chapter Markdown
publication migration is also integrated; no later German content import is
implied by that structural change.

The next synchronization and translations are planned for the end of December.
After validation, recreate the FR/IT test review branches from final exports and
establish new dated baselines using the
[fresh initialization procedure](REVIEW_FRESH_START_AFTER_SYNCHRONIZATION.md).
PR #88 is closed; do not reuse or move the historical baseline tags.
See [chapter introductions and review baselines](CHAPTER_INTRODUCTION_MARKDOWN.md).
The reset checklist also includes the FR/IT Morse playback labels from content
issue #10: retain them in the export inputs/new baselines, verify them after
reset, and test playback once the generator feature is available.

Complete every synchronization with the
[primary-checkout reconciliation checklist](CONTENT_SYNCHRONIZATION_CLOSURE.md).
An integration tested only in a temporary worktree is not a finished local update.

## 1. Objective and scope

1. Synchronize the canonical working branch with the current `review/de/main`,
   importing all German source changes since the last accepted 5 October source,
   not replacing the complete canonical with a current source snapshot.
2. Import its German content into the canonical model.
3. Translate all new/modified localizable text into FR and IT, then validate it.
4. Update affected drawing TeX variants and regenerate their SVGs.
5. Build the regular DE/FR/IT site release with `50ohm-generator`.
6. Handle FR/IT review initialization or any specifically authorized exceptional
   refresh separately from release publication; preserve human work.
7. Define a controlled FR/IT learning-material review import process and the
   tooling needed to execute it; implement it after approval of that design.

The question-pool is an independent source. This operation does not import
German question changes, translate questions, change question-review campaigns
or build PDFs. The operator must select the question revision used for the
sites. `50ohm-generator-next` is outside scope.

Normal direction is **human review branch -> canonical -> site release**.
Canonical-to-review export is bootstrap or an explicitly authorized exception,
not a recurring output of release generation. The operator confirmed that the
existing FR/IT branches are tool-test exports with no human review work. They
may be refreshed or recreated for the first real review cycle after alignment
and translation. Verify no intervening edits/progress before replacing test data.
The design of steps 6/7 must be agreed before changing live review branches.
This does not mean importing unfinished reviews now. If new human edits appear
during this operation, preserve and classify them before translating/updating
the same text; do not silently replace them with AI output.

## 2. Inspected baseline — 6 December 2026

| Source | Inspected revision/state |
|---|---|
| Canonical working branch | `design/object-centric-canonical`, `bb61575896861a77c5733e31015f4d5a5ec8ff7d` |
| German review source | `f125dc9286b70649ca5be0f3a1a6494d85d2f3be` after fetch |
| Content `origin/main` | `b474808fa9c10d660e53137a73e227ba2d49fe8d`; not the requested import source |
| FR review | `1c24f967a7f91a63ba39931a11c81618d6736e20` |
| IT review | `18f5bcb33bc5741ac93e3921ef83835d35f980c5` |
| Normal generator | `c604ccac2d6723bfc2eeb37d1b45ba477728a96b` |
| Question-pool working HEAD | `ca221e3e4a6066531ac6c2191f7352c26c19ef2d` |
| Existing release | `beta-2026-11-03-QP_Revision_3.0.9`, release commit `64ea83009efa4eb24f8c7bd291e5baa21cd857f6` |

The last accepted full German import is dated 5 October, source `1b1bc3d6a`.
Its later accepted follow-up at `8e5925e10` changed one object. These audits,
not the working branch's commit date, establish what reached the canonical.

At inspection, FR/IT have **zero changes in exported content/media/TOC** since
their initial exports. Their later commits added deployment and navigation.
This says nothing about live reservations/approvals in SQLite: those must be
captured separately immediately before a review update or import.

Canonical content is clean. There are pending local tools/documentation and
ignore-rule edits in several repositories, including the review export tools.
Preserve them; prepare focused commits for required tools before execution.
Do not stash globally, commit unrelated files, or require an entirely clean
workspace when the actual canonical-writing paths are clean.

Remote refs remain moving targets. At checkpoint 0, agree/freeze the German
source SHA; use that same SHA for Git integration, workbook, dry-run and apply.
If a newer source arrives meanwhile, report it rather than extending the scope
silently. A frozen operation must not be called aligned with a newer HEAD.

Read-only inventory is now available in
[the complete candidate report](CONTENT_ALIGNMENT_INVENTORY_2026-12-06.md).
The initial two-way diagnostic reported 254 differences, which was not the
requested incremental scope. A corrected comparison from the accepted 5 October
source reports 231 modeled source-object changes plus the HB TOC change.
The 23 local-only differences are outside scope and preserved automatically;
they require no renewed human validation. A Git merge simulation independently
reports two externalized-header conflicts.

## 3. Reuse existing tools

| Operation | Existing implementation | Remaining work |
|---|---|---|
| German candidate review/import | `export_german_source_import_review.py`, `import_incremental_german_source.py` | Inventory the full requested source; resolve actual conflicts/unsupported files. |
| Scoped content translation | `question_pipeline.run_canonical_content_translation` | New task ids and exact accepted import audit. |
| Independent AI review | `run_canonical_content_review`, `arbitrate_canonical_content_review`, `apply_canonical_content_review` | New reports, Codex arbitration and human decisions. |
| Formatting guard | `question_pipeline.audit_source_format` and existing source/technical validators | Preserve accepted exceptions; separate hard errors from review signals. |
| Drawing translation/render | Candidate extraction, glossary/review helpers, TeX importer, `render_localized_drawing_svgs.py` | Verify new TeX structure independently; reuse only validated label substitutions. |
| Release generation | `run_multilingual_canonical_build.py` | Select source commits, release id, feedback URL and publication policy. |
| Review export/update preview | `prepare_content_review_branch.py prepare` / `plan-update` | Fresh test-to-real initialization is approved. General refresh application with human edits is not implemented and is not a routine output. |
| Review database initialization | `initialize_content_review.py` | New databases only; **not usable for an existing review refresh.** |
| Human FR/IT review import | No importer yet | Mapping, approval binding, three-way checks, dry-run/apply, audit and tests. |

Paths without a module prefix are content-repository tools. The Python modules
belong to `50ohm-ai-translation-tool`. Reuse the normal generator, source-format
contract, metadata helpers and existing test fixtures rather than inventing
another canonical structure or translation pipeline.

## 4. Checkpoint 0 — protect the current state

- Record exact branches, commits, tags and relevant local changes. Read current
  remotes and identify any pending overlapping work before committing it.
- Freeze Git refs for DE/FR/IT, the canonical baseline, generator, glossary and
  selected question-pool. Create the agreed pre-import recovery tag.
- Capture read-only, consistent DE/FR/IT workflow snapshots. Preserve live
  stages, assignments and audits; do not export secrets or full user tables.
- Check available workstation/server disk capacity. The last server check left
  about 2.17 GiB; measure again before release/review deployment. No automatic
  purge, extra server clone or deletion of review evidence.
- Refresh the read-only FR/IT Git diff against their manifest baselines. If
  human edits now exist, apply the operator's conflict policy before proceeding.
- Set tool scratch/cache/temp directories below orchestrator `tmp/`. In
  particular, pass an explicit `TMPDIR` to the German importer, which currently
  uses Python's default temporary-directory location.

**Gate:** protected baseline, fixed DE SHA, no unexplained overlapping changes,
and decisions needed for that checkpoint resolved. The fresh FR/IT initialization
is explicitly allowed; it occurs after translation, not during inventory.
No real merge has happened.

## 5. Step 1 — synchronize the working Git branch

- Inventory all incoming paths, separating educational content, TOC, drawings,
  photos, externalized UI content, workflow files and support files.
- Merge the frozen German review revision **into the canonical working
  branch**, preserving its canonical/tools/review directories. Do not update
  `main` or `review/de/main` as a side effect, rebase published history, or use
  a global `ours`/`theirs` resolution.
- Resolve real conflicts explicitly. FR/IT resources and Swiss runtime
  configuration must not be replaced wholesale by German equivalents.
- Record the merge separately from the canonical import.

**Gate:** the frozen DE source is reachable from the working branch; all source
changes are accounted for. Git synchronization alone has not updated the
canonical model. A tree diff showing canonical-only directories absent from
the review branch is not an instruction to delete those directories.

## 6. Step 2 — update the German canonical

- Use the accepted 5 October source `8e5925e10df365fc226cc93562d9ed548061b5aa`
  as the source baseline. Compare baseline source, current source and current
  canonical per member, including additions/deletions and TOC. If the source did
  not change, distinguish local divergence from incoming review work. For this
  operation, preserve the 23 local objects under the explicit operator decision. If only the source changed, import that change;
  if both sides changed, examine the actual text overlap rather than reporting
  every local difference as a conflict.
- The current importer compares complete source/canonical snapshots. For this
  operation, ISQ explicitly approved the 23 exceptions after inspecting their
  provenance: use all 254 workbook rows, with 231 import decisions and 23
  preserve decisions. No hidden object-ID filtering is required. The applied
  audit excludes preserved candidates from downstream translation/media scope.
- Validate the existing model. Export the full incremental candidate workbook
  against the same baseline/current SHAs and produce the mandatory dry-run.
- Present an alignment report separating **content/TOC** from **drawings/media**,
  with added/changed/renamed/removed objects and translation consequences.
- Import German as reviewed source, not as an opportunity to rewrite it.
  No `--only-object-id` restriction or implicit partial alignment.
- Review genuine unresolved concurrent decisions before apply; do not ask the
  operator to approve source-unchanged local fixes again. Preserve stable ids. Remove
  complete objects genuinely absent from source across all languages, with
  each removal recorded in the accepted audit and recoverable from Git.
- Preserve FR/IT text for objects still present; invalidate affected translation
  states without claiming human approval. Changed layout/HTML needs structural
  alignment before translation; an image-only change is not a text unit.
- Account for files outside the importer's modeled families. The inspected
  source contains `contents/photos/1002.jpg`, while the photo family currently
  handles `.png`/`.txt`; verify actual reconstruction coverage instead of
  silently dropping a source artifact. Externalized UI resources are separate.
- Validate after apply; commit canonical changes and accepted
  `review/source_imports/` evidence together. Verify the full applied scope
  against the same SHA; resolve remaining candidates before declaring alignment.

**Gate:** all source changes since the accepted baseline accounted for, valid canonical and a
committed accepted audit defining downstream object and structure-node scope.
No canonical reconstruction from an old SQLite/work/site snapshot.

## 7. Step 3 — translate changed text, then validate

Use the accepted source-import audit to select all new/modified localizable
objects and TOC nodes. Do not translate the entire catalog, rebuild the
selection manually, include questions, or skip changed text merely because it
looks like a typo. Review human-edited overlapping FR/IT first if any appear.

Confirmed settings from the last content campaign:

| Stage | Model | Batch/size settings |
|---|---|---|
| Translation, separate FR and IT runs | `deepseek/deepseek-v3.2` through OpenRouter | 5 items, 7,000 batch characters, 12,000 source characters per derived unit |
| Independent review of those candidate runs | `openai/gpt-5.6-luna` | 3 items, 7,000 batch characters |
| Previous drawing-label translation | DeepSeek, separate FR/IT runs | 5 items, 7,000 batch characters |

These values come from persisted reports/provider responses, not current tool
defaults (the generic default of 100 items must not be used). Historical routing
preferences were empty; an observed provider is not a requirement to pin it.
Temperature/reasoning are not established by those reports: recover the exact
invocation if available, otherwise propose explicit values and confirm them
before the call. Record all actual new settings without credentials.

Required sequence:

1. Commit the glossary reference; preserve all `official` terms and their
   abbreviations. Prepare small units with source formatting/technical guards.
2. Operator launches FR and IT translations independently, optionally in parallel.
   Persist every provider response before parsing; keep rejected attempts too.
3. Run deterministic checks on candidates: technical expressions, units/macros,
   DARCdown/Markdown/HTML, comments, emphasis, quotes, relative links, references
   and completeness. Preserve accepted historical exceptions by exact context,
   never replay an old correction plan globally.
4. Operator launches Luna **against those translation-run directories**, not
   against the still-old canonical target text.
5. Codex arbitrates findings and creates the final readable conflict workbook.
6. Operator validates unresolved decisions. Archive the approved workbook and
   review report; dry-run the existing guarded importer before apply.
7. Apply/commit accepted language changes with audits under
   `review/content_translations/` and `review/content_reviews/`. Revalidate.

Handle changed `generator_extra_content/de/` labels/template prose separately:
this layer is not covered automatically by the canonical-object import audit.
Inventory its actual differences, preserve template syntax and Swiss choices,
and translate only changed visible strings through the existing external-content
route where applicable. Do not claim those strings were translated merely
because the canonical object run completed.

**Gate:** all scoped translations imported after approval; no unresolved hard
format errors or unexplained missing targets. Review signals remain explicit,
with accepted exceptions and provenance rather than automatic text rewriting.

## 8. Step 4 — update drawings and render selected SVGs

- Separate `.tex`, `.svg`, description-only and other image changes. Extract
  drawing-label candidates using the accepted import audit.
- Identify actual visible German text; translate it through the existing
  drawing glossary/review workflow. Formula-only drawings can retain DE fallback.
- Layout/formula changes may require updating existing FR/IT TeX even if the
  labels themselves did not change. Base them on the new German structure,
  carrying over validated translations without moving protected expressions.
- The October drawing audit records that the generic importer could move
  formulas/drop formatting. Do not assume its own reconstruction-based validator
  independently proves correctness. Test affected substitutions on isolated
  copies and check protected math, commands, line breaks and geometry before
  applying. Do not replay its one-time fixed-drawing script on new objects.
- Select affected canonical drawing ids from the audit/hashes. Reuse
  `render_localized_drawing_svgs.py` with explicit languages and references.
  If necessary force **only those selected drawings**: Git/file-copy mtimes
  alone are not a reliable change history. Do not force the whole catalog.
- Preserve intentional upstream SVG-only edits; do not overwrite them by
  recompiling unchanged TeX without examining the difference.
- Check `failed_count=0`, prepare the existing trilingual visual review and
  obtain visual validation. Commit validated TeX/SVG/metadata and accepted audit.

**Gate:** selected media complete, no unexplained DE text/fallbacks, validated
geometry and no missing referenced media. Rendering success is not visual review.

## 9. Step 5 — build and promote the regular release

- Freeze accepted content, question and generator commits. Use the normal
  `run_multilingual_canonical_build.py` with an explicit unused release id.
- Keep review controls disabled for the release. Preserve all three language
  buttons, Swiss presentation and the agreed answer-shuffling setting.
- Check question publication synchronization before consumption. Do not pin an
  old question tag just because it appears in a historical example.
- Build DE/FR/IT; inspect search indexes/relative fetches, formulas/quotes,
  representative pages, new sections, drawings and language switching.
- Promote only after the complete build succeeds. Preserve `feedback/`,
  `drawing-review/` and other release repository data. If requested, refresh
  drawing review using its documented tool after the media commit.
- Once all release checks pass, commit/tag/push the site-release immediately
  and pull it on UISQ; no additional publication approval is required. Never
  publish a failed or partial build. Verify remote refs,
  manifest/source hashes and the actually served route.

**Gate:** complete reproducible release. Select an unused `Beta-YYYY-MM-DD` id
for the actual publication date; additional same-day releases use suffixes
`a`, `b`, `c` (for example `Beta-2026-12-06a`). Record exact source revisions in
the manifest rather than encoding the question version in the release name.
The public feedback URL must be confirmed; the current manifest still uses the older
`https://50ohm.jp2s.ch/feedback` URL, which must not be silently carried over or
replaced without checking the intended endpoint.

## 10. Step 6 — separate bootstrap or exceptional FR/IT refresh

This is not an automatic continuation of site-release publication. FR/IT
branches are normal upstream inputs: their own commits trigger their existing
review-site builds. Future releases must not regenerate their Markdown or reset
review progress.

**For this operation the operator explicitly authorizes a fresh start:** the
existing branches were tool tests and contain no human review work. Reuse the
existing exporter to create fresh inputs in a separate staging directory after
the German alignment/translations have been accepted. Check Git and live
workflow state again before replacing test data; if unexpected human work has
appeared, stop rather than treating it as disposable.

For the one-time transition agreed on 27 December, prepare replacement branches
from final exports after archiving test branch tips and backing up databases.
Follow the fresh initialization procedure linked above, including server
worktree alignment: a rewritten branch cannot be updated with `pull --ff-only`.
Preserve deployment workflows, language configuration, reviewer access and
secrets. Record new dated baselines and align `original` before real review.

This empty-test-to-real transition does not require a generic recurring
canonical-to-review synchronizer. The following three-way rules are safeguards
for an explicitly authorized future refresh with human work, not a normal
release output or permission to overwrite edits now.

Take fresh candidate exports and compare per file:

- **B**: last accepted canonical-to-review export baseline.
- **R**: current reviewer branch at the frozen Git tip.
- **C**: fresh export of the newly accepted canonical.

| Situation | Required result |
|---|---|
| R = B, C changed | Update to C after validation. |
| C = B, R changed | Preserve R; it is human work. |
| R = C | Already aligned; no duplicate modification. |
| R and C both differ from B and each other | Conflict; retain both versions for arbitration. |
| German changed but canonical target did not | Translation-required case, not a safe overwrite. |
| Addition/removal/rename | Resolve by stable object mapping; report explicitly, preserve human changes in Git. |

Within an active real review cycle, preserve workflows, language configuration
(`de`, `fr`, `it`), stable ids and its immutable initial manifest. Store the new **pure canonical export baseline**
as a reachable immutable Git commit, distinct from a final branch commit that
may contain preserved human corrections. Record its SHA for `original`.
One implementation is to retain that baseline as a merge parent, avoiding
unreachable snapshots or a proliferating set of throwaway branches.

Before push, recheck the remote tip; if someone edited it, rebuild the plan.
Never force-push. Record before/after hashes, source refs, resolutions and any
deferred files; never advance a conflicted file's baseline or label a partial
update as complete. Update `original` only to the accepted pure export baseline,
not to the final reviewed branch where that would erase the visible diff.

Refresh existing workflow rows by section id, preserving users, stages,
assignments and history. Add new sections blank; handle removed/renamed items
through explicit mapping/tombstones rather than deleting audit history.
Apply the existing **DE >= first-review gate per section**, not per chapter:
`1F/2W/2A/2F` eligible; blank/`1W`/`1A`/unknown blocked. A newly changed target
cannot silently inherit approval for older bytes; invalidate only affected
approval explicitly while retaining its history. Never run the new-DB initializer.

Coordinate live DB, Git baseline, comparison worktrees and site refresh within
a short announced review-update window. Reviewers must not edit those same
files during that window; application reservations are not GitHub write locks.
Existing branch workflows then build/deploy each language. Verify contents,
language links, reservation isolation, diff and unchanged German service.

**Gate:** no unresolved overwrite conflict, correct accepted baselines and
preserved human work/progress. Test first on temporary Git/SQLite fixtures,
including concurrent edits and interrupted retries, before a live update.

## 11. Step 7 — controlled import of FR/IT human reviews

Propose a content-specific importer, reusing existing canonical mappings and
safety patterns, not the German importer or the question campaign importer.
Its implementation requires approval of the process defined here.

The selected approval threshold is a per-repatriation parameter: default `1F`,
with a configurable `2F` threshold when explicitly selected by the operator.
Record the actual threshold in the dry-run and accepted audit; never silently
raise it or accept a lower stage. First-review approval is expected to be the
normal translation-review case.

Inputs: exact review branch commit, stable workflow approval snapshot,
last export manifest, current canonical commit and the last accepted review
import. Resolve each section path to `object_id` + `body_markdown` + language.
Initially import only learning-section bodies and their permitted target review
state; unexpected TOC/media/config edits are reported, not silently imported.

The importer must:

- Default to dry-run, with explicit apply and recovery checkpoint.
- Compare canonical/source/reviewer fingerprints and block stale German-source
  or concurrent canonical changes. Do not treat an old baseline as perpetual
  approval to overwrite a newer translation.
- Bind an approval to the actual text revision. The current workflow schema
  does not store an approved Git/file SHA: stage alone is insufficient proof.
  Add such a binding, or require a coordinated frozen snapshot with explicit
  operator confirmation for the first import. Never infer it from timestamps.
- Distinguish DE eligibility from FR/IT approval. `2W`/`2A` may allow translated
  review, but do not by themselves approve the current second-review draft.
- Import approved unchanged text as an approval too, once the selected stage
  policy is met. Preserve unapproved edits without applying them to canonical.
- Change only the approved language field and its valid canonical review state;
  preserve German, the other target language, ids and protected metadata.
- Treat source-format findings as explicit review conflicts, not permission to
  rewrite the human wording. Archive the exact reviewed input and resolution.
- Write a versioned audit under an agreed `review/content_human_reviews/`
  directory, with source/target hashes, Git refs, approval evidence and outcomes.
  Use relative paths/identities; no physical self-location or temporary paths.
- Be idempotent and reject stale plans; verify already-applied work after an
  interruption rather than overwriting it again.

Keep three concepts separate: immutable **initial export**, latest **export to
review baseline**, and latest **human-review import baseline**. One generic
"last sync" pointer cannot safely replace all three. The current test branches have
no human work according to the operator; use fixtures to test the real import path and
an explicitly chosen reviewed section for any subsequent live pilot.

**Gate:** tests cover approved edited/unchanged sections, both languages,
unapproved drafts, stale source, concurrent canonical edits, rename/deletion,
DB progress preservation and interrupted/repeated imports. Operator approves
the process before any live FR/IT canonical import.

## 12. Confirmed decisions and remaining confirmations

Confirmed by the operator:

- Preserve human reviewer work and resolve conflicts through human validation.
- Review-import threshold is configurable per repatriation, default `1F`;
  `2F` can be requested. In-progress drafts are not implicitly approved.
- Site revisions use `Beta-YYYY-MM-DD`, then suffixes `a`, `b`, `c` for
  additional same-day publications. Do not reuse an existing release id.
- Publish site-release immediately after successful checks: commit/tag/push,
  then server pull and verification. This does not waive translation validation.
- Review branches are inputs, not routine canonical export destinations.
  Initial publication and exceptional later refreshes are separate operations.
- Current FR/IT branches are test-only with no human work: a fresh real-review
  initialization after alignment/translation is authorized, subject to checking
  that no intervening work has appeared.

Still to confirm before the affected stage:

- Exact content recovery/checkpoint tag names, question source commit/tag and
  feedback endpoint. The Beta naming policy does not rename question revisions.
- Historical provider settings not recoverable from reports must be made
  explicit before launching the corresponding AI task.

Execution roles: the agent prepares inventories, dry-runs, arbitration, guarded
imports and checks. The operator launches production AI calls and long rendering
commands in a separate terminal unless explicitly delegating that exact run.
FR/IT provider runs may run independently; canonical writes are serialized.
At each checkpoint, report results and the next exact command; do not continue
through a pending human decision.

## 13. Documentation discrepancies to resolve during preparation

- `AGENT.md` still says German changes must first be merged into `main`.
  The current importer, accepted import README and transfer instruction select
  `review/de/main`, as does this explicit mandate. Use that source; do not
  introduce an unrequested merge into `main` to satisfy the stale sentence.
- Historical notes describing `to_be_deleted` retention are superseded by the
  accepted removal rule: remove absent objects across languages with an audit.
- Old source dates/counts, Mistral examples, 100-item defaults, fixed revision
  filenames and generator-seed descriptions are not current execution settings.
- Old reports contain absolute local paths; preserve the evidence, but make
  new durable reports portable and avoid self-location fields.
- UI fragments outside canonical and the TeX-import limitation above must not
  disappear from scope merely because the main object pipeline does not cover them.

Primary references: `CANONICAL_USE_CASES_AND_WORKFLOWS.md`, `../tools/README.md`,
`../review/source_imports/README.md`, `DRAWING_TEXT_LOCALIZATION_WORKFLOW.md`,
`GENERATOR_EXTRA_CONTENT_MIGRATION_REFERENCE.md`, `CONTENT_REVIEW_BRANCHES.md`,
the translation tool's `docs/COMMANDS.md` and `docs/SOURCE_FORMAT_CONTRACT.md`,
and orchestrator `TOOLS_AND_COMMANDS_SUMMARY.md`.
