# Chapter introductions and review baselines

## 1. Canonical ownership and publication format

A chapter introduction remains the `abstract` of its existing canonical
curriculum chapter, in `canonical/structure/editions/<edition>/edition.<lang>.json`.
Its short UUID, translated text, title, ordering and section placements are
preserved. Do not create a second content object for the same introduction.

For the Markdown publication format, the canonical ToC support payload no longer
contains chapter `abstract` fields. The multilingual exporter writes each
localized abstract to `contents/chapters/<ident>.md` and keeps it out of the
published `toc/<edition>.json`. It records the generated file's canonical node
and `abstract` slot in the build usage report. Legacy ToCs with embedded abstracts
remain supported.

The German source importer reads chapter Markdown when present. It recognizes
the migration from `nea_<ident>` to `<ident>` and preserves the existing chapter
UUID and unchanged translations. Later changes to an introduction trigger the
existing translation-required node reporting. A missing Markdown in a migrated
chapter is an error; it must not silently erase the canonical introduction.

This does not make chapter titles editable as Markdown. Titles remain in the ToC
and canonical chapter records. It does not add independent workflow stages for
introductions or implement the future FR/IT review importer.

## 2. Controlled migration

Use a clean canonical checkout and a dedicated feature branch. First inspect the
plan; apply only after confirming the edition, chapter count and preserved texts.
Run these commands from that content checkout:

```bash
uv run --locked python tools/migrate_chapter_abstracts.py \
  --edition HB --report work/chapter-markdown-plan.json

# After inspecting the plan and creating the normal local recovery tag:
uv run --locked python tools/migrate_chapter_abstracts.py \
  --edition HB --report review/structure_migrations/DATE-chapter-markdown.json \
  --apply

uv run --locked python tools/validate_canonical_model.py
```

The tool changes only the chapter publication identifiers in the localized
canonical edition files and removes the embedded introductions from the German
ToC support payload. It preserves the support JSON layout, refuses missing or
inconsistent introductions, and records chapter UUIDs, old/new identifiers and
language-specific text hashes. It is intentionally not repeatable on an already
migrated tree: verify the accepted manifest instead of applying it twice.

A publication identifier change also changes chapter-page filenames. Previously
shared direct links containing `*_chapter_nea_*` do not automatically redirect.
Generated links must be checked in all three editions.

## 3. Review branch updates and original worktrees

The December migration is based on the accepted 7 December canonical snapshot,
not a new import of the latest German content. Prepare the canonical PR as a
separate change stacked on the accepted translation integration PR. After human
approval, prepare distinct FR and IT review update PRs from that canonical state.
Compare each candidate with the current review branch and report any conflicting
reviewer changes before replacing them. The present review phase is a test;
production review preservation must not be inferred from this temporary policy.

The source generator must support chapter Markdown before migrated content is
built. Check the deployed generator ref before merging review updates. Missing
Markdown warnings are anomalies, even if the generator has a temporary fallback.
No additional chapter diff implementation is required from this migration.

The `original` worktrees are comparison baselines, not canonical sources. An old
baseline containing introductions only in its ToC cannot serve
`contents/chapters/<ident>.md`; the resulting comparison request returns 404.
If a comparison baseline needs this structural migration before the final reset,
extract its own ToC introductions with the matching new identifiers. Do not use
current reviewed text as a historical reference without explicitly choosing a
new baseline. Perform such server changes separately; this canonical migration
does not update those worktrees or any review database.

## 4. End-of-December synchronization and reset

Keep the 7 December snapshot as the current preparation base. After the next
German synchronization, translations and human validation are complete:

1. Commit the new canonical state, including the Markdown publication migration.
2. Export and validate the intended initial FR and IT review trees, using the
   supported generator. Confirm that each has all 23 chapter Markdown files.
   Include the Morse playback labels described below before freezing these trees.
3. Establish **new dated baseline references** for these exact trees. Preserve
   the existing `Start_of_Revision_fr` and `Start_of_Revision_it` tags as historical
   records; do not move them to the newer content.
4. Refresh the training/reset procedure and manifest proposed in PR #88 to name
   these new baseline commits. Do not use its old commits as the final reset
   input, since they predate the chapter Markdown migration and later content.
5. Coordinate the end of testing, back up the relevant review databases, and
   reset only the authorized test progress. Preserve the separate language
   instances, accounts, permissions and applicable German review eligibility.
6. Restore each review branch to its new baseline through an explicit reviewed
   update, and pin its `original` worktree to the same initial exported content.
   Build and verify the sites, editing links and comparison references.

With the migration included in the new baseline, resets retain it automatically;
there is no need to reapply it after every reset. Do not merge or execute PR #88
as part of the present canonical change. Final baseline commits and reset date
will be recorded after the end-of-December synchronization, not guessed now.

### Morse playback labels — required reset follow-up

Carry out this task as part of the FR/IT review reset, as requested by ISQ on
24 December 2026. Track completion in
[content issue #10](https://github.com/USKA-FOS/50ohm-contents-ch/issues/10).

Before freezing the new baseline, add the following key to the maintained
language-specific export inputs, so future exports preserve it:

| File | Key | Value |
|---|---|---|
| `generator_extra_content/fr/labels.json` | `morse_play_label` | `Écouter le code Morse` |
| `generator_extra_content/it/labels.json` | `morse_play_label` | `Riproduci il codice Morse` |

The German entry is `Morsezeichen abspielen` in
`generator_extra_content/de/labels.json` on `review/de/main`. Preserve it;
do not modify German review data or progress for this task.

After the authorized reset:

1. Verify the exact FR/IT entries exist on `review/fr/main` and `review/it/main`.
   If the reset input omitted them, add them before rebuilding and finalize the
   new dated baseline references only after the complete input is verified.
2. Check the current status of
   [generator PR #35](https://github.com/USKA-FOS/50ohm-generator/pull/35), which
   was open on 24 December. Functional playback verification requires its
   implementation to be integrated in the generator used for the build.
3. Rebuild both review sites and verify the localized playback button/accessible
   label and Morse playback. Keep issue #10 open until both languages pass.
4. Record the final content/generator commits and verification results in the
   reset manifest. If the generator feature is still unavailable, record the
   pending functional check rather than marking the task complete.

Do not add these entries only to disposable test branches or rely on an old
reset baseline to preserve them. This checklist does not itself authorize a
reset, deployment or change to the historical `Start_of_Revision_*` tags.
