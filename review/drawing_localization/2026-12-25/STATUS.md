# Alignment status — 25 December 2026

## Accepted source and canonical content

The current synchronization branch is `sync/german-content-20261223`.
The accepted German import freezes `review/de/main` at
`e51a39799229b089861d88ab49173d47dbcd2b47`, retrieved for the 23 December
synchronization. This is the source boundary for the completed translations;
it is not a claim of alignment with the latest upstream tip.

The locally known `origin/review/de/main` is already newer:
`99693ffb8` (24 December, “% Aufbauvorschlag”). No network refresh or additional
source import was performed for this report. Its later changes remain outside
this accepted import and will be evaluated during the next synchronization.

French and Italian translations for the accepted scope are integrated through
commit `898061eb0`, following DeepSeek translation, deterministic validation,
independent Luna review, arbitration and explicit ISQ validation. The two open
terminology choices retain **modulation**. Final arbitration: 576 retained
findings, 60 rejected, zero unresolved; 509 consolidated field replacements.
The recorded model validation covers 2,369 objects, with zero errors/warnings.
These approvals do not replace the subsequent human learning-content review.

## Drawings and images

The scoped TeX workflow is complete for drawing **1113**: existing FR/IT labels
are preserved in the updated German layout, and both SVGs have been regenerated.
Structure validation: 2 files, zero issues. Rendering: 2 SVGs, zero failures,
zero skipped. German assets and metadata are unchanged. Agent visual inspection
found no overlap; human visual approval is not implied.

New photo **1010** remains the shared locator map, with multilingual geographical
names. Its translated descriptions are integrated; its image is unchanged.
The local drawing-review export contains 917 drawings, with explicit variants
DE 917 / FR 275 / IT 275. Missing explicit variants use the documented fallback;
these counts are not a count of untranslated text-bearing images.

## Question pool

Current question revision: **Revision_3.1.0**, pointing to
`8670668dcd51d18ded11ebe0c4830e84ecdd2fc1`.
The local question checkout is clean and matches its locally recorded upstream.
The maintained status monitor reports 1,672 questions in each of FR and IT,
all 1,672 marked approved, zero awaiting review. This describes canonical status,
not a new independent review performed for this report.
The BD211 answer-key feedback remains pending owner confirmation; no answer-key
change was made as part of the content/drawing import.

## Publications and review branches

The local site-release manifest still identifies **Beta-2026-12-08**, based on
question revision **Revision_3.0.10** and content commit `386879832`.
It therefore does not publish the newly integrated content or Revision_3.1.0.
No live-server validation or deployment was performed in this operation.

The locally recorded review tips remain FR `ea358e31f` (23 December) and
IT `46cee15ff` (21 December). Neither branch has been refreshed by this operation.
The current PDF publication has not been inspected or regenerated in this step;
no claim is made that PDFs already contain Revision_3.1.0.

## Remaining actions

1. Evaluate any additional German changes for the planned final synchronization;
   import and translate only its explicitly accepted scope.
2. Build and validate the three official sites with the supported generator and
   the intended question tag; publish under a new `Beta-YYYY-MM-DD` identity.
3. Refresh/recreate FR/IT review branches as the separately authorized initial
   review export, preserving the German workflow. Establish new dated baselines,
   section-level German first-review eligibility, and required Morse labels.
   Follow `docs/CONTENT_ALIGNMENT_TRANSLATION_REVIEW_PLAN.md` and
   `docs/CHAPTER_INTRODUCTION_MARKDOWN.md`; do not move historical baseline tags.
4. Generate the intended question PDF revision when requested.

## Local work outside this drawing commit

Two existing content documentation edits describing the Morse-label reset
follow-up remain uncommitted and preserved. The translation-tool checkout also
has one local commit ahead of its recorded remote and four modified files for
source-format validation fixes; these were not included in this content push.
The orchestrator command log is updated locally. These outstanding changes are
reported explicitly rather than treating every repository as clean.

The drawing commit contains only localized drawing assets, dated evidence,
this status report and the content-translation README cross-reference.
