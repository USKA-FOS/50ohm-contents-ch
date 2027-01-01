# Closing a canonical content synchronization

A synchronization is complete only when both the accepted Git state and the
primary local checkout are reconciled. A successful build or PR merge from a
separate worktree does not update another checkout automatically.

## Before integration

- Record the primary checkout's branch, HEAD, upstream and complete status,
  including staged and untracked files. Record the source snapshot and the
  separate worktrees used for imports, translations and review.
- Start canonical-writing work from a clean, committed baseline. Preserve any
  unrelated local work explicitly rather than carrying it through implicitly.
- Create the documented local recovery reference before a risky import.
- Inventory question presentation/support files separately, including
  `contents/questions/metadata3b.json` (or its coordinated successor). The
  incremental content importer's families do not cover `contents/questions/`.
  Compare the frozen upstream version to its canonical support asset and to
  each reconstructed language input; a successful content import or file-existence
  check does not prove these files are current. Record imported deltas, hashes
  and intentional deviations. Validate metadata/image coverage of all rendered
  question references. Swiss question text remains owned by the question-pool.

For HTML imports, localized accessibility/presentation attributes (`aria-label`,
`aria-description`, `alt`, `title`, `placeholder`) may differ from German without
changing the structure. Preserve their translations only when the corresponding
German attribute is unchanged. Changed source labels remain pending translation.
Functional attributes and script/style bodies must still match the previous
source before automatic target alignment; do not bypass a genuine mismatch.

Use an explicit `keep_canonical` review decision for previously approved local
exceptions, including a retired solution still present upstream. This decision
also prevents the importer's automatic creation of a nominally new object.
Record the reason and the earlier approval in the synchronization audit.

## After validation and merge

1. Record the exact integrated canonical commit and accepted audit locations.
2. Fetch its remote branch and inspect the primary checkout again.
3. If local differences remain, compare them with the integrated version and its
   intermediate commits. Do not blindly commit or reapply the entire local tree:
   it may contain obsolete imports, missing translations and old metadata.
4. Before changing that tree, preserve tracked changes, staged state and relevant
   untracked files. Verify the backup by hashes. Keep a durable local Git recovery
   reference as well; a stash alone must not be the only recovery mechanism.
   Leave ignored runtime work, provider results and local configuration untouched.
5. Update the primary checkout by fast-forward. Reapply only independently
   identified local work that remains useful. Archive accepted evidence in
   `review/`, with its original identity and checksums; keep obsolete preparation
   text out of current instructions. Do not restore an earlier canonical state.
6. Commit and publish retained work and procedure updates. If a conflict or an
   unclassified difference requires a decision, report it and obtain that decision
   before declaring completion.
7. Validate the canonical from the primary checkout. Check the applicable exports
   and tests if code or data changed. Confirm that its branch, HEAD and upstream
   agree and that no uncommitted or untracked project work remains, except an
   explicitly documented exception accepted by the project owner.

Final read-only checks from the primary content checkout:

```bash
pushd /path/to/50ohm-contents-ch >/dev/null
git branch --show-current
git rev-parse HEAD '@{upstream}'
git rev-list --left-right --count 'HEAD...@{upstream}'
git status --short --branch
uv run --locked python tools/validate_canonical_model.py
popd >/dev/null
```

Expected: the intended branch, identical local/upstream commits, `0 0`, clean
project status and valid canonical data. These checks use the most recently
fetched upstream reference; fetch it before claiming GitHub synchronization.

The completion report must identify the tested commit, primary checkout status,
retained local work and recovery reference. State separately whether review
branches, comparison baselines, sites and PDFs were updated; none follows
implicitly from a canonical merge.

## Recovery

Keep recovery references local unless publication is explicitly requested. Do
not automatically `stash pop` after synchronization: that would reintroduce the
very intermediate state that was removed. Recover an individual file from the
saved reference into a separate location for inspection. The 22 December
reconciliation record is in
[`review/workspace_reconciliation/2026-12-22/manifest.json`](../review/workspace_reconciliation/2026-12-22/manifest.json).

The final FR/IT review baselines remain a separate end-of-December operation,
after the next German synchronization, translations and human validation. See
[chapter introductions and review baselines](CHAPTER_INTRODUCTION_MARKDOWN.md).
