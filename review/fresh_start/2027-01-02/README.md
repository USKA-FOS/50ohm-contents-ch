# FR/IT real-review baseline preparation — 2 January 2027

## Activated and verified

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

Preparation and simulations are retained below. The authorized cutover is now
complete; the execution evidence and final state are recorded in the next section.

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

## Completed cutover

- French baseline: `3b05268b875c06c23eba69fc4b7dc7497954f347`,
  tag `Start_of_Revision_fr_2027-01-02`, Actions `53315788006` successful.
- Italian baseline: `2306f691a80b6b8de1698e1fd0f655259b7e939d`,
  tag `Start_of_Revision_it_2027-01-02`, Actions `53315975466` successful.
- The search checker required by each preserved CI workflow is included and
  tested. Branches advanced normally; no history rewrite or forced push.
- Both databases have 377 blank, unassigned sections, zero active test journal
  events and five unchanged user records each, including administrator/whitelist
  rights. Private per-application backups retain all old training rows.
- `original` and `review` are clean and match the corresponding baseline.
  1,201 Markdown/HTML input files match per language, including chapter introductions.
- The two `HB.json` inventories match the new exports. OAuth configuration is
  byte-identical to its pre-operation backup. Both FR/IT user services are active.
- Both deployed sites contain 1,180 HTML files and report completed builds.
  Their editing/widget/diff language paths and search assets are verified.
- Public review sites still require Basic Auth (401). The workflow login pages
  return 200; protected item pages reject unauthenticated access (401).
- The German database was unchanged during reset. No German branch, worktree,
  configuration or service was modified. Existing historical start tags remain.

`server-reset-applied.json` records backup paths and database table hashes.
`final-server-verification.json`, `access-verification.json` and the two Actions
reports record the final checks. No real OAuth login/reservation was performed
by the agent; ISQ should test those once in the browser with an authorized account.

From this point these branches are real-review inputs. Never overwrite them
with a normal site release or repeat the training reset. Future changes must
preserve reviewer work through the documented synchronization process.
