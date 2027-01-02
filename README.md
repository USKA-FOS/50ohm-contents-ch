# IT learning-material review

This branch contains the IT canonical export for the first real review
cycle following public beta `v1.0.0-beta.1`. Questions use
`v1.0.0-beta.1-qp1`; the initial tested generator is `v1.0.0-beta.1`.
Exact source commits and file hashes are recorded in `review/initial-export.json`.

## Review work

Edit the Markdown files through the review site or GitHub on
`review/it/main`. Pushes rebuild only the IT review site using the
preserved language-specific Actions workflow. Review widgets use
`/review_workflow/it/`; comparisons use separate `original` and `review`
worktrees. All 377 sections are eligible in the captured German snapshot
(first review at least `1F`). German approval is eligibility only: the
IT workflow starts with blank stages and no reservations.

## Baseline and synchronization

The initial `original` checkout must match this complete export, including
all chapter introductions. Keep `review/initial-export.json` unchanged after
this cycle starts. `review/manifest.json` records the last accepted canonical
synchronization; do not advance it on every reviewer edit.

These review edits are inputs to the canonical. Normal public-release builds
must not replace this branch or reset its database. Future synchronized updates
require a three-way comparison that preserves reviewer work. Questions and
generated media are supporting inputs, not question-review targets.

Users, permissions, OAuth configuration and session isolation remain server-owned.
The one-time training reset is a separate guarded operation; do not run a new
database initializer against an existing review.
