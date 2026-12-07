# Validated FR/IT content translation integration

This integration freezes the German source at f125dc9286b70649ca5be0f3a1a6494d85d2f3be. Later German upstream commits are outside this campaign.

ISQ approved the Codex arbitration and entered both human decisions in the preserved workbook. Keep French national digit pronunciation; preserve the translated invoice descriptions in FR/IT rather than restoring German words. The invoice chevrons are not meaningful HTML tags.

The source-import audit selects 230 objects and one structure node. Translation candidates contain 464 FR and 463 IT derived units. Luna assessed 276 review items; Codex retained 284 findings, rejected 47 and presented three findings representing two human decisions. ISQ rejected the three remaining Luna replacements, giving 284 retained and 50 rejected findings.

`human_decisions.xlsx` preserves the exact operator-edited workbook. `review_validated.xlsx` consolidates those answers into the existing import format. Original Luna proposals remain unchanged.

The question source for review exports is Revision_3.0.10, with all 1665 Italian questions approved; French question review remains partial (527 approved, 1138 pending). This content operation does not change question text or question review states.

ISQ confirmed that the French reservations were tests and released them all. A subsequent read-only check confirms zero assignments and blank stages in all 380 sections for FR and IT. French audit history (28 events) is preserved; no editorial corrections were performed. PR preparation does not reset databases, update comparison originals, merge or deploy.

## Remaining independent work

Embedded drawing TeX labels and localized SVG refresh are a separate, unfinished workflow. The present translation campaign covers textual descriptions but does not claim to translate those TeX labels. Do not describe this snapshot as aligned with German commits newer than the frozen source. Review branch baselines and workflow eligibility need coordinated server updates when the review PRs are accepted.

## Verification

All 464 FR and 463 IT cached units match the frozen German source exactly and pass the unit-level formatting contract before writes. Guarded arbitration dry-run and apply both report 334 findings, 263 unique corrected fields, 50 rejected findings and no unresolved decisions. German source hashes remain unchanged. The canonical model has zero errors and zero warnings.

The whole-canonical formatting audit has 34 errors and 55 review signals. Within this campaign, nine errors are unchanged quotation styles in existing HTML segments not retranslated by this campaign; two are false positives caused by unbalanced dollar examples in the German sandbox section (the numbered paragraph exists in all languages). The other 23 errors are outside the selected object scope. `verification.json` records each scoped disposition: there are no unexplained newly introduced hard errors. This audit does not certify the semantic quality of unchanged historical content.

## Review PR proposals

Each language update has 240 canonical changes and 4070 unchanged payload files,
with no reviewer-only changes or three-way conflicts at the recorded remote tip.
Both exported question catalogs exactly match Revision_3.0.10. Deployment
workflows, build configuration and initial export manifests are unchanged.

The French reservation-related draft hold is cleared: all test reservations
were released and ISQ confirmed no editorial work. `reservation-clearance.json`
records the read-only verification. No database, deployed site or comparison
worktree was modified by the agent.

Preparation tests: 20 source-import/export/update-planning tests pass. The
translation review, import and source-format tests passed earlier (118 tests).
The staging wrapper validated FR and IT inputs without generating or publishing
a full site. A complete production site build was not launched in this stage.

## Pull requests

- [Canonical integration #78](https://github.com/USKA-FOS/50ohm-contents-ch/pull/78) targets `design/object-centric-canonical`.
- [French review refresh #79](https://github.com/USKA-FOS/50ohm-contents-ch/pull/79) targets `review/fr/main` and is ready for review after all test reservations were released.
- [Italian review refresh #80](https://github.com/USKA-FOS/50ohm-contents-ch/pull/80) targets `review/it/main`.

ISQ explicitly requested merging review PRs #80 (IT) and #79 (FR); both are merged and their build/deploy workflows were in progress at the recorded check. Canonical PR #78 remains unmerged. Comparison baselines and eligibility server updates remain separate operations. Local primary working-tree changes were preserved; accepted canonical changes are committed on the integration branch, not silently applied to the target branch.

## Review merge execution

- IT #80: merge `208d5b3b57f303dec3d6ca18c0f674c365496fc8`, [build](https://github.com/USKA-FOS/50ohm-contents-ch/actions/runs/47889379903).
- FR #79: merge `cbe405fb1bfb8246feab5d1ddac2a85688ea7886`, [build](https://github.com/USKA-FOS/50ohm-contents-ch/actions/runs/47889470111).

Both merges used the reviewed head SHA and a merge commit, retaining the recorded pure export baseline as an ancestor. The operator follows the builds. No completion or successful deployment is claimed by this execution record.
