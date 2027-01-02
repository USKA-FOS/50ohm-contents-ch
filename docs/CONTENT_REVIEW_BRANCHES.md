# French and Italian learning-material review branches

For the proposed full German alignment, translation, release and review-branch
refresh sequence, see [the action plan](CONTENT_ALIGNMENT_TRANSLATION_REVIEW_PLAN.md).
The accepted German snapshot and validated translations are consolidated on the
integration branch. Review refreshes are proposed through separate PRs, with no
automatic reset or deployment.

`review/fr/main` and `review/it/main` hold language-specific generator inputs
exported from the canonical content. Reviewers edit section Markdown in these
branches. The canonical model remains the source for publication and later
updates. Importing FR/IT reviewer changes into the canonical is not implemented
by these preparation tools.

After initialization, these branches are upstream review inputs, not recurring
canonical export outputs. Their own commits rebuild their review sites.
Publishing the normal site-release must not export text back into active review
branches. Any subsequent canonical-to-review refresh is a separate exception
requiring explicit authorization and preservation of human work. The initial
export is handled independently from normal review-to-canonical repatriation.

The operator confirmed the current FR/IT exports were tool tests with no human
work. For the planned alignment operation, refreshing/recreating them as the
first real review cycle is planned after translation. For this one-time training
transition, follow the [fresh initialization procedure](REVIEW_FRESH_START_AFTER_SYNCHRONIZATION.md):
archive the test state, then prepare replacement branches from final exports.
Preserve deployment configuration and historical references.
ISQ confirmed that the French reservations were tests and released them all.
A subsequent read-only server check confirms zero assignments and blank stages
for all 380 sections in both languages. The 28 French audit events remain as
test history, not evidence of editorial corrections. These observations must be
rechecked before replacement. Back up existing databases and use an inspected
reset procedure; do not blindly initialize an existing database again.

## Current real-review baseline — 2 January 2027

Training has ended. Both branches and original comparison worktrees use the
validated public-beta canonical exports. Each workflow has 377 eligible sections,
initially blank/unassigned, with the five existing accounts and rights preserved.
Both deployments succeeded. The old test branches and private databases are
archived; historical start tags are unchanged.

| Language | New baseline commit | Dated start tag |
|---|---|---|
| FR | `3b05268b875c06c23eba69fc4b7dc7497954f347` | `Start_of_Revision_fr_2027-01-02` |
| IT | `2306f691a80b6b8de1698e1fd0f655259b7e939d` | `Start_of_Revision_it_2027-01-02` |

Execution evidence: [fresh-start record](../review/fresh_start/2027-01-02/README.md).
These are now upstream inputs for real review. Do not reset or overwrite them
as part of another publication. Earlier test observations below are historical.

## Question comparison baseline for FR/IT

Each review branch compares its own language catalogs, independently from the
German review and independently from `show_rationale: false`:

```json
{
  "questions": "fragenkatalog_4.json",
  "questions_upstream": "fragenkatalog_4pre.json",
  "show_rationale": false
}
```

Both files are under `contents/questions/`. At the 2 January real-review start
they contain identical language-specific catalogs from
`v1.0.0-beta.1-qp1`, so no question differences are highlighted initially.
The reference is recorded by the immutable `review/initial-export.json` and
the dated `Start_of_Revision_fr_2027-01-02` /
`Start_of_Revision_it_2027-01-02` tags.

| Language | SHA-256 of the frozen `fragenkatalog_4pre.json` |
|---|---|
| FR | `d23c46a9f1a81ad18b7bbc253bb95f0c076e2c25c105eea1cc32156a588b0c2f` |
| IT | `b800cb404efc6ee2373c24279e7a1fb7f487cc295de336f5675b47d8e4f6bc6c` |

When loading a later approved question catalog into either review branch:

1. Update **only** `contents/questions/fragenkatalog_4.json` in that language.
2. Keep `fragenkatalog_4pre.json`, its initial export hash and dated start tag
   unchanged. Verify the frozen hash before committing. Preserve pedagogical
   reviewer edits and the per-language build configuration.
3. Commit/push the current catalog update. The existing Actions workflow rebuilds
   that review site. Modified question and answer text is compared with the
   frozen reference; removed text is red and added text is green.
4. Differences accumulate against this same starting point until an explicit
   decision establishes a newer reference. Do not roll the reference forward
   automatically on each catalog update.

The normal canonical publication wrapper intentionally stages both catalog
filenames from the selected current question pool, producing no comparison.
Do not copy that entire staged question directory over an active review branch:
that would silently overwrite its frozen comparison reference.

This existing highlighting covers rendered question/answer text. It is not an
image-content comparison and does not create pages for unreferenced questions.
No German source/catalog or workflow database change is required.

## Eligibility and isolation

A section is eligible only when its German workflow stage is `1F`, `2W`, `2A`
or `2F`. Blank, `1W`, `1A`, missing and unknown stages are blocked. This is a
section-level gate: an unfinished German section does not block its neighbours
or its whole chapter. Each branch README explains this rule.

The German snapshot records workflow progress, not the exact commit approved by
a reviewer. The workflow currently does not store an approved content hash.
The gate is frozen at export time, not automatically refreshed on every build.
Refreshing it later must preserve target-language stages, assignments and audit
history. Do not initialize an existing database again.

FR and IT use separate branches, databases, comparison directories and build
outputs. Their review stages start blank, with no assignee. German stages are
eligibility evidence only and never become target-language approvals.

## Export and evidence

First stage each language through the existing canonical build wrapper. This
checks question-catalog synchronization and does not change canonical data:

```bash
pushd /home/jjcarron/proj/50-Ohms/ham-translator >/dev/null
pushd 50ohm-contents-ch >/dev/null
for language in fr it; do
  env UV_CACHE_DIR=../tmp/uv-cache-contents uv run --locked python \
    tools/run_multilingual_canonical_build.py --skip-build --language "$language" || break
done
popd >/dev/null
popd >/dev/null
```

Take a read-only snapshot of the German workflow containing `captured_at` and
`items` (`id`, `stage`, `status`, `updated_at`). Do not export users, sessions,
OAuth settings or credentials. The current server database is
`/home/dev/50ohm-review-workflow-tool/de/review.db` on `uisq`; use SQLite
read-only mode and one read transaction for a consistent snapshot.

Prepare a new **empty** directory; a new no-checkout Git worktree is accepted.
The output must never be an existing review checkout with reviewer changes.
Example for a new candidate export, from the orchestrator:

```bash
pushd /home/jjcarron/proj/50-Ohms/ham-translator >/dev/null
pushd 50ohm-contents-ch >/dev/null
env UV_CACHE_DIR=../tmp/uv-cache-contents uv run --locked python \
  tools/prepare_content_review_branch.py prepare \
  --input work/generator-input/fr \
  --output ../tmp/content-review-candidate/fr \
  --canonical-repo . --language fr \
  --german-snapshot ../tmp/content-review-test-20261206/german-workflow.json \
  --question-repo ../50ohm-question-pool --generator-repo ../50ohm-generator
popd >/dev/null
popd >/dev/null
```

Use `it` for the Italian input, output and language. Replace the snapshot with a
new capture when refreshing German eligibility. Use the same captured snapshot
for both languages when comparing their eligibility.

Each export contains:

- `contents/`, `toc/`, `generator_extra_content/`, `latex/` and `LICENSE`.
- An English README with the eligibility and update rules.
- `review/initial-export.json`: immutable initial baseline.
- `review/manifest.json`: last accepted synchronization baseline, initially identical.
- `review/german-workflow.json`: dated German eligibility evidence.
- `review/build-config.json`: explicit review configuration and target-language catalogs.

The manifests record content/question/generator commits, the exporter hash,
export file hashes, section eligibility, and mappings to canonical text slots,
including German and target text hashes. Exported publication JSON payloads
match the selected language; serialization whitespace may differ.

For active real reviews, keep the first export commit and all subsequent review history. Do not reset the
branches from the canonical, delete/recreate their databases, force-push them,
or enable an unchanged copy of the German deployment workflow. The preparation
command does not install Actions workflows. The published FR/IT branches have
their own language-specific workflows; preserve those when accepting updates.

## Safe update planning

After synchronizing the German canonical and translating affected content,
prepare a separate fresh candidate directory. Compare it with the current review
checkout, using the latter's **last synchronization** manifest as the base:

```bash
pushd /home/jjcarron/proj/50-Ohms/ham-translator >/dev/null
pushd 50ohm-contents-ch >/dev/null
env UV_CACHE_DIR=../tmp/uv-cache-contents uv run --locked python \
  tools/prepare_content_review_branch.py plan-update \
  --review-root ../tmp/content-review-test-20261206/branches/fr \
  --candidate-root ../tmp/content-review-candidate/fr \
  --report ../tmp/content-review-test-20261206/fr-update-plan.json
popd >/dev/null
popd >/dev/null
```

| Result | Meaning |
|---|---|
| `unchanged` | Baseline, reviewer and candidate match. |
| `canonical_change` | Only the canonical export changed; includes additions. |
| `reviewer_change` | Only the reviewer changed the file, including reviewer deletion. |
| `already_aligned` | Reviewer and candidate reached the same content. |
| `conflict` | Reviewer and canonical differ from the baseline and from each other. |
| `canonical_removal` | Canonical removed a file still unchanged by the reviewer. |
| `translation_required` | German changed but the canonical target text did not; reviewer bytes are retained. |

The report also lists section gate changes/removals. It is read-only: it does
not apply even apparently safe updates, advance baselines, modify a database or
write canonical data. Applying an accepted synchronization and importing human
reviews remain separate stages. Stable section paths are the current export
contract; renames appear as removals/additions and require examination.

## Local test snapshot — 6 December 2026

Canonical content: `bb61575896861a77c5733e31015f4d5a5ec8ff7d`.
Question pool: `ca221e3e4a6066531ac6c2191f7352c26c19ef2d`.
Generator: `c604ccac2d6723bfc2eeb37d1b45ba477728a96b`.

| Branch | Initial commit | Worktree under orchestrator |
|---|---|---|
| `review/fr/main` | `5e55cf713918b45144805c79941cd9fec9a32357` | `tmp/content-review-test-20261206/branches/fr` |
| `review/it/main` | `a1d4eacad23e4229695d3b4aa2bf5602d8e67f55` | `tmp/content-review-test-20261206/branches/it` |

Both branch commits descend from the German review branch at
`f9c4cfd594ddb8c000ccc69a367220bff9db75a7`, but their files are replaced by the
current canonical export, not imported from that German review revision.
The canonical working branch is left checked out and untouched.
Both test branches are published on `origin` and contain a language-specific
automatic build/deployment workflow. See the deployment state below.

Each language has 380 sections: 343 eligible and 37 blocked. Both isolated local
workflow databases have 380 blank, unassigned review stages. All 380 sections
have a generated NEA page. Both site builds succeeded with 1,181 HTML files.
The builds report 1,036 unresolved-reference messages (370 distinct) per
language in the exported inputs. These are recorded, not repaired by this task;
successful generation does not mean that every content reference resolves.

Tests: 13 preparation/update tests and one workflow initialization/API test pass.
The API test verifies HTTP 403 for a blocked section, chapter reservation that
skips blocked sections, and preservation of assignments/audit data when an
existing database is refused. It uses a synthetic user in an isolated test app,
not real GitHub authentication. Initial real-export update plans contain 4,287
unchanged payload files per language.

Evidence lives under `tmp/content-review-test-20261206/`: source snapshot,
build logs, `test-result.json`, initial update reports, isolated workflow
databases and local sites. Git stores the branch inputs and initial manifests;
generated HTML and databases are not committed.
HTTP checks return 200 for the portal, both home pages, sample section pages,
question indexes and language-specific comparison Markdown. The local preview
is served on `http://localhost:8767/`.

Serve the test directory (not the home directory):

```bash
pushd /home/jjcarron/proj/50-Ohms/ham-translator >/dev/null
python -m http.server 8767 --bind 127.0.0.1 \
  --directory tmp/content-review-test-20261206/site
popd >/dev/null
```

Open `http://localhost:8767/`. FR and IT pages and initial comparison files are
served; the initial diffs are empty. This is a static preview with no live
login/reservation service. Separate databases and reservation rules are tested
locally. Before activation on ISQ, configure separate language services,
sessions/cookies and OAuth callbacks, publish `original`/`review` files, and
configure a language-specific automatic build. Do not share the German database.
GitHub write privileges and administrator overrides are not Git-level locks.

The initial export did not synchronize German source, translate content, import
canonical data or publish an official release. FR/IT services were subsequently
prepared by the server-side agent, followed by the deployments below.

## Automatic review deployment

Pushes to `review/fr/main` and `review/it/main` build and publish only the
corresponding review site. `.github/workflows/review-build.yml` follows the
German workflow, with explicit branch/language configuration and the catalogs
already committed in the language branch. It does not download German catalogs.
The configured navigation languages are `de`, `fr`, `it` for both branches:
German remains accessible as the source even from a translated review site.
`default_language: de` selects a fallback; it does not add a navigation button.
This is also the default emitted by `prepare_content_review_branch.py`.

The workflow checks out content at the triggering commit and the normal
generator's `main` branch. It installs locked dependencies, reads
`review/build-config.json`, verifies its language against the manifest, sets
runner-relative input/output paths, and checks generated search indexes.
Builds of the same review branch do not deploy concurrently.

Before transferring, it requires free disk space of twice the generated build
size plus 512 MiB. Deployment is scoped to
`/home/dev/50ohm_review/<language>/`. The corresponding review worktree must be
clean and on the expected branch; it is updated with an explicit
`git pull --ff-only origin review/<language>/main`. No upstream configuration
is required. The workflow never modifies `original`, initializes a workflow
database or imports canonical content.

| Language | Workflow commit | First successful Actions run |
|---|---|---|
| FR | `f9505d7488662bf0513ab7c975c569330f1c22bb` | `47674953954` |
| IT | `56d2287d5b86a9595166d2e08b58735e14299721` | `47675408583` |

Navigation follow-up: FR `1c24f967a7f91a63ba39931a11c81618d6736e20` and IT
`18f5bcb33bc5741ac93e3921ef83835d35f980c5` explicitly include DE in the language
list. Runs `47676089894` (FR) and `47676090018` (IT) completed successfully.
Read-only checks of deployed home and sample section pages confirm all three
buttons and the correct active language. Existing language-switch JavaScript
preserves the page when switching back to the German source; its tests pass.
No generator code or German review content changed for this correction.

Both initial runs completed successfully on 6 December 2026, including search
validation, disk preflight, deployment, clean fast-forward worktree update and
completed build status. Read-only checks on UISQ found 1,181 HTML files per
language, correct widget/edit/diff language paths and present relative search
indexes. Original worktrees remain clean at the initial export commits.

Public review pages:

- `https://50ohm.uska.ch/50ohm_review/fr/index.html`
- `https://50ohm.uska.ch/50ohm_review/it/index.html`

Both return HTTP 401 without Basic Auth credentials, as intended. Authenticated
visual, OAuth and reservation end-to-end checks remain for an authorized user;
successful builds do not establish those checks. The server-side agent reports
independent instances on FR port 8083 and IT port 8082, separate session settings
and 380 initialized items per database (343 available, 37 blocked). Those
server configurations were prepared outside this development-side deployment.

After both deployments, free space was 2,331,291,648 bytes (about 2.17 GiB).
Capacity remains limited; the workflow preflight stops deployment when its
reserve is not met. Python 3.10 reported by the server agent is a separate
workflow-service maintenance issue; the site builds use the generator's locked
Python 3.14 environment on GitHub Actions. No server runtime was changed here.

Deployment evidence is under orchestrator
`tmp/content-review-deploy-20261206/`: local workflow validation,
`fr-jobs.json`, `it-progress.json` and `deployment-result.json`.

## Validated update prepared on 7 December 2026

The prepared exports use the accepted German source snapshot `f125dc928` and
human-validated FR/IT content translations. Question catalogs are pinned to
`Revision_3.0.10`. The current German eligibility snapshot gives 342 eligible
and 38 blocked sections; eligibility is not translation approval.

The three-way plans compare current published review branches against their
accepted manifests and fresh canonical exports. Infrastructure, workflows,
language navigation and `review/initial-export.json` must remain unchanged.
Each update records a pure export baseline commit for a later coordinated
`original` worktree update. Preparing or pushing a PR branch does not change
workflow databases or trigger the deployment restricted to review/*/main.

FR and IT now have no reservations or review stages. Before merging, fetch
again and recompute the plan if reviewers have committed changes. Preserve
audit history and coordinate content, eligibility and comparison-baseline
updates. The reservation-related draft hold on the French PR is cleared.
