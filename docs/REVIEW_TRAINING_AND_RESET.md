# Training on the normal French and Italian review sites

Use the existing review sites for training. After the tests, restore the
approved content and remove test workflow progress. No additional site,
application instance or database is required.

This procedure is permitted only while the affected language has **no genuine
review work to preserve**. It never applies to the active German review.

## Fixed content baselines

Both tags belong to `USKA-FOS/50ohm-contents-ch`. Git tags are repository-wide:
use a distinct name for each language, not one shared `Start_of_Revision` tag.

| Language | Live branch | Fixed tag | Tagged commit |
|---|---|---|---|
| FR | `review/fr/main` | `Start_of_Revision_fr` | `42d47cf18345708212e6244a548f3b43da792932` |
| IT | `review/it/main` | `Start_of_Revision_it` | `54d3a7195109b9d2f37ccd085cc5af8be5dcb517` |

FR starts from the operator-selected `3268f93064067e4b6f2d3acc70271fa1307ef84e`;
IT starts from `d50088b00ebfffbb2f6a101cad1766402dbc84d8` (8 December 2026).
Each adds only its four localized diff labels: `diff_heading`, `diff_loading`,
`diff_missing_file`, `diff_error`. All other tracked files are identical to the
selected commit, including questions, Markdown and deployment configuration.
The French capacitor TEST/TEST_1 edits are excluded.

The tags identify **target states**, not a claim that the live branches have
already been restored. They remain fixed after training. The baseline branches
used to create them are not review branches and must not be merged wholesale.
Evidence: [baseline manifest](../review/training/2026-12-10/start-of-revision.json).

## Before training

1. Tell participants that changes made during training will be discarded.
   Agree which language is used and when tests end. Exclude German entirely.
2. Confirm nobody is carrying out a real review in that language.
3. Record the current review branch SHA, latest successful build and database
   stage/assignment/audit counts. Keep private SQLite backups on UISQ, outside
   the web root and Git, with directory mode 0700 and files mode 0600.
   Use SQLite's backup API, not an uncoordinated copy of an open database.
4. Confirm the affected service name and database path from the actual
   installation. Do not guess a unit name or stop a shared/German service.

Sites are `/50ohm_review/fr/` and `/50ohm_review/it/` on `50ohm.uska.ch`.
The corresponding workflow paths are `/review_workflow/fr/` and
`/review_workflow/it/`. Databases on UISQ are respectively
`/home/dev/50ohm-review-workflow-tool/fr/review.db` and
`/home/dev/50ohm-review-workflow-tool/it/review.db`.

A content tag does not contain the workflow database. No clean database
snapshot has been designated by the tagging operation. Existing backups may
contain test progress: inspect them before declaring one an initial state.

## During training

Use the normal reservation, editing and GitHub commit process on
`review/fr/main` or `review/it/main`. Commits trigger the usual build and
publication, and the diff compares that language's `original` and `review`
Markdown. No canonical import is performed for training edits.

## After training: maintenance window

Ask participants to stop editing. Verify that every change to be discarded is
a test; stop if genuine work or an unrelated operational fix has appeared.
Create another private SQLite backup and record the current branch SHA.
Stop only the affected language's workflow service during database changes.
Do not reopen training while restoration or a deployment is in progress.

### Restore the content with a new commit

Preserve history: restore the tagged tree on a branch based on the current
review head and merge it through a PR. Do not force-push, delete/recreate a
review branch, or use `git reset --hard` on the live branch.

Example from the orchestrator, **execute only when training is finished**:

```bash
(
set -euo pipefail
pushd /home/jjcarron/proj/50-Ohms/ham-translator >/dev/null
language=fr                         # use it for Italian
case "$language" in fr|it) ;; *) exit 1 ;; esac
reset_branch="restore/${language}-after-training-$(date +%Y%m%d-%H%M%S)"
reset_worktree="tmp/${reset_branch}"
pushd 50ohm-contents-ch >/dev/null
git fetch origin --tags
git worktree add -b "$reset_branch" "../$reset_worktree" "origin/review/$language/main"
popd >/dev/null
pushd "$reset_worktree" >/dev/null
test -z "$(git status --porcelain)"
git restore --source="Start_of_Revision_${language}" --staged --worktree -- .
git diff --cached --stat
git diff --cached --check
# Review the staged diff before continuing. Its removals must be test work only.
test "$(git write-tree)" = "$(git rev-parse "Start_of_Revision_${language}^{tree}")"
# If nothing changed, skip the commit/PR and only check the existing build.
git commit -m "Restore $language review content after training"
git push -u origin "$reset_branch"
gh pr create --repo USKA-FOS/50ohm-contents-ch \
  --base "review/$language/main" --head "$reset_branch" \
  --title "Restore $language review content after training" \
  --body "Restore the fixed Start_of_Revision baseline after confirmed training-only edits. Preserve Git history and localized diff labels."
popd >/dev/null
popd >/dev/null
)
```

If operational fixes should survive, stop before restoring: prepare a new,
explicitly approved baseline instead of silently moving the existing tag.
Before merging, recheck the current remote head for intervening edits.
Merge the PR and wait for its automatic build and deployment to succeed.
No workflow changes are required. The original `review/<lang>/main` branch
continues to be used, with the same fixed tag as its restoration target.

### Reset test workflow progress, preserving access and eligibility

After inspecting the affected database and confirming the complete scope is
training-only, apply the reset in one transaction to that language only:

- Keep all users, whitelist/admin flags and attribution data.
- Keep the section inventory, localized titles/catalog and German eligibility
  snapshot. Keep available/blocked status values as defined by that snapshot.
- Return training review stages to their initial blank value and clear test
  assignees. Update operational timestamps consistently.
- Remove test reservation/review audit entries only after the private backup
  and explicit confirmation that no genuine review history is mixed in.

An approved clean pre-training snapshot may instead be restored. Check first
that it retains current users/permissions and the correct section eligibility;
do not overwrite newer access settings with an old snapshot. A snapshot taken
before training is not automatically clean if earlier tests already existed.

Do not delete the database and rerun initialization blindly: that would also
remove users and rights. The original initializer refuses an existing database
and is not a routine reset command. Determine the exact SQL/service operation
against the installed schema during the authorized reset; no reset is executed
by this document or by the baseline tag creation.

### Verify and reopen

1. Restart the affected FR/IT service; test OAuth login and required menus.
2. Verify stages/assignees are initial and eligibility remains unchanged.
3. Confirm the successful deployed build uses the restored branch commit.
4. Confirm no TEST/TEST_1 text remains and diff labels remain localized.
5. Check original/review section Markdown against the tagged baseline.
   If `original` already matches, leave it untouched. Change a reference only
   after an explicit baseline decision; do not advance it after each edit.
6. Verify German service/database/site were not touched. Record the reset
   outcome in a versioned manifest with commit IDs and counts; keep private
   backups and personal data out of Git. Do not put a manifest's own physical
   location inside its payload.
7. Reopen the language for real reviews. Once real work begins, this blanket
   training-reset procedure no longer applies.

## Independent sandbox repository

`USKA-FOS/50ohm-contents-ch-CItests-sandbox` is a separate fork, not a review
branch. Archiving it makes it read-only without deleting its history. It was
archived on 10 December 2026 at the operator’s request. This is unrelated to
resetting FR/IT reviews.
Do not archive/delete `review/fr/main` or `review/it/main`: both remain active.
Their fixed language-specific tags are in the main content repository; there
is no need to create matching tags in the sandbox fork.
