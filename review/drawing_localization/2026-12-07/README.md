# Complete drawing localization before content refresh

This operation completes the 11 drawings selected by the accepted German source import at f125dc928. All source TeX files and all 68 extracted candidates were examined.

Six changed drawings retain reviewed wording but require rebasing to the updated German structure: 648, 868, 918, 1096, 10101, 10102. Drawing 918 changes the threshold from 60 to 70 dB; 1096 changes a plot colour; 10101 changes the geostationary annotation layout; 648/10102 change document wrapping. Drawings 868/918 add ordinal dots without changing harmonic numbering.

Five new drawings are 10103, 10104, 10105, 1139 and 1140. Reuse existing harmonic wording for 1140 while preserving its separate 50 dB threshold. Thirteen short new text units cover the other four drawings; formulas, coordinates, frequencies, bandwidths and bit sequences remain in the German TeX template. Mark/Space and standard markers are not German prose.

Use the existing external-content translation caller with DeepSeek, separately for FR and IT, five items and 7000 characters per batch. Temperature is explicitly 0.1, as in the current content campaign. The operator launches provider calls; none has been made by the agent. Then Codex reviews the results against the glossary and source context, reuses established reviewed labels and prepares exact source-template substitutions. The generic importer must not be trusted to move protected math or discard nested formatting: the documented 5 October source-template method is the reference for complex labels.

Before any canonical write, run a read-only plan and validate exact source fragments, complete label coverage, protected formulas/numbers/commands, and unchanged geometry. Commit the recovery baseline, apply the validated substitutions only, render the selected localized SVGs with the existing renderer, and inspect the images visually. Preserve raw provider responses, translation decisions, hashes, source and render audits.

Only after drawings are complete, inspect newer review/de/main commits and check whether points 2 (netzgeraet_1 link) and 4 (sprachsignale damaged tail) of GERMAN_CANONICAL_LOCAL_CORRECTIONS_2026-12-06.de.md were corrected. Update canonical and validate any new translations before refreshing review branches, releasing sites and generating question PDFs tagged Revision_3.0.10. Do not call the alignment complete while any stage is pending.

## Completed localization

Both operator DeepSeek runs returned all 13 new labels. Codex retained 23 proposals and adjusted three (French numérique / numérique et autres; Italian radiofari). See label_arbitration.csv. Source-exact substitutions were validated and applied to 22 TeX files. All 22 SVGs rendered successfully; all 11 German TeX/SVG pairs remain byte-identical. Drawing 918 now uses 70 dB in both translations; drawing 1140 retains 50 dB.

All 22 localized images passed agent visual inspection for truncation and obstructive overlap. Human review remains pending (to_be_reviewed). Root review states for new drawings 1139 and 10103 were aligned with their completed localized assets; the render report records these four transitions. The interrupted initial render was resumed without discarding completed output. See tex-import-applied.json and render-report.json for exact source/target hashes and validation evidence.
