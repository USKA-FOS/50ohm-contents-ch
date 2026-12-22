## Applied result — 6 December 2026

ISQ approved documenting the 23 local differences in German and importing the
remaining candidates. The import is applied: **230 objects plus the HB structure**,
with 12 new objects and 219 updated entries, and **23 objects explicitly preserved**.
A fresh post-import comparison finds only those 23 source/canonical differences;
no further incoming modeled change remains. Canonical validation: zero errors
and zero warnings. No real Git branch merge or translation/build has occurred.

- German handover: [Local corrections](../../../docs/GERMAN_CANONICAL_LOCAL_CORRECTIONS_2026-12-06.de.md).
- Accepted audit: `review/source_imports/2026-12-06/german-source-import.json`.
- Operator decisions and verification: same directory.
- An unreferenced file `contents/AJ203.md` lies outside configured generator input
  families. Its bytes are preserved with the audit, separately from the imported
  active solution `contents/solutions/AJ203.md`; it is not an additional published
  solution. No changed source file under contents/toc is left unaccounted for.

The inventory below describes the pre-import comparison; its earlier statements
about no canonical changes and proposed decisions describe that earlier snapshot.

# German content alignment inventory — 6 December 2026

**Read-only preflight; no real merge or canonical apply.** The full importer ran without `--apply` and without an object filter.

- Working branch: `design/object-centric-canonical` at `bb61575896861a77c5733e31015f4d5a5ec8ff7d`.
- Source: `review/de/main` at `f125dc9286b70649ca5be0f3a1a6494d85d2f3be`.
- Last accepted German source used to distinguish new upstream edits: `8e5925e10df365fc226cc93562d9ed548061b5aa`.
- Importer blockers: **0**. This does not approve overwriting local corrections.
- Candidates: **254** (**12 added**, **242 changed**); **2,025 unchanged**; no removal or rename candidates reported.
- Translation flags: **253 objects**, plus **1 structure text node**. A flag indicates changed text/TeX, not a linguistic decision or a count of AI requests.

## Corrected incremental scope

The mandate is to import **all German source changes since the last accepted
5 October source**, from `8e5925e10df365fc226cc93562d9ed548061b5aa` to
`f125dc9286b70649ca5be0f3a1a6494d85d2f3be`, while preserving source-unchanged
canonical corrections. The old two-way totals below are diagnostic only.

A complete three-way object/member inventory now finds:

- **228 modeled objects** with directly applicable source updates.
- **1 modeled source change already integrated** (`suche`): preserve it without
  duplicate modification.
- **2 files changed on both sides**, examined below.
- **1 changed TOC** (`HB.json`), handled through the existing structure importer.
- **23 canonical-only objects preserved automatically**, outside the increment.

The two overlapping files are not 23 new conflicts:

| File | Analysis | Incoming-source treatment |
|---|---|---|
| `digital_iq.md` | Local form uses `\qty{10}{\mega\text{sample}\per\second}`; new German source uses `$10\ \mathrm{MS/s}$`. Both changes concern the same sampling-rate notation. | Import the new German notation as requested; do not revert it to the old source notation. |
| Solution `AI509.md` | Both source and canonical already correct 1450 MHz to 1450 Hz. The remaining byte difference is only the final newline. | Import the source form; do not treat this as a substantive conflict. |

No import was applied. These findings identify the source increment to feed
into the corrected importer, not a manual object-id restriction.
Evidence: `incremental-source-three-way.json`, `text-merge-previews.json` and
isolated text previews under the orchestrator's ignored inventory directory.

## Original two-way diagnostic totals

| Family | Added | Changed | Total |
|---|---:|---:|---:|
| curriculum_structure | 0 | 1 | 1 |
| drawing | 5 | 25 | 30 |
| photo | 4 | 0 | 4 |
| section_article | 0 | 115 | 115 |
| slide_article | 0 | 96 | 96 |
| snippet | 0 | 1 | 1 |
| solution_article | 3 | 3 | 6 |
| static_page | 0 | 1 | 1 |

## Git merge simulation

`git merge-tree` simulated integration of the two committed tips without changing the branch, index or working files. It reported two add/add conflicts:

- `generator_extra_content/de/labels.json`
- `generator_extra_content/de/templates/html/header-language-controls.html`

Combine the required label keys and compatible header structure explicitly. Do not choose either side wholesale. Inspect overlapping uncommitted ignore/tool/doc edits separately before a real merge.

## Source-unchanged local corrections — preserve automatically

The following **23** differences are not incoming changes. Their upstream files are unchanged since the last integration. Preserve them automatically; no renewed validation is needed. They were included only because the old diagnostic compares two current snapshots rather than the requested source increment.

| Source key | Object | Observation |
|---|---|---|
| `36` | `dr_058ac7499a64` | Retain canonical: removes a redundant delimiter after \tikzstyle. Existing validated cleanup, commit 909faf8e7. |
| `38` | `dr_9e96ab1c4f2e` | Retain canonical: removes a redundant delimiter after \tikzstyle. Existing validated cleanup, commit 909faf8e7. |
| `490` | `dr_fbb9743f9445` | Retain canonical: redundant \tikzstyle delimiter and duplicate path delimiter removed. Existing validated cleanup, commit 909faf8e7. |
| `52` | `dr_0e455aa883b2` | Retain canonical: removes a redundant delimiter after \tikzstyle. Existing validated cleanup, commit 909faf8e7. |
| `526` | `dr_031732aa0426` | Retain canonical: removes a redundant delimiter after \tikzstyle. Existing validated cleanup, commit 909faf8e7. |
| `527` | `dr_5dfc13e95c43` | Retain canonical: removes a redundant delimiter after \tikzstyle. Existing validated cleanup, commit 909faf8e7. |
| `53` | `dr_146a01eb3de2` | Retain canonical: removes a redundant delimiter after \tikzstyle. Existing validated cleanup, commit 909faf8e7. |
| `55` | `dr_f59f1597f9d9` | Retain canonical: removes a redundant delimiter after \tikzstyle. Existing validated cleanup, commit 909faf8e7. |
| `56` | `dr_9db7520bd29c` | Retain canonical: removes a redundant delimiter after \tikzstyle. Existing validated cleanup, commit 909faf8e7. |
| `57` | `dr_9c4ab0a8c1e2` | Retain canonical: removes a redundant delimiter after \tikzstyle. Existing validated cleanup, commit 909faf8e7. |
| `578` | `dr_891459c1602b` | Retain canonical: four redundant delimiters after self-terminated instrument macros removed. Existing validated cleanup, commit 909faf8e7. |
| `580` | `dr_492efcf7212d` | Retain canonical: four redundant delimiters after self-terminated instrument macros removed. Existing validated cleanup, commit 909faf8e7. |
| `586` | `dr_06b1dc0b86f0` | Retain canonical: four redundant delimiters after self-terminated instrument macros removed. Existing validated cleanup, commit 909faf8e7. |
| `587` | `dr_027c89feddc8` | Retain canonical: four redundant delimiters after self-terminated instrument macros removed. Existing validated cleanup, commit 909faf8e7. |
| `588` | `dr_377d9355b400` | Retain canonical: four redundant delimiters after self-terminated instrument macros removed. Existing validated cleanup, commit 909faf8e7. |
| `627` | `dr_c498a610c6c4` | Retain canonical: removes a redundant delimiter after \tikzstyle. Existing validated cleanup, commit 909faf8e7. |
| `75` | `dr_f6c0f34633f6` | Retain canonical: removes a redundant delimiter after \tikzstyle. Existing validated cleanup, commit 909faf8e7. |
| `880` | `dr_06d4aa56068c` | Retain canonical: removes a redundant delimiter after \tikzstyle. Existing validated cleanup, commit 909faf8e7. |
| `952` | `dr_4c2d757adb3f` | Retain canonical: redundant delimiter after \pgfresetboundingbox removed. Existing validated cleanup, commit 909faf8e7. |
| `netzgeraet_1` | `sc_e2401fb6ada2` | Source restores an absolute German review-site URL; canonical currently has a relative URL. Preserve the relative-link rule unless explicitly decided otherwise. |
| `reihe_parallel_kondensator` | `sc_e0d436170f7a` | Source restores `\nano\farard` in commented text; canonical has `\nano\farad`. Recommend retaining the corrected macro. |
| `sprachsignale` | `sc_7eab3bcc63c6` | Source restores a corrupted/truncated tail after the Modulationssignal definition, with duplicated text. Recommend retaining the repaired canonical text. |
| `AF428` | `s_63d4bd39b4f5` | Canonical uses `\text{dBm}` where the unchanged source uses `\decibelmilliwatt`; check the accepted rendering/technical contract before replacing it. |

These cases are outside the incoming source increment. Record their automatic preservation, not a skipped-import exception requiring approval. Unchanged upstream files do not authorize reverting canonical fixes.

## Provenance of automatically preserved corrections

**Preserve these existing corrections: they are not part of the requested source
increment. No canonical file has been changed.**

| Group | Count | Reason to retain the canonical version | Evidence |
|---|---:|---|---|
| Drawings listed above | 19 | The differences are the already validated removal of 35 redundant semicolons, plus the resulting SVG regeneration. Reimporting unchanged source would undo that cleanup. | Commit `909faf8e7`; `review/drawing_localization/2026-10-25/README.md` and its accepted audit. |
| `sprachsignale` | 1 | Preserve the approved removal of duplicated/truncated German trailing text. | Commit `8c1e97bcb`; accepted DARCdown decision DD-S01 in `review/technical_format/2026-10-17/`. |
| `reihe_parallel_kondensator` | 1 | Preserve the correction from `\nano\farard` to `\nano\farad` in a comment. | Commit `340ade0f1`. |
| `AF428` solution | 1 | Preserve the approved `\text{dBm}` normalization rather than reverting this unchanged source input. | Commit `340ade0f1`. |
| `netzgeraet_1` | 1 | Preserve the locally accepted removal of the hard-coded hostname. This does not certify that the older root-relative review path is ideal for every publication route; any further link modernization is separate. | Commit `b203f5db0`. |

For the drawings, the accepted audit records all 29 affected questions tested
before/after in DE/FR/IT, with identical extracted text and page rasters and
57 missing-semicolon notices reduced to zero. This evidence is reused; no
compilation was repeated for the present inventory.

The accepted incremental audit should record their preservation without
misclassifying them as incoming changes. The corrected incoming scope is
described above. This is source-delta integration, not complete byte replacement
of the canonical by the source tree.

## Original two-way diagnostic appendix — not the import selection

These are the original two-way diagnostic rows, retained for traceability. They are not the incremental import list: rows marked canonical-only are excluded automatically. The corrected source-delta accounting above also includes an already-integrated source change omitted by this older comparison.

| Type | Source key | Object | Action | Origin |
|---|---|---|---|---|
| section_article | `N_Ende` | `sc_0a9323bdb8e4` | changed | New upstream |
| section_article | `aequivalente_isotrope_strahlungsleistung_eirp_2` | `sc_d741352d4e47` | changed | New upstream |
| section_article | `amateurfunkbaender` | `sc_3896cbeb43e2` | changed | New upstream |
| section_article | `antennengewinn` | `sc_820e62893509` | changed | New upstream |
| section_article | `ardf` | `sc_a4bc6b3b3f07` | changed | New upstream |
| section_article | `aufbau_sender` | `sc_25df6f887925` | changed | New upstream |
| section_article | `baken` | `sc_146a46c69ace` | changed | New upstream |
| section_article | `bandbreite` | `sc_1e9a2f2b3df0` | changed | New upstream |
| section_article | `bandbreite_2` | `sc_3491100ebf6d` | changed | New upstream |
| section_article | `bandreite_3` | `sc_13ef069b00d2` | changed | New upstream |
| section_article | `bauelemente` | `sc_f263f31dc805` | changed | New upstream |
| section_article | `besondere_anlaesse` | `sc_8e771dcc573c` | changed | New upstream |
| section_article | `betriebliche_abkuerzungen` | `sc_ebf7ad2e4744` | changed | New upstream |
| section_article | `betriebsabwicklung` | `sc_a5c3b61f8b50` | changed | New upstream |
| section_article | `buchstabiertafel` | `sc_a85423b7a8ea` | changed | New upstream |
| section_article | `contest` | `sc_5a3f4cbd16a7` | changed | New upstream |
| section_article | `dac_adc` | `sc_de1e20d6827a` | changed | New upstream |
| section_article | `datenuebertragungsrate` | `sc_d18f536663f1` | changed | New upstream |
| section_article | `detektorempfänger` | `sc_690a8c028b0a` | changed | New upstream |
| section_article | `dezibel_1` | `sc_84a2347577ea` | changed | New upstream |
| section_article | `dezibel_2` | `sc_cd63d7dcbb77` | changed | New upstream |
| section_article | `digimode_ssb` | `sc_a9a0e7388ebf` | changed | New upstream |
| section_article | `digital_iq` | `sc_768f4d172129` | changed | New upstream |
| section_article | `digital_voice` | `sc_2aa461dfc249` | changed | New upstream |
| section_article | `digitale_filter` | `sc_b665c11e6e87` | changed | New upstream |
| section_article | `diode_1` | `sc_93764ac00dae` | changed | New upstream |
| section_article | `e_feld` | `sc_842f32115304` | changed | New upstream |
| section_article | `effektive_strahlungsleistung_erp_2` | `sc_fd8fe6de590c` | changed | New upstream |
| section_article | `elektromagnetische_vertraeglichkeit` | `sc_f997d7f8d84f` | changed | New upstream |
| section_article | `empfangsstoerungen` | `sc_5f56eaefb3fa` | changed | New upstream |
| section_article | `endgespeiste_antennen` | `sc_226244a8e05a` | changed | New upstream |
| section_article | `erste_schritte` | `sc_6f1be62c3ecf` | changed | New upstream |
| section_article | `experimentelle_studien` | `sc_18fadf1cf0a1` | changed | New upstream |
| section_article | `exterritoriale_stationen` | `sc_9444daa32c26` | changed | New upstream |
| section_article | `fernbediente_automatische_stationen` | `sc_97114b61d7ae` | changed | New upstream |
| section_article | `fm_2` | `sc_797064d61b8d` | changed | New upstream |
| section_article | `formeln_umstellen` | `sc_312f53d1d731` | changed | New upstream |
| section_article | `frequenz` | `sc_0d0ab08b4432` | changed | New upstream |
| section_article | `frequenzspektrum` | `sc_0114c6ca37f1` | changed | New upstream |
| section_article | `frequenzzuteilung` | `sc_824560ac8da3` | changed | New upstream |
| section_article | `funkfernschreiben` | `sc_b536f0cb344e` | changed | New upstream |
| section_article | `funkwellen` | `sc_bf2f60b2adc8` | changed | New upstream |
| section_article | `fusspunktimpedanz_2` | `sc_fd623dd96ed9` | changed | New upstream |
| section_article | `gewerblich` | `sc_20c5f4d6f5c4` | changed | New upstream |
| section_article | `gleichrichter_2` | `sc_9dd5e3617e3d` | changed | New upstream |
| section_article | `h_feld` | `sc_0be779c64f0a` | changed | New upstream |
| section_article | `iaru_bandplan` | `sc_134d420146a5` | changed | New upstream |
| section_article | `iaru_bandplan_2m` | `sc_42401bb35c7a` | changed | New upstream |
| section_article | `intermodulation_kreuzmodulation` | `sc_c765d61109c3` | changed | New upstream |
| section_article | `ionosphaere_2` | `sc_4b0e090676fd` | changed | New upstream |
| section_article | `ionosphaere_3` | `sc_0ed6e301dd42` | changed | New upstream |
| section_article | `kabeldaempfung_2` | `sc_88d0e2e3bc56` | changed | New upstream |
| section_article | `kondensator_1` | `sc_12f25a3da45e` | changed | New upstream |
| section_article | `langer_kurzer_weg_2` | `sc_84ff90c064ea` | changed | New upstream |
| section_article | `lecherleitung` | `sc_497e1d651de6` | changed | New upstream |
| section_article | `leistung` | `sc_4bdcd6f821f0` | changed | New upstream |
| section_article | `logbuch` | `sc_f1e4da904aca` | changed | New upstream |
| section_article | `mischer` | `sc_50aee8e0f614` | changed | New upstream |
| section_article | `modulatoren` | `sc_9004a722f484` | changed | New upstream |
| section_article | `moegel_dellinger_effekt` | `sc_ad70b396c02c` | changed | New upstream |
| section_article | `morsetelegrafie` | `sc_b8fdbf4429bc` | changed | New upstream |
| section_article | `muf_luf_2` | `sc_acb495fcab51` | changed | New upstream |
| section_article | `naeherungsformel_2` | `sc_48a1c1d57ea8` | changed | New upstream |
| section_article | `nahfeld` | `sc_ae65e22f3827` | changed | New upstream |
| section_article | `netzgeraet_1` | `sc_e2401fb6ada2` | changed | Local difference; explicitly preserved |
| section_article | `notfunk` | `sc_cf766dcdfbd8` | changed | New upstream |
| section_article | `nvis` | `sc_82d84a31980c` | changed | New upstream |
| section_article | `ofdm` | `sc_4c4d78539045` | changed | New upstream |
| section_article | `oszilloskop_1` | `sc_676bb0abe80e` | changed | New upstream |
| section_article | `persoenliche_rufzeichen` | `sc_a48e1a811159` | changed | New upstream |
| section_article | `personenschutzabstand_3` | `sc_f1fefe4e5472` | changed | New upstream |
| section_article | `photovoltaik` | `sc_a66455eda1ad` | changed | New upstream |
| section_article | `pileup` | `sc_ec6240d50cb7` | changed | New upstream |
| section_article | `qsl_karten` | `sc_50a407d84c1d` | changed | New upstream |
| section_article | `reihe_parallel_kondensator` | `sc_e0d436170f7a` | changed | Local difference; explicitly preserved |
| section_article | `relaisfunkstellen` | `sc_b64d33f83668` | changed | New upstream |
| section_article | `remote_stationen` | `sc_a72602ef1e87` | changed | New upstream |
| section_article | `rufzeichen` | `sc_e69cb00eda68` | changed | New upstream |
| section_article | `rufzeichenaufbau` | `sc_65925bece85b` | changed | New upstream |
| section_article | `schaltnetzteil_1` | `sc_75c0bbf25a50` | changed | New upstream |
| section_article | `sende_empfangsketten` | `sc_7fdfca446180` | changed | New upstream |
| section_article | `skineffekt` | `sc_21b4667f37f3` | changed | New upstream |
| section_article | `spannungsquelle` | `sc_236f167ba664` | changed | New upstream |
| section_article | `spitze_effektiv_wert` | `sc_c73fdf0c8268` | changed | New upstream |
| section_article | `split_betrieb` | `sc_5a961fe0475b` | changed | New upstream |
| section_article | `sprachsignale` | `sc_7eab3bcc63c6` | changed | Local difference; explicitly preserved |
| section_article | `spule_2` | `sc_9e22cbc1199d` | changed | New upstream |
| section_article | `ssb_2` | `sc_6a07c44d86cf` | changed | New upstream |
| section_article | `sstv` | `sc_f6de3314ac14` | changed | New upstream |
| section_article | `stoerungen_elektronischer_geraete_1` | `sc_061dabd90ec9` | changed | New upstream |
| section_article | `strom_spannung_messung_3` | `sc_600f9f769313` | changed | New upstream |
| section_article | `strom_spannung_speisung_2` | `sc_773e1fe4be7f` | changed | New upstream |
| section_article | `swr_2` | `sc_e750f8bf104c` | changed | New upstream |
| section_article | `swr_3` | `sc_c968948f4d09` | changed | New upstream |
| section_article | `swr_meter_2` | `sc_080226b3b97b` | changed | New upstream |
| section_article | `synchronisation` | `sc_8d8770185d29` | changed | New upstream |
| section_article | `tote_zone_1` | `sc_c2bf3ff2f018` | changed | New upstream |
| section_article | `transistor_1` | `sc_c7ea04be7c1c` | changed | New upstream |
| section_article | `transverter_2` | `sc_fee62951ffce` | changed | New upstream |
| section_article | `traps` | `sc_61d96097333f` | changed | New upstream |
| section_article | `trxmodulation` | `sc_1e7a3927a914` | changed | New upstream |
| section_article | `ueberlagerungsempfaenger_einfachsuper_1` | `sc_797351326ad0` | changed | New upstream |
| section_article | `uebertragungsleitungen_3` | `sc_b79fade4cf56` | changed | New upstream |
| section_article | `umwegleitung` | `sc_a92f421064cc` | changed | New upstream |
| section_article | `unerwuenschte_aussendungen_1` | `sc_09e3efe1f021` | changed | New upstream |
| section_article | `unerwuenschte_aussendungen_2` | `sc_8df5737577d0` | changed | New upstream |
| section_article | `unerwuenschte_aussendungen_3` | `sc_40ae517fd9a2` | changed | New upstream |
| section_article | `verkuerzungsfaktor_2` | `sc_ac8e341d34ef` | changed | New upstream |
| section_article | `vna_2` | `sc_a3ec4624b718` | changed | New upstream |
| section_article | `vorwort` | `sc_522132cd3988` | changed | New upstream |
| section_article | `wasserfall` | `sc_8a8802d42641` | changed | New upstream |
| section_article | `wellenlaenge` | `sc_4bf134a6b809` | changed | New upstream |
| section_article | `wellenlaenge_2` | `sc_8e4cf50a46aa` | changed | New upstream |
| section_article | `widerstand_materialien` | `sc_0795c881f319` | changed | New upstream |
| section_article | `widerstandsfarbcode` | `sc_f52786c86aab` | changed | New upstream |
| slide_article | `N_Ende` | `sl_d9c0790b5846` | changed | New upstream |
| slide_article | `aequivalente_isotrope_strahlungsleistung_eirp_2` | `sl_63ee5a385962` | changed | New upstream |
| slide_article | `am` | `sl_e32055e8875e` | changed | New upstream |
| slide_article | `anschrift` | `sl_3065151a2d8c` | changed | New upstream |
| slide_article | `ardf` | `sl_59dc94f4c765` | changed | New upstream |
| slide_article | `aufbau_sender` | `sl_bf67bc80cc65` | changed | New upstream |
| slide_article | `ausbildungsfunk` | `sl_2b89a218de70` | changed | New upstream |
| slide_article | `ausbildungsrufzeichen` | `sl_dca6b04210aa` | changed | New upstream |
| slide_article | `ausgangsleistung` | `sl_bf6db0f3f742` | changed | New upstream |
| slide_article | `bandbreite` | `sl_a2ba6f1e7d4d` | changed | New upstream |
| slide_article | `bandbreite_2` | `sl_c3b3c78113af` | changed | New upstream |
| slide_article | `bandreite_3` | `sl_6f160695fd55` | changed | New upstream |
| slide_article | `bauelemente` | `sl_548c3dfc92ef` | changed | New upstream |
| slide_article | `besondere_anlaesse` | `sl_49c52932d6d3` | changed | New upstream |
| slide_article | `betriebsabwicklung` | `sl_1e83a40a0c6a` | changed | New upstream |
| slide_article | `binaer` | `sl_3fc1e94e6b83` | changed | New upstream |
| slide_article | `buchstabiertafel` | `sl_cf7b7d6345e2` | changed | New upstream |
| slide_article | `contest` | `sl_8c13c1f3c9c8` | changed | New upstream |
| slide_article | `dac_adc` | `sl_5ee3db34ad20` | changed | New upstream |
| slide_article | `datenuebertragungsrate` | `sl_4eb8d8ecd726` | changed | New upstream |
| slide_article | `detektorempfänger` | `sl_b9c927b05c41` | changed | New upstream |
| slide_article | `digimode_ssb` | `sl_f528c382a0fa` | changed | New upstream |
| slide_article | `digital_voice` | `sl_22f0aee888b5` | changed | New upstream |
| slide_article | `digitale_signalverarbeitung_einleitung` | `sl_a03a49110222` | changed | New upstream |
| slide_article | `diode_2` | `sl_81f2037b4fe4` | changed | New upstream |
| slide_article | `dipol` | `sl_be1dca542164` | changed | New upstream |
| slide_article | `e_feld` | `sl_76f550b3c493` | changed | New upstream |
| slide_article | `effektive_strahlungsleistung_erp_1` | `sl_a4d32f6a3a1b` | changed | New upstream |
| slide_article | `elektromagnetische_vertraeglichkeit` | `sl_d3801b9b3f97` | changed | New upstream |
| slide_article | `empfangsstoerungen` | `sl_2012153a591d` | changed | New upstream |
| slide_article | `endgespeiste_antennen` | `sl_18a39acdcafa` | changed | New upstream |
| slide_article | `erste_schritte` | `sl_703be18939e4` | changed | New upstream |
| slide_article | `experimentelle_studien` | `sl_0cf718c00e2a` | changed | New upstream |
| slide_article | `exterritoriale_stationen` | `sl_936662286287` | changed | New upstream |
| slide_article | `fernbediente_automatische_stationen` | `sl_3684dce9c14c` | changed | New upstream |
| slide_article | `fm_2` | `sl_fb7a5e259abb` | changed | New upstream |
| slide_article | `frequenz` | `sl_a240a15d0898` | changed | New upstream |
| slide_article | `frequenzspektrum` | `sl_ffe4fc13a5e0` | changed | New upstream |
| slide_article | `frequenzzuteilung` | `sl_119aa9ee6f14` | changed | New upstream |
| slide_article | `funken_im_ausland` | `sl_04458f3f405d` | changed | New upstream |
| slide_article | `funkfernschreiben` | `sl_6fd52b2ec2a3` | changed | New upstream |
| slide_article | `gleich_und_wechselspannung` | `sl_502729d58dbc` | changed | New upstream |
| slide_article | `gleichrichter_1` | `sl_baec08935cd4` | changed | New upstream |
| slide_article | `halbleiter` | `sl_e50538afb0d9` | changed | New upstream |
| slide_article | `iaru_bandplan` | `sl_8e448570882e` | changed | New upstream |
| slide_article | `iaru_bandplan_2m` | `sl_539acd57970b` | changed | New upstream |
| slide_article | `intermodulation_kreuzmodulation` | `sl_fdde6bb3d65e` | changed | New upstream |
| slide_article | `ionosphaere_2` | `sl_0c8f0203b539` | changed | New upstream |
| slide_article | `ionosphaere_3` | `sl_b23e95d6d655` | changed | New upstream |
| slide_article | `klubstationen` | `sl_ca5214a58dbb` | changed | New upstream |
| slide_article | `kondensator_1` | `sl_dab51bc50a98` | changed | New upstream |
| slide_article | `leistung_2` | `sl_0f7ea42e8e9b` | changed | New upstream |
| slide_article | `logbuch` | `sl_8a3f17689e07` | changed | New upstream |
| slide_article | `mantelwellen_1` | `sl_747f93e112d1` | changed | New upstream |
| slide_article | `moegel_dellinger_effekt` | `sl_64484c7b79f5` | changed | New upstream |
| slide_article | `muf_luf_1` | `sl_8482eb0c0752` | changed | New upstream |
| slide_article | `muf_luf_2` | `sl_7180856265e9` | changed | New upstream |
| slide_article | `nahfeld` | `sl_7c71d2096a5b` | changed | New upstream |
| slide_article | `notfunk` | `sl_c2d7a4d10ccf` | changed | New upstream |
| slide_article | `oszillatoren` | `sl_0707769eb257` | changed | New upstream |
| slide_article | `persoenliche_rufzeichen` | `sl_2ec3f9256b58` | changed | New upstream |
| slide_article | `personenschutzabstand` | `sl_98bcd1638ae9` | changed | New upstream |
| slide_article | `pileup` | `sl_7b0715b2c636` | changed | New upstream |
| slide_article | `polarisation` | `sl_e86097096fbe` | changed | New upstream |
| slide_article | `polarisation_2` | `sl_716ac5cdf407` | changed | New upstream |
| slide_article | `polarisation_3` | `sl_e8373e2f3c9f` | changed | New upstream |
| slide_article | `polarmodulation` | `sl_3b8c36238781` | changed | New upstream |
| slide_article | `primaerer_sekundaerer_funkdienst` | `sl_1b6d87e5948f` | changed | New upstream |
| slide_article | `qsl_karten` | `sl_52b3a7a9e88c` | changed | New upstream |
| slide_article | `recht_zum_selbstbau` | `sl_b33d68600d42` | changed | New upstream |
| slide_article | `relaisfunkstellen` | `sl_1d0612a8278a` | changed | New upstream |
| slide_article | `remote_station` | `sl_53a03c419f60` | changed | New upstream |
| slide_article | `remote_stationen` | `sl_d7de39e29ddc` | changed | New upstream |
| slide_article | `rufzeichen` | `sl_aa2c167d1e3d` | changed | New upstream |
| slide_article | `rufzeichenaufbau` | `sl_85945fce5d58` | changed | New upstream |
| slide_article | `rufzeichenzusaetze` | `sl_6377ea1b93ef` | changed | New upstream |
| slide_article | `satelliten` | `sl_263668453346` | changed | New upstream |
| slide_article | `schaltnetzteil_1` | `sl_e20693794a63` | changed | New upstream |
| slide_article | `sendeleistung_klasse_n` | `sl_693aecdbbbe7` | changed | New upstream |
| slide_article | `senderausgangsleistung` | `sl_6e8711d37827` | changed | New upstream |
| slide_article | `split_betrieb` | `sl_8da9674b8f04` | changed | New upstream |
| slide_article | `sprungdistanz_2` | `sl_080ba388bcdc` | changed | New upstream |
| slide_article | `spule_1` | `sl_2cfac5f33a13` | changed | New upstream |
| slide_article | `sstv` | `sl_90e1d7d79a74` | changed | New upstream |
| slide_article | `standortbescheinigung` | `sl_268751c424c8` | changed | New upstream |
| slide_article | `stoerungen_elektronischer_geraete_1` | `sl_a2a62e447c6b` | changed | New upstream |
| slide_article | `stoerungen_vermeiden` | `sl_a9f42ab1d02a` | changed | New upstream |
| slide_article | `swr` | `sl_bf0d913b4ad7` | changed | New upstream |
| slide_article | `tote_zone_1` | `sl_a5a214d2ea7c` | changed | New upstream |
| slide_article | `transistor_1` | `sl_b306da233088` | changed | New upstream |
| slide_article | `trxmodulation` | `sl_92c70d4b175b` | changed | New upstream |
| slide_article | `ueberlagerungsempfaenger_einfachsuper_1` | `sl_08aacf0082a0` | changed | New upstream |
| slide_article | `unerwuenschte_aussendungen_1` | `sl_1f8d7c8aec73` | changed | New upstream |
| slide_article | `verstaerker_klasse` | `sl_83bf2b8fdf91` | changed | New upstream |
| slide_article | `verstoesse_und_folgen` | `sl_838ebe0bb72e` | changed | New upstream |
| slide_article | `yagi_uda_1` | `sl_3b071dcb32f3` | changed | New upstream |
| snippet | `index_content` | `sn_42fca989b299` | changed | New upstream |
| solution_article | `AF428` | `s_63d4bd39b4f5` | changed | Local difference; explicitly preserved |
| solution_article | `AG503` | `s_8b9755f42bb0` | changed | New upstream |
| solution_article | `AI509` | `s_13c027bfe08e` | changed | New upstream |
| solution_article | `AJ203` | `s_f861f8dbdb5d` | added | New upstream |
| solution_article | `AJ204` | `s_18e5cbf0ad0d` | added | New upstream |
| solution_article | `AJ208` | `s_5ade5851d289` | added | New upstream |
| static_page | `infos` | `sp_7e18d4441432` | changed | New upstream |
| curriculum_structure | `HB` | `ed_46880388a260` | changed | Structure update |

## Complete media candidate list

| Type | Source key | Object | Action | Changed suffixes vs canonical | Origin |
|---|---|---|---|---|---|
| drawing | `10101` | `dr_3039187f43fa` | changed | .svg, .tex | New upstream |
| drawing | `10102` | `dr_a7a7722dfbc9` | changed | .svg, .tex | New upstream |
| drawing | `10103` | `dr_0d40d58699a3` | added | .svg, .tex | New upstream |
| drawing | `10104` | `dr_993d3f7a35c3` | added | .svg, .tex, .txt | New upstream |
| drawing | `10105` | `dr_38b902e5f181` | added | .svg, .tex, .txt | New upstream |
| drawing | `1096` | `dr_5a8847c584a7` | changed | .svg, .tex | New upstream |
| drawing | `1139` | `dr_a5aed784bd78` | added | .svg, .tex | New upstream |
| drawing | `1140` | `dr_322b5b7803a1` | added | .svg, .tex, .txt | New upstream |
| drawing | `36` | `dr_058ac7499a64` | changed | .svg, .tex | Local difference; explicitly preserved |
| drawing | `38` | `dr_9e96ab1c4f2e` | changed | .svg, .tex | Local difference; explicitly preserved |
| drawing | `490` | `dr_fbb9743f9445` | changed | .svg, .tex | Local difference; explicitly preserved |
| drawing | `52` | `dr_0e455aa883b2` | changed | .svg, .tex | Local difference; explicitly preserved |
| drawing | `526` | `dr_031732aa0426` | changed | .svg, .tex | Local difference; explicitly preserved |
| drawing | `527` | `dr_5dfc13e95c43` | changed | .svg, .tex | Local difference; explicitly preserved |
| drawing | `53` | `dr_146a01eb3de2` | changed | .svg, .tex | Local difference; explicitly preserved |
| drawing | `55` | `dr_f59f1597f9d9` | changed | .svg, .tex | Local difference; explicitly preserved |
| drawing | `56` | `dr_9db7520bd29c` | changed | .svg, .tex | Local difference; explicitly preserved |
| drawing | `57` | `dr_9c4ab0a8c1e2` | changed | .svg, .tex | Local difference; explicitly preserved |
| drawing | `578` | `dr_891459c1602b` | changed | .svg, .tex | Local difference; explicitly preserved |
| drawing | `580` | `dr_492efcf7212d` | changed | .svg, .tex | Local difference; explicitly preserved |
| drawing | `586` | `dr_06b1dc0b86f0` | changed | .svg, .tex | Local difference; explicitly preserved |
| drawing | `587` | `dr_027c89feddc8` | changed | .svg, .tex | Local difference; explicitly preserved |
| drawing | `588` | `dr_377d9355b400` | changed | .svg, .tex | Local difference; explicitly preserved |
| drawing | `627` | `dr_c498a610c6c4` | changed | .svg, .tex | Local difference; explicitly preserved |
| drawing | `648` | `dr_ec2725d9655a` | changed | .svg, .tex | New upstream |
| drawing | `75` | `dr_f6c0f34633f6` | changed | .svg, .tex | Local difference; explicitly preserved |
| drawing | `868` | `dr_c48dbd9046ee` | changed | .svg, .tex, .txt | New upstream |
| drawing | `880` | `dr_06d4aa56068c` | changed | .svg, .tex | Local difference; explicitly preserved |
| drawing | `918` | `dr_135dc60f3de6` | changed | .svg, .tex, .txt | New upstream |
| drawing | `952` | `dr_4c2d757adb3f` | changed | .svg, .tex | Local difference; explicitly preserved |
| photo | `1006` | `ph_920d7d8dbf46` | added | .png, .txt | New upstream |
| photo | `1007` | `ph_266ab4bef2f5` | added | .png, .txt | New upstream |
| photo | `1008` | `ph_79bafcfd5256` | added | .png, .txt | New upstream |
| photo | `1009` | `ph_5f340acf618d` | added | .png | New upstream |

## Remaining coverage checks

- The importer groups recognized canonical families only. Confirm `contents/photos/1002.jpg` and all other support artifacts through reconstruction coverage, not the candidate count alone.
- Externalized German labels/templates are separate from canonical object translation; keep them in the merge/translation inventory.
- Drawing-source changes must be separated from known local render fixes; translate visible labels through the drawing workflow, preserving technical markup.
- No source object was implicitly omitted through a partial filter. The final accepted scope depends on human resolution of the cases above.

Operational evidence remains under orchestrator `tmp/content-alignment-inventory-20261206/`: `source.json`, `merge-simulation.txt`, `german-import-dry-run.json` and `candidate-origins.json`. These are diagnostics, not accepted import manifests.
