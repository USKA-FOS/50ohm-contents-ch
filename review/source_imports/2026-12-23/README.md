# German content synchronization preparation — 23 December 2026

Status: **German canonical import completed and validated through step 4**.
Working branch: `sync/german-content-20261223`. The complete frozen German
source has been merged into this branch and imported into its canonical. The
main canonical branch and live review branches remain unchanged. This is the
23 December stage of the end-of-December synchronization.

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

## Git integration completed

The merge presented the two expected add/add conflicts outside canonical:

- `generator_extra_content/de/labels.json`: parsed JSON values are already
  identical; preserve the current formatting and values.
- `generator_extra_content/de/templates/html/header-language-controls.html`:
  the source hard-codes DE/FR/IT while the canonical branch uses configured
  `languages`. Preserve the configurable implementation. This is a runtime
  template difference, not an untranslated German text. ISQ explicitly approved
  both proposed resolutions on 23 December.

Both resolutions were applied only to the named files and verified. Source
integration is the separate merge commit `1e5d4c822`; it did not itself modify
canonical payloads. No repository-wide ours/theirs policy was used.

## Approved import and verification

ISQ approved the full inventory, the two conflict resolutions and execution
through step 4. The original document annotation is retained in
`operator-decisions.json`; the complete approved workbook is archived here as
`german-source-import.review.xlsx`. Its 445 decisions were reopened and checked
before applying. The post-merge dry-run exactly matched the approved plan.

- All **445** accepted object/structure changes imported; none skipped or removed.
- All **471** incoming source paths accounted for, including all 23 chapter
  introductions, the ToC and the external German label resource.
- Post-import plan: **2279 unchanged source objects**, zero remaining candidates.
- Canonical validation: **2369 objects, zero errors and zero warnings**.
- All existing object IDs retained; only photo `ph_e82e83123664` is new.
- **16 tests passed**: incremental German import and chapter Markdown handling.
- Source bytes were preserved, including source whitespace. No German wording,
  formulas, labels or formatting were corrected locally.

Existing FR/IT Markdown texts and media payloads were retained byte-for-byte.
The existing importer aligned 16 translated HTML payloads (eight includes) to
the German skeleton. HB's FR/IT structure files were updated according to the
existing policy: changed titles/introductions use German fallback text and
42 structure node IDs are reported as pending. These fallback values are **not
translations or approvals**. All actual target payload changes and hashes are
listed in `post-import-verification.json`; earlier language text remains in Git.
No translation requirement has yet been manually arbitrated.

Accepted evidence:

- `operator-decisions.json`: explicit authorization and workbook hashes;
- `german-source-import.review.xlsx`: complete approved candidate list;
- `german-source-import.json`: applied import and review-state transitions;
- `post-import-verification.json`: complete incoming-path coverage, data hashes,
  target effects and verification results.

The original recovery tag remains local. An additional local recovery tag,
`before-german-canonical-apply-2026-12-23`, identifies the clean source merge
immediately before canonical apply.

## Agreed continuation

Stop here at step 4. Next, integrate the separately supplied question-pool
changes. Only afterwards generate the German site and the image-review output
for ISQ's examination. After that examination, determine which changed content
and drawing labels actually require translation. Do not launch translation or
review providers merely because the import audit lists candidates.

On 31 December, fetch and freeze a new German SHA and account for changes since
this newly accepted source. Keep this run's audit and provider inputs separate
from that later delta. Use new task identities for changed translation inputs.
Finish the overall synchronization with the documented primary-checkout
reconciliation and separately authorized review/release operations.

No question-pool changes, new rendered SVGs, site build, review-branch export,
workflow reset, release, publication or PDF build has been performed in this
stage. Preserve FR/IT human-review changes, including the French solution test
edit, when their later integration is addressed.

## Checkpoint before translations

The German build comparison is recorded in `german-build-validation.md`,
`german-build-validation.json` and `german-build-diagnostics.json`. It used the
frozen 1,665-question snapshot recorded in that report; the later 23 December
question update is a separate checkpoint and does not invalidate that comparison.

The operator-provided French video-management source is retained as
`video-content-management-source.fr.md` (SHA-256 `54cea3437cfe64ba3a9f1b48ff681e5e16b546bef7892d4ddd8e0c44b58e4378`).
The published English document remains `docs/VIDEO_CONTENT_MANAGEMENT.en.md`.
The source-import recovery reference names the verified existing local tag.
