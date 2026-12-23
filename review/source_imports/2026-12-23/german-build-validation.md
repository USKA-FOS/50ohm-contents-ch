# German source and canonical build comparison — 23 December 2026

## Result

The German site reconstructed from canonical matches the site built directly
from the frozen German content source, **apart from the existing random answer
order in slides**. No unexplained output differences or missing output files
were found. This validates reconstruction for the current generator; it does
not certify that the German source itself is free of content issues.

Both builds succeeded with 4344 files, including 1212 HTML files, and the current
1665-question catalog. Of these, 4284 output files are byte-identical. The other
60 are slide pages. Comparing their complete HTML after sorting only answer
blocks and replacing their positional A–D labels gives identical results:
question text, answer text/images, correctness classes and all surrounding
markup are preserved. The normal generator's slide shuffling was not changed.

## Inputs and isolation

| Input | Frozen state |
|---|---|
| German review source | `e51a39799229b089861d88ab49173d47dbcd2b47` |
| Canonical content checkout | `4e3f6ad4ca384f2724d6d95436a76fe50a46eb32`, branch `sync/german-content-20261223` |
| Normal generator, `main` | `764cfb4ffde88d88bcef6f32ecd81dd7d4b47cec` |
| Current question-pool | `58f22b21e4e8ecca0f77c5f49f64ea88effd59d4` |

The generator ran from a detached local worktree. Its current feature checkout
was left untouched. The existing canonical build/database/staging functions
were used with isolated runtime paths; no production generator or exporter code
was modified. The database was rebuilt from canonical only, with zero legacy
runtime support artifacts. No `site-original` snapshot was consumed.

The comparison build uses source `contents/` and `toc/` from the frozen Git
revision. Both builds receive the same current question-pool catalogs and the
approved current external UI resources, including the two accepted resource
conflict resolutions. Those controlled inputs isolate content reconstruction
from independently owned question data and runtime template differences.

No canonical/question payload changed. The French video-document draft and the
operator's local source-import README edit were preserved. Neither document is
site-generation input. No release, remote publication, translation or FR/IT
review update was performed.

## Input differences and their scope

This is **not** a claim of zero byte differences across the complete source tree.
After holding questions and external UI resources constant, the input comparison
finds:

| Difference | Explanation and effect |
|---|---|
| `contents/AJ203.md` exists only in source | Unmodeled file outside `sections/` and `solutions/`. Already present with identical bytes in the accepted 7 December source; also recorded in the previous orphan-file evidence. Not consumed by the current build. It has not been removed or silently imported. |
| `contents/photos/1002.jpg` exists only in source | Unsupported alternate image extension outside the current photo import contract. Already present with identical bytes on 7 December. The corresponding `1002.png` exists; the current builds produce identical images/output. Keep this as an explicit source-coverage limitation. |
| `contents/drawings/648.txt` | CRLF/LF normalization during text staging; identical text after newline normalization. |
| `contents/photos/86.txt` | Same newline-only difference. |
| `contents/sections/satelliten_2.md` | Same newline-only difference; generated page content matches. |

The raw comparison also identifies the approved configurable-language header,
semantically identical German label JSON with different formatting, and 17
additional FR/IT/shared resource files in the canonical external-content layer.
These are held constant explicitly for the German content-output comparison.
Root README/LICENSE documents are outside the generator-content input scope.
The HB ToC and all 23 chapter Markdown introductions otherwise match the staged
German input. There are no unexplained business-text or media differences.

The revised drawing `1113.svg` and new photo `1010.png` were copied to the site
with exactly the same bytes as the frozen source. No TeX/SVG regeneration was
performed in this test.

## Source diagnostics retained

Both builds emit exactly the same **752 diagnostic occurrences**, corresponding
to **212 distinct messages**:

| Category | Distinct messages |
|---|---:|
| References to question codes absent from the selected catalog | 68 |
| Missing layout metadata for question codes | 139 |
| Unresolved section references | 5 |

The unresolved section targets are `NE_rufzeichen`, `Rufzeichen`, `XY`,
`rufzeichen.html` and `rufzeichen.md`. These diagnostics are present in the
independent source build too; they are not introduced by canonical
reconstruction. No source or question correction was made as part of this test.

The complete message list and occurrence counts are in
`german-build-diagnostics.json`. Exact input hashes, output comparisons, source
identities and checks are in `german-build-validation.json`.

## Functional and visual checks

- The existing search validator passed: relative paths, 1745 question-index
  entries and 93 term-index entries. Index counts are not the canonical
  question count.
- Chromium opened the home page, a chapter introduction, the peak/effective
  value section, solution AA101 and search: all HTTP 200, no page JavaScript
  error, broken image or KaTeX error detected on these five pages.
- The peak/effective value page was also visually inspected. This was a sample
  visual check, not a visual review of every page or a typography-policy change.

The German-only preview is available on loopback:
`http://127.0.0.1:8769/de/index.html`. FR/IT sibling sites are not included, so
switching language is outside this preview's scope.

All generated sites, source snapshots, database, logs, browser screenshots and
comparison scripts remain under the orchestrator's ignored
`tmp/german-build-validation-20261223/`. The preview can be restarted from the
orchestrator with:

```bash
pushd /home/jjcarron/proj/50-Ohms/ham-translator >/dev/null
50ohm-generator/.venv/bin/python -m http.server 8769 --bind 127.0.0.1 \
  --directory tmp/german-build-validation-20261223/site
popd >/dev/null
```

Stop the foreground server with Ctrl+C before `popd` executes.

## Next review boundary

Inspect the German preview and decide how to handle the explicit source issues.
Then assess which accepted changes require translation, using the applied import
audit. Do not equate all 445 import candidates with text that must be sent to an
AI. This test has not launched or pre-approved translation work.
