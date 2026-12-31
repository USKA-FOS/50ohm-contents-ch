# Fresh FR/IT review initialization after final synchronization

## Scope

Recreate French and Italian review branches from validated final canonical
exports after the end-of-December German synchronization and translation review.
Existing FR/IT review data is training/test data, subject to confirmation before
replacement. German review is outside scope.

This procedure replaces PR #88, closed on 27 December 2026. Preserve historical
`Start_of_Revision_fr` and `Start_of_Revision_it` tags unchanged. Do not restore
their older content or reuse those tags for the new initial state.

Recording this procedure does not execute a branch replacement, database reset
or deployment. Record final commits, backup locations, dated tag names and the
execution window before implementation.

The 29 December FRV–ISQ minutes schedule the end-of-testing notice for 7 January
and fresh FR/IT review publication/start for 8 January 2027. Use the final public
beta inputs from FRV's frozen publication source and validated canonical, not an
older training export. Keep review routes password-protected when the public
site opens. The orchestrator's `docs/PUBLIC_BETA_PUBLICATION_PLAN_2027-01-08.md`
coordinates the publication calendar and remaining decisions.

## 1. Finish and freeze the inputs

1. Complete the final German import, translation validation and pending
   corrections. Commit the canonical, verify question-catalog synchronization,
   and select the exact question revision and supported generator commit.
2. Stage and validate both language inputs through the existing canonical build
   wrapper and `prepare_content_review_branch.py`, in fresh candidate directories.
   Never export directly over an active review checkout.
3. Capture one current, read-only German workflow snapshot for both exports.
   Eligible sections have German stages `1F`, `2W`, `2A` or `2F`.
4. Check all 23 chapter Markdown introductions, localized extra content, diff
   labels and `morse_play_label`. Retain working language-specific workflows,
   question inputs, public routes and review configuration.

## 2. Freeze testing and back up

1. Arrange a maintenance window; stop concurrent FR/IT edits and builds. Inspect
   actual branch tips, edits, reservations and workflow progress. Stop for a
   decision if genuine review work has appeared.
2. Archive existing FR/IT branch tips using recorded, pushed archival refs. Take
   private, consistent SQLite backups and preserve recovery configuration.
   Verify backups; never commit private database or authentication data.
3. Preserve German branches, database, sessions, services and review history.

## 3. Install the new baselines

1. Prepare fresh candidate branches from final FR/IT exports, retaining the
   working language-specific CI/deployment files. Record content, question and
   generator commits and export hashes. Do not reuse test manifests as the new
   synchronization baseline.
2. Review and build both candidates before replacing `review/fr/main` and
   `review/it/main`. Create new dated baseline tags on the accepted candidates.
3. Replace the test branches only in the coordinated execution window. Record
   old/new tips. If history is rewritten, use the explicitly checked remote tip
   as the lease and coordinate server worktrees: `git pull --ff-only` cannot
   update a rewritten branch. Do not delete remote refs before backups and
   replacement candidates are verified.
4. Align each server `review` worktree with its new branch; pin its `original`
   worktree to the matching baseline. Preserve separate language routes, OAuth
   settings, sessions and services.

## 4. Start real review

1. Reset only confirmed FR/IT training progress and reservations using an
   inspected workflow schema/procedure. Preserve users and permissions; align
   the section inventory and German eligibility. Do not blindly rerun a database
   initializer or drop the existing database.
2. Build and deploy FR/IT. Check language switching, status, editing/feedback
   buttons, widgets and localized diff paths. Initial `original` and `review`
   Markdown must match. Check chapter Markdown availability and solution review
   controls where supported.
3. Check authentication/session isolation, section blocking, a test reservation
   and release, and Morse playback when supported.
4. Record backup/archive refs, new baseline tags/commits, database actions,
   deployment results and remaining limitations in an execution manifest. Open
   real review only after validation.

## After initialization

This is a one-time transition from training. Subsequently, review branches are
upstream inputs to the canonical. Normal releases must not overwrite reviewer
changes or reset progress. See [review branch contracts](CONTENT_REVIEW_BRANCHES.md)
and [chapter/Morse requirements](CHAPTER_INTRODUCTION_MARKDOWN.md).
