# Learning material review: initial assessment

Assessment date: **24 November 2026**.
Status: **analysis and proposal only; no implementation authorized yet**.

## 1. Objective

Reuse the German learning-material review experience for French and Italian:
reviewers reserve a section or chapter, edit its Markdown directly on GitHub,
inspect an automatically rebuilt review site, and record review completion.
Reviewed changes then return to canonical through an explicit import.

This concerns pedagogical content. Question-review campaigns and drawing
reviews are separate processes; their progress must not be counted implicitly
as pedagogical-section approval.

## 2. Examined baseline and evidence limits

| Component | Examined reference |
| --- | --- |
| Canonical content branch | `design/object-centric-canonical`, `f0d163bd2c14a1d2c97f70eaf99117f8d2106338` |
| German review branch | `origin/review/de/main`, `fa2117dc6e21fc8935e9337e3ef192c7a1779dbd` |
| Swiss generator branch | `design/object-centric-canonical`, `eaebf82c11cf0fd0e5e8ba5ed3baf580121f767d` |
| Generator main used by the German workflow | `b5d5ea6e0b4f1b54b22bf74f9faa54a4f7b51938` |
| Local workflow-tool branch | `design/object-centric-canonical`, `5c527ef7484fcbffb494890814b8dfd44365f0f7` |
| Workflow-tool origin/main | `f99f1f21cfc51cb466f7c875df1f3577967b3ccb` |

Git references were fetched during the assessment. The workflow-tool backend
under `app/` has no difference between the examined local branch and
origin/main; the item-loading scripts do differ, as described below.

Read-only HTTP checks from uisq confirmed that
`https://50ohm.uska.ch/review_workflow/` serves the GitHub login page and that
the section-widget endpoint returns login markup without authentication.
An HTTP 200 here does **not** establish a successful authenticated review.
The running service's checkout, configuration and exact revision were not
identified. No production database, secrets or authenticated reviewer session
were inspected. Code findings below must not be mistaken for a complete
production-deployment audit.

## 3. Current German mechanism

Three systems cooperate but do not share one transaction:

| System | Responsibility and authority |
| --- | --- |
| Git branch `review/de/main` | Edited Markdown and its commit history |
| Workflow service and SQLite | Reservations, assignees, review stages and transition history |
| GitHub Actions and deployed static site | Rendered preview of a built source revision |

### Editing and embedded controls

The generator's `templates/html/section.html` links directly to
`<repository>/edit/review/de/main/contents/sections/<filename>.md`.
Section and chapter widgets call `/review_workflow/api/widget/<ident>` and
`/review_workflow/api/chapter-widget/<chapter-number>` respectively.

The tracking tool loads section identifiers from `HB.json`. Its `ReviewItem`
key is the section `ident`, with a numeric chapter group and section order.
Neither `ReviewItem` nor `AuditLog` has a language, campaign or reviewed-commit
field. Stage changes update SQLite, not the source Git files.

Stages cover free, first-review reservation/work/completion, and second-review
reservation/work/completion. The normal second review is assigned to someone
other than the first reviewer. Only items marked `Freigegeben` can follow the
normal workflow. Administrator controls can override workflow state.

The page disables the GitHub editing button according to reservation and
assignment state. This is a UI convenience, **not a GitHub file lock**. GitHub
write permissions remain independent from the workflow whitelist.

### Automatic build and publication

On the examined German review branch,
`.github/workflows/review-build.yml` runs on pushes to `review/de/main` and
also supports manual dispatch. It checks out generator **main**, reads the
content checkout, downloads `fragenkatalog_*.json` from the deployment server,
builds the site, checks search artifacts, and publishes with `rsync --delete`
to `/home/dev/50ohm_review/`. It then pulls `review/de/main` in the server's
review worktree used for comparisons.

The source branch, question input, deployment destination and comparison
worktree are German-specific. Simply adding FR/IT trigger branches would not
produce correctly isolated, localized review sites.

### Swiss release behavior

Our current generator branch hides review widgets, the editing link and the
diff button by default. The canonical build wrapper exposes
`--enable-review-workflow`, but enabling it restores the existing German
integration; it does not create language isolation.

The diff template also has fixed German worktree paths. It does not currently
compare each target language against its own review-export baseline.

## 4. Proposed first adaptation — not yet approved

Preserve the familiar review interaction and the generator input interface:

1. Export a fixed canonical snapshot into a French review branch, proposed
   name `review/fr/main`, and an Italian branch, proposed name `review/it/main`.
2. Keep generator-facing paths such as `contents/sections/<German-ident>.md`,
   but put the corresponding localized text in each branch. Renaming these
   files into translated titles is not required for this project.
3. Record a manifest mapping each editable path to canonical object id,
   language and text slot, with baseline hashes and input revisions.
4. Give each language its own review site and independent reservations.
5. Build directly from reviewed branch files; do not re-export canonical text
   over those edits during reconstruction.
6. Import approved results explicitly into the corresponding canonical language.

Two tracking-service options are available:

| Option | Benefit | Cost |
| --- | --- | --- |
| Separate FR and IT instances and databases | Simpler initial isolation; little change to the existing item model | Separate configuration, session handling, user administration and backups |
| One language-aware application | Central multilingual monitoring | Schema, routes, grouping, filters and migration work |

The initial recommendation is separate instances without disturbing the German
service. This is a proposal, not an agreed implementation decision. Sessions
must also be isolated: the existing middleware uses the default cookie name,
so instances on the same host cannot assume their cookies are independent.
OAuth callbacks and reverse-proxy redirects need explicit verification.

## 5. Adaptations required

| Area | Required adaptation |
| --- | --- |
| Generator controls | Configure edit branch, workflow-service URL and comparison URLs instead of German constants |
| Review export | Freeze canonical and supporting input revisions; retain stable canonical identities and path/slot mapping |
| Tracking | Isolate language states and define the sections actually eligible for review |
| Build workflow | Select the correct branch, language resources and question catalog; preserve search validation |
| Deployment | Dedicated destinations and comparison baselines per language, distinct from normal releases and German review |
| Completion evidence | Record which text hash/commit was approved, and detect later edits |
| Import | Target-language-only writes, baseline conflict checks, approval selection, deterministic content checks and versioned audit |

### Critical import limitation

`tools/import_incremental_german_source.py` is explicitly German-oriented:
`apply_source_record()` writes German payloads and can invalidate FR/IT review
states. It has no target-language import option.

**Do not run this importer against a reconstructed French or Italian branch.**
That would write localized text into German storage. Reuse its reviewed-import
principles, not the unchanged command. A target-language importer must preserve
German text, other languages, object identity and protected metadata, compare
against the exact export baseline, and document accepted changes.

## 6. Risks and decisions before implementation

- **Moving German source:** the German/canonical backlog remains unresolved.
  Choose a baseline and a policy for German changes made during FR/IT review;
  do not silently retranslate over human-reviewed corrections.
- **Completion without content evidence:** today a stage transition does not
  prove that Git edits were committed, rendered successfully or inspected.
  Distinguish editing complete, preview built and review approved.
- **Concurrent edits/builds:** reservations do not enforce GitHub locks. Avoid
  an older build publishing after a newer one; expose the built commit and
  use a suitable concurrency/publication strategy.
- **Deployment collisions:** isolate every `rsync --delete` target and status
  file. A localized review build must not replace German review or a release.
- **Scope:** the current item model covers sections. Slides, snippets, general
  UI text, captions and drawing TeX need an explicit inclusion policy; claiming
  a section does not automatically approve those other objects or questions.
- **Inherited eligibility:** `update_status.py` maps specific HB3/HB9 categories
  to availability. The origin/main loader inserts new items as `Gesperrt` and
  updates existing positions; the local branch instead skips existing items
  and inserts using the model's default status. Select behavior deliberately,
  and do not inherit a class-based exclusion without a review-scope decision.
- **Changed structure:** group numbers are publication positions, not stable
  canonical ids. Preserve task history when chapters move or sections disappear.
- **Permissions:** workflow whitelisting does not confer repository access.
  Direct editing requires appropriate GitHub rights. If branch protection
  requires pull requests, define their preview/approval handling separately.
- **Review data retention:** SQLite assignments and audit history are valuable
  persistent data to back up, even though Git owns the reviewed text. Retain a
  versioned approval/import snapshot linked to the reviewed revision.

## 7. Suggested validation milestone

Start with a few sections in one language. Validate the full round trip:
frozen export, reservation, GitHub edit, automatic isolated preview, approval,
deliberate baseline-conflict detection, then audited canonical import.
Verify that normal releases, the other language and German tracking remain
unchanged. Extend the scope only after this end-to-end check is accepted.

No branch creation, schema migration, content export/import, code adaptation,
build or deployment was performed as part of this assessment.

## 8. References

- [Earlier widget assessment and default release behavior](REVIEW_WORKFLOW_RELEASE_AND_MULTILINGUAL_DESIGN.md)
- [Canonical workflows, including German source import](CANONICAL_USE_CASES_AND_WORKFLOWS.md)
- [Canonical model](CANONICAL_DATA_MODEL_REFERENCE.md)
- Workflow tool: `app/models.py`, `app/routers/widget.py`,
  `app/routers/api.py`, `app/workflow.py`, `app/routers/auth.py`,
  `app/github.py`, `app/database.py`, `load_items.py`, `update_status.py`.
- Generator: `templates/html/section.html`, `section-review-widget.html`,
  `chapter-review-widget.html`, `diff.html`, and `src/config.py`.
- German review workflow: `.github/workflows/review-build.yml` on
  `review/de/main`; its search-validation step is absent from the older local
  canonical-branch copy and was verified from the actual review branch.

The local workflow-tool `docs/PROTOTYPE_ASSESSMENT.md` is historical context
about direct canonical integration. Its broader redesign recommendations are
not requirements for the simpler branch/export adapter proposed here.

## Review-site publication prerequisites

The target URL layout is `/50ohm_review/<language>/`, with independent output
and status files for each language. Deploy generated pages and
`generator_status.json` into the same language directory: the status widget
loads that filename relative to the page. Scope every `rsync --delete` to one
language directory, never the parent containing all review sites.

The feedback button uses `.github/ISSUE_TEMPLATE/feedback-<language>.yml`
and prefixes the Issue title with the language and Markdown filename.
The DE/FR/IT forms retain the existing categories, field identifiers and
`review-feedback` label. Publish the new forms on the content repository's
default branch before activating the new links. Keep `feedback.yml` available
for older published pages. Preparing these files does not create Issues or
change the server configuration.

Do not treat these presentation and feedback changes as a complete multilingual
review deployment. Language-specific editing branches, tracking state,
comparison files and audited canonical import still require the adaptations
described above.

The comparison reference directory is named `original`. The deployment must
serve both `/50ohm-diff-worktrees/<language>/original/contents/sections/` and
`/50ohm-diff-worktrees/<language>/review/contents/sections/`. This is a server
publication prerequisite, not a directory created by the generator. Updating
the template alone does not migrate existing server paths.

Workflow widgets use `/review_workflow/<language>/api/widget/<section>` and
`/review_workflow/<language>/api/chapter-widget/<chapter>`. Editing links target
`review/<language>/main`. The local workflow tool supports a configured
`root_path` and returns `request.base_url` in widget HTML for subsequent
requests. Deployment must preserve the language prefix in that URL and isolate
language states and sessions. Generator URL changes do not implement this
service deployment or migrate its database.

FR/IT test exports, frozen section eligibility, synchronization manifests and
local validation are described in [Content review branches](CONTENT_REVIEW_BRANCHES.md).
Live server activation and the future canonical importer remain separate steps.
