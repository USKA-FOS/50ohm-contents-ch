# German content synchronization preparation — 23 December 2026

Status: **inventory and both Git resolutions approved; execution through step 4 authorized**.
Preparation branch: `sync/german-content-20261223`. The existing canonical branch
and live review branches have not been merged or replaced. This preparation is
for the complete end-of-December synchronization, not a partial source import.

## Protected and frozen inputs

| Input | Commit/reference |
|---|---|
| Canonical starting state | `ea59acd983b88c979501c3e45b636f7d44f1f9c7` |
| Last accepted German content source (7 December) | `1e9aae9ecc2a90c046c1b212e5f35e5cdb3c793b` |
| Frozen German source for this preparation | `e51a39799229b089861d88ab49173d47dbcd2b47` |
| Local recovery tag, not published | `before-german-source-sync-2026-12-23` |

`preparation.json` records the source commit date, actual remote-ref update time
and snapshot-recording time separately. These dates are not interchangeable.
The German remote branch was fetched and verified before the source was frozen.
Later upstream commits are a separate delta; do not silently enlarge this run.

## Full incoming scope

There are 336 source commits and 471 changed/added/renamed file paths since the
accepted source. These are Git counts, not translation units or new documents.

| Source category | File paths | Canonical treatment |
|---|---:|---|
| Sections | 190 | 190 changed section objects |
| Slides | 187 | 187 changed slide objects |
| Solutions | 55 | 55 changed solution objects |
| HTML includes | 10 | 10 changed include objects |
| Chapter Markdown | 23 | Existing chapter introduction slots, not new objects |
| `toc/HB.json` | 1 | Changed HB curriculum structure, including introduction/title changes |
| Drawing 1113 | 2 | One changed drawing: TeX and SVG |
| Photo 1010 | 2 | One new photo: PNG and description |
| External German UI labels | 1 | Already semantically identical to current canonical-branch resource |

The importer reports **444 changed objects/structures, one addition and 1835
unchanged objects**, with no deletion, ambiguous rename or blocking error.
Its 445 translation candidates are **not 445 provider units**. Technical/layout
changes and unchanged translated HTML segments must be distinguished when the
actual translation units are prepared. It currently identifies 42 pending
structure nodes in HB.

A second dry-run against the accepted 7 December source confirms all 2278 modeled
source objects already match canonical. Only the HB structure differs from that
old source because the chapter publication migration has since been accepted.
The new inventory is therefore not replaying a forgotten old object import.

## Drawings and photos

- Drawing **1113** retains the same three German labels: `Reaktives Nahfeld`,
  `Strahlendes Nahfeld`, `Fernfeld`. Its change enlarges labels/formulas and
  changes `\frac` to `\dfrac`. Import the German source without rewriting it;
  assess carrying forward existing FR/IT labels into the updated TeX geometry,
  then render and verify the language SVGs through the established process.
- New photo **1010** illustrates the Maidenhead locator field JN. Its German
  description is new translation input. Check the actual image for embedded
  text before deciding whether image localization is necessary.

## Git integration prerequisites

A `git merge-tree` preview detects two add/add conflicts, outside canonical:

- `generator_extra_content/de/labels.json`: parsed JSON values are already
  identical; preserve the current formatting and values.
- `generator_extra_content/de/templates/html/header-language-controls.html`:
  the source hard-codes DE/FR/IT while the canonical branch uses configured
  `languages`. Preserve the configurable implementation. This is a runtime
  template difference, not an untranslated German text. ISQ explicitly approved
  both proposed resolutions on 23 December.

Resolve these explicitly during the source merge; never use a repository-wide
ours/theirs policy. Commit source integration separately from canonical import.
No merge has yet been executed.

## Approval and next steps

The established importer requires an explicitly reviewed candidate workbook
before `--apply`. The existing exporter produced all 445 candidates in the
orchestrator's ignored `tmp/content-sync-20261223/german-source-import.review.xlsx`.
Its checksum is recorded in `preparation.json`. No import approval is implied
by a default decision prefilled by the exporter.

1. Validate the full inventory and workbook decisions, including drawing 1113,
   the photo addition and HB structure. Archive the approved workbook with the
   accepted import, not merely under `tmp/`.
2. Merge the frozen German source into this branch with the two explicit
   resource resolutions; recheck that the candidate plan has not changed.
3. Apply the approved workbook using the existing importer; preserve stable IDs
   and target translations according to the documented import policy. HTML
   skeleton alignment may carry forward exact unchanged translated segments.
4. Validate canonical and verify every incoming source path is accounted for.
   Commit canonical changes and the accepted source audit together.
5. Prepare FR/IT text and drawing translation from that accepted audit, using the
   normal independent translation/review/arbitration/human-validation pipeline.
   Provider calls remain operator-launched. Do not infer a new model or settings.
6. On 31 December, fetch a new frozen German SHA, import only the additional
   changes since the latest **accepted** source, and handle affected translations
   again with new task identities. Finish with the documented primary-checkout
   reconciliation and separately authorized review/release operations.

Do not export into FR/IT human-review branches automatically: their changes,
including today's French solution test edit, must remain recoverable. No question
pool changes, provider requests, reset, deployment, release or PDF build has
been performed as part of this preparation.
