# Content translation arbitration — 25 December 2026

## Completion checks

French: 508/508 accepted translation units. Italian: 507/507. All pass current
strict validation against the frozen canonical source and prepared selection.
Reports were regenerated at 18:58:04 / 18:58:21 CET with zero pending units.
Their final provider totals cover only that resumed invocation, not total cost.
Luna finished at 19:29:18 CET: 303/303 items assessed, zero failures, 187 findings.
The maintained arbitration preparation reports PASS, zero orphan checkpoints.

## Codex decisions

- 165 findings retained, consolidated into 157 complete field/language changes.
- 20 findings rejected.
- 2 rows pending, representing **one malformed German HTML fragment** in both
  target languages, not two unresolved translation choices.

All findings and raw Luna proposals remain in `arbitration.xlsx`, sheet
`Final validation`, with the original German and both candidate languages.
`selected_correction` contains the actual complete correction proposed by Codex,
including consolidation of multiple findings about the same field.
Nothing has been imported into canonical. Explicit human approval is required.

## Important corrections and rejections

Corrected callsign terminology, regulatory abbreviations, mistranslated receiver
and field terminology, headings, missing spaces between HTML text/link segments,
and clear Italian grammar defects. The complete surrounding fields are retained.
Where Luna proposed useful wording but damaged LaTeX, only the identified prose
correction is kept: all mathematical fragments remain byte-identical to the
candidate. Source-owned URLs incorrectly translated into FR/IT are restored.
Index keywords are translatable search/book-index text according to
`docs/DarcDown Format.md`; reference and media identifiers are preserved.

Rejected mechanical glossary substitutions that would reduce correct technical
precision or turn radio repeaters into electrical relays. A plural stazioni
remote must not be changed into a singular merely to match a glossary lemma.
Existing admitted French spelling is retained. Internal comments are not
translated or promoted to public content. In particular, the proposed additional
instructor-rights restriction came only from a German comment explicitly marked
Leider aktuell nicht korrekt; it is rejected in both languages. CEPT/HB9 and
constant supervision remain as in active German prose.

The French USKA name is corrected to its official French website wording:
[USKA legal notice](https://uska.ch/fr/mentions-legales/).
OOUS/OUUS are consistent with the validated glossary and
[Fedlex taxonomy](https://fedlex.data.admin.ch/metadata?value=https%3A%2F%2Ffedlex.data.admin.ch%2Fvocabulary%2Flegal-taxonomy%2F9188).
No glossary change or new legal interpretation is introduced.

## One source issue for ISQ

In `infos.html` (canonical `static_pages/sp_7e18d4441432/body.de.html`,
HTML text segment 18), the source contains:

```text
target="_blank" rel="noopener">hier
```

It has no opening `<a ...>` and no destination. The orphan attribute text is
already present in German and visible as prose. Restoring ASCII quotes in the
translated text does not recreate the missing link, and treating the fragment as
ordinary prose triggers locale-quotation checks. Do not guess a destination or
repair FR/IT alone. Codex recommends correcting the German source first, then
retranslating the corresponding fragment. Until that decision, the candidate
fragment is retained without approval of Luna's proposed target-only repair.

Fill the Decision and optional Comment cells in `Cas à décider`; comments may
request source correction or deliberate deferral. These choices must be
consolidated into `Final validation` before guarded import. Do not mark all rows
accepted without resolving this source issue explicitly.

## Verification and provenance

`candidate-validation.json`, `arbitration-decisions.json` and
`arbitration-manifest.json` record completeness, source identities and decisions.
The original provider reports/checkpoints are unchanged in their task directories.
All 157 retained full fields pass source-format checks; duplicate same-field
findings share an identical consolidated correction. No canonical, glossary,
review branch, site, PDF, commit or push is changed by this arbitration.

The saved XLSX was independently reopened and checked against all 187 complete
records: exact content, cached counts 165/20/2, Calibri font, frozen headers,
filters and decision dropdowns. Zero invalid Excel error cells were found.
The automated PNG preview stalled and was interrupted after the successful
export; no visual-render verification or native Excel opening test is claimed.
