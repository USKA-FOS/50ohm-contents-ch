# FR/IT real-review baseline preparation — 2 January 2027

## Ready, not activated

ISQ confirmed that all French/Italian progression is training data to reset.
Keep accounts, rights, OAuth configuration and isolated services. German review
is outside the write scope.

The two new exports use the published canonical, question-pool tag
`v1.0.0-beta.1-qp1` and generator tag `v1.0.0-beta.1` including PR59.
Each export has 377 sections, all eligible in the captured German snapshot,
23 chapter introductions, localized Morse labels and preserved language-specific
Actions workflows. File hashes, review configuration and section/chapter/solution
controls were checked. Each local build contains 1,180 HTML files. These local
static builds do not exercise server OAuth or reservation services.

`preparation.json` records exact sources, candidate commits, backup evidence and
reset-tool checksum. `german-workflow.json` records the gate snapshot; it carries
no users, credentials or reservations.

Candidate commits replace exported payloads and initial tracking manifests while
retaining Git history. They can fast-forward the current training branches;
there is no need to delete/recreate refs or force-push them. The old tips are
preserved under the two archive tags recorded in the manifest. Existing
`Start_of_Revision_fr` and `Start_of_Revision_it` tags remain unchanged.

## Verified reset tool

`50ohm-review-workflow-tool/reset_training_review.py` is prepared on
`feature/fr-it-review-fresh-start`. It defaults to dry-run, refuses German and
wrong-language paths, requires explicit training confirmation and both inspected
hashes, makes a verified private SQLite backup and rechecks inputs inside a write
transaction. It clears test progression, reservations and active test journal;
old history remains in the backups. Users, rights and unrelated tables are
verified unchanged. Ten unit/API tests and two complete-manifest synthetic tests
on the actual application schema pass. No production database was reset.

## Next coordinated step

1. Check no new FR/IT edits/builds have started and confirm service paths again.
2. Transfer the reset tool and candidate manifests; compare SHA-256 values.
3. Stop only the FR/IT user services for the change window. German stays active.
4. Run fresh dry-runs against both existing databases, then apply only those
   inspected hashes with private backups. Keep JSON results as operation evidence.
5. Fast-forward `review/fr/main` and `review/it/main` to the accepted candidates,
   one at a time. Check remote heads first; stop if they differ from the archived
   tips. Their Actions deploy only the matching language.
6. Set each `original` worktree to the corresponding candidate baseline and
   verify its bytes match `review`. Create new dated baseline tags; never move
   the old historical start tags. Verify `HB.json` matches the new inventories.
7. Restart the two services, check Actions, authentication, eligibility,
   reservation/release, editing, feedback, empty initial diffs and Morse playback.
8. Record results before reviewers begin real work.

The server backups and archival Git tags exist. Replacement candidates, reset
tool and local build reports are prepared; active review branches, original
worktrees, services and databases have not been changed by preparation.

## UISQ dry-run verified

The reset script and both candidate manifests are transferred to a private
mode-700 staging directory, with mode-600 files. All three SHA-256 values
match the prepared local versions. `server-dry-runs.json` records successful
read-only simulations on the actual existing FR/IT databases. They plan
377 available sections per language, preserve five users per language, clear
16 French and three Italian test stages/assignments, and archive/clear
38 French and 45 Italian test journal events. No section is added or removed.
All DE/FR/IT database fingerprints are unchanged across the simulations. Both
FR/IT user services remain active. No reset or branch update is applied.
