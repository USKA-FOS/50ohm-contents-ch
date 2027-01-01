# Final public-beta German synchronization

## Current state

Working branch: `sync/final-public-beta-20261231`.
Frozen German input: `release/v1.0.0-beta.1-de` at
`df833f1490150020648c1a26252191dcdc1fa832`, dated 31 December 2026, 18:47:58 CET.
The primary local canonical checkout is the working branch; no stale secondary
checkout needs to be copied back. The raw German publication branch is unchanged.

Imported 348 candidates; canonical validation: 2,377 objects, 0 errors, 0 warnings.
Retained four approved AA106/AD426 exceptions, then applied the previously
authorized BD211 publication hold in both repositories. A fresh comparison finds
only those six intentional object-level differences, with no unexpected delta.

| Area | Result |
| --- | --- |
| German text, chapter/edition structure, media | Frozen source imported, except documented local corrections. |
| AA106/VO018 and AD426 | Retirements and 13 dB / 20 W calculations retained. |
| BD211 | Archived inactive in question-pool; six source/target markers and two reference records removed. No associated solution. |
| Question presentation | EI305/EI306 records imported; duplicate EI303 excluded, AI307 retained. Updated metadata has 1,752 entries including historical records; active question count is 1,671. |
| Slide layout metadata | All 330 records match the frozen source. |
| Generated question data | All 5 catalogs and 2 presentation exports rebuilt/checked. No question revision/release tag moved. |
| German runtime extra content | Frozen home template and label changes imported; local quiz labels and generic configured-language selector retained. |
| FR/IT translation/media review | Prepared; not yet translated or approved at this synchronization stage. |
| Sites, PDFs, review branches/databases | Not refreshed or deployed by this synchronization. Existing local previews still show the preceding snapshot. |

The record counts for metadata files are not counts of active questions.
Known catalogue/render-image differences remain preserved; the final image
selection review still applies. A successful structural validation is not
translation approval or publication acceptance.

## Next stage

1. Process the scoped FR/IT translations and the separate runtime home templates;
   verify glossary rules before provider calls. Use the standard independent
   review/arbitration/human-validation sequence.
2. Localize/verify seven TeX drawings and regenerate required SVGs; descriptions
   follow the ordinary text pipeline. Nineteen text candidates were extracted.
3. Run final deterministic DARCdown/technical checks and resolve the retained
   marker/anchor and terminology findings. Verify legal/general pages and media.
4. Recover the BC107/BC108 human-review campaigns before selecting the final
   question revision. Preserve approved AI103 and EG223 corrections.
5. Complete generator/metadata-wrapper rollout, build public-profile DE/FR/IT,
   verify no BD211/retired-question leakage, then perform the coordinated
   publication/PDF/review-initialization steps. No automatic server reset.

## Evidence and recovery

- Source import and explicit decisions:
  `review/source_imports/2027-01-01-final/`.
- BD211 overrides: `review/question_updates/2027-01-01-bd211/` and the matching
  question-pool accepted audit.
- Text scope: `review/content_translations/2027-01-01-final/`.
- TeX scope: `review/drawing_tex_translations/2027-01-01-final/`.
- Local recovery references include `before-final-public-beta-sync-20261231`,
  `before-frozen-german-import-20261231`, `before-final-source-apply-20270101`
  and `before-bd211-publication-hold-20270101`. Pending pre-import local work was
  archived and hash-verified before its approved changes were committed.

These are local recovery references, not public version tags. Provider results,
human decisions and final acceptance must be recorded as subsequent evidence.
