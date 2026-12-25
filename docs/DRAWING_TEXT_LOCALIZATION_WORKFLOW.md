# Drawing Text Localization Workflow

This document describes the current workflow for localizing text embedded in
canonical drawing TeX assets.

`canonical/` is authoritative. The legacy-compatible source directories
`contents/`, `latex/`, `src/`, and `toc/` are retained as source and generator
support trees; they are not alternate canonical storage. A modification in
one of those directories must be explicitly reviewed and imported into
`canonical/` before it is used for a multilingual build. The workflow below
reads canonical drawing objects and writes localized assets back into the
corresponding canonical drawing object.

## 1. Scope

Some drawing objects contain user-visible text inside `*.de.tex` files. The
site generator does not render TeX directly. It only consumes already-produced
SVG assets. Therefore, localized drawing text requires a dedicated workflow:

1. identify visible-text candidates in `*.de.tex`;
2. review which candidates are truly translatable business text;
3. create `*.fr.tex` and `*.it.tex` for validated cases;
4. regenerate `*.fr.svg` and `*.it.svg`;
5. declare localized TeX and SVG assets in the drawing object metadata;
6. let the generator resolve `.<lang>.svg` first, with German fallback.

The workflow is now implemented end to end up to SVG regeneration. A final
visual audit is still required because some rendered labels may remain in
German when they were filtered out, missing from the glossary, or split across
multiple TeX fragments.

`render_localized_drawing_svgs.py` accepts both TeX fragments and complete
standalone documents: it wraps fragments in `FiftyOhm` and compiles standalone
documents directly. For complex labels containing protected formulas, explicit
line breaks, or nested commands, inspect the importer's generated TeX before
applying it. The reviewed 2026-10-05 import of drawings 648 and 10102 records
its exact substitutions under `review/drawing_localization/2026-10-05/`.

### Separate label and description updates

A scoped drawing import may be localized before the next content translation
run. Preserve the applied source-import audit and record any deferred `.txt`
description translations in a versioned `pending-descriptions.json`, including
object IDs and German source hashes. Localized TeX/SVG completion does not
approve or complete description translations. The next content translation
preparation must carry this pending scope forward explicitly: a later source
diff can already consider the imported drawings unchanged.

For the reviewed 25 December update, see
`review/source_imports/2026-12-25-drawings/` and
`review/drawing_localization/2026-12-25-upstream/`. Complex drawing 648 uses the
existing reviewed exact-fragment helper rather than the generic text reinserter,
which does not preserve its nested formatting and protected-token positions.

## 2. Current Candidate CSV

The current extraction tool writes:

- `work/drawing_text_audit/drawing_tex_translation_candidates.csv`

For a German source update, the accepted import audit must scope extraction so
unchanged drawings are not reopened:

```bash
python tools/extract_drawing_tex_translation_candidates.py \
  --source-import-audit review/source_imports/<audit>.json
```

Only drawing changes with `translation_required: true` and an applied import
status are accepted. A dry-run audit is rejected.

Current columns:

- `canonical_reference`
- `figure_number`
- `index`
- `raw_tex_fragment`
- `format_commands`
- `protected_tokens`
- `translatable_text`
- `category`
- `to_be_translated`

Column meaning:

- `canonical_reference`: canonical drawing directory, for example
  `canonical/drawings/dr_d7c37c317051`
- `figure_number`: drawing business identifier, for example `1017`
- `index`: running index within the drawing
- `raw_tex_fragment`: original extracted TeX text fragment, kept for exact
  reinjection later
- `format_commands`: JSON list of leading formatting commands preserved outside
  translation
- `protected_tokens`: JSON list of protected technical macros or math tokens
  preserved outside translation
- `translatable_text`: human-readable text that should be reviewed and, when
  appropriate, translated
- `category`: extraction syntax family
- `to_be_translated`: default review value, initialized to `true`

Important limitation:

- this CSV is a visible-text candidate list, not a perfect German-language
  detector;
- some visible labels may be symbols, technical markers, non-German text, or
  labels that should remain unchanged;
- every row still requires review before translation.

## 2.1 Review Files Built From the Filtered CSV

After the editorial `to_be_translated` filtering is maintained in:

- `work/drawing_text_audit/drawing_tex_translation_candidates_2.csv`

the review helper regenerates the derived files by combining that filter with
the active glossary:

```bash
python tools/build_drawing_tex_translation_review_files.py
```

Inputs:

- filtered candidate CSV:
  `work/drawing_text_audit/drawing_tex_translation_candidates_2.csv`
- glossary:
  `../50ohm-ai-translation-glossary/glossary.yml`

Glossary lookup uses the actual glossary model:

- top-level list: `terms`
- source key: `source_term`
- translated labels: `translations.fr.term`, `translations.it.term`

Glossary terms contain semantic text only. TeX layout markers such as `\\`
must not be stored in the glossary. For a source label split across multiple
lines, the importer distributes a multiword translation over the existing
lines. If the approved translation is a single word, obsolete trailing source
line breaks are removed. Exceptional reviewer-controlled breaks use `[[BR]]`
for a break without a hyphen and `[[BR-]]` for a break preceded by a hyphen.
These markers belong in the drawing review artifact, never in the glossary.
Existing TeX spacing such as `\\[-0.3em]` is presentation detail and is not
part of the semantic term.

The importer must preserve nested presentation commands around translated
text. For example, translating `\textbf{\large Frequenz [MHz]}` changes only
the visible words and retains both `\textbf` and the declaration `\large`.
When the exact position of a protected math token matters, the drawing review
artifact may enrich the glossary translation with that existing token. The
glossary itself remains semantic and free of TeX layout markup.

Derived outputs:

- `drawing_tex_translation_unique_from_filter.csv`
- `drawing_tex_translation_unique_working_with_suggestions.csv`
- `drawing_tex_translation_simple_actions.csv`
- `drawing_tex_glossary_proposals_from_filter.csv`
- `drawing_tex_translation_manual_residual.csv`

This split is intentional:

- `simple_actions` contains exact glossary hits and low-risk mechanical cases;
- `glossary_proposals` isolates recurring labels worth promoting into the glossary;
- `manual_residual` is the real reviewer worklist after glossary resolution.

## 2.2 Review Import and Localized Asset Generation

After reviewer validation:

1. accepted non-special rows are extracted from
   `drawing_tex_translation_review_consolidated.csv`;
2. reviewed translations are reinjected into the canonical drawing objects;
3. localized `*.fr.tex` and `*.it.tex` files are created beside `*.de.tex`;
4. localized `*.fr.svg` and `*.it.svg` are rendered from those TeX files;
5. touched `object.meta.json` files are updated so the generator can resolve
   language-specific drawing assets.

Every `metadata.language_asset.<lang>.<kind>` entry must contain both:

- `canonical_file`, the language-specific file stored in the object directory;
- `source_path`, the language-independent generator target path inherited from
  the German asset.

The multilingual build rejects an asset when neither the selected language
entry nor its German fallback defines `source_path`. It must never stringify a
missing path or stage an asset under a filename such as `None`.

Working files used by the import/render phase:

- `work/drawing_text_audit/drawing_tex_translation_review_consolidated.csv`
- `work/drawing_text_audit/drawing_tex_special_compounds_review.csv`
- `work/drawing_text_audit/drawing_tex_translation_imported_ok.csv`
- `work/drawing_text_audit/drawing_tex_translation_imported_ok.json`
- `work/drawing_text_audit/drawing_tex_translation_import_report.json`
- `work/drawing_svg_review/de/`
- `work/drawing_svg_review/fr/`
- `work/drawing_svg_review/it/`

Canonical outputs created by this phase:

- `canonical/drawings/*/*.fr.tex`
- `canonical/drawings/*/*.it.tex`
- `canonical/drawings/*/*.fr.svg`
- `canonical/drawings/*/*.it.svg`
- updated `canonical/drawings/*/object.meta.json`

Important review note:

- the generated SVG files are suitable for visual review only;
- rendered labels are currently converted into vector glyph paths, not kept as
  SVG `<text>` nodes;
- textual verification must therefore be done from the localized `*.tex`
  files, not by grepping inside the SVG payloads.

### Fallback drawing review import

The September 2026 fallback audit uses the human-reviewed workbook
`work/drawing_text_audit/fallback_drawing_german_text_review_translation_proposals.xlsx`.
Only rows whose `decision` is `to_be_translated` are imported. Validate first:

```bash
python tools/import_fallback_drawing_text_review.py
```

Apply only after the dry-run succeeds and the repository is clean:

```bash
python tools/import_fallback_drawing_text_review.py --apply
```

The import rejects stale canonical references, missing translations, and TeX
fragments that no longer match. For a German fallback it creates both target
TeX files from the German source. For an already localized drawing it retains
the target file and applies only the approved residual correction. The full
review sheet is preserved as UTF-8 CSV, together with an import audit, under
`review/drawing_localization/2026-09-14/`. A compatible working render report
is also written so `render_localized_drawing_svgs.py --from-import-report` can
render exactly the touched drawings.

## 3. Syntaxes Currently Extracted

The current extraction is intentionally conservative and only targets syntax
families that usually render visible text in TikZ/PGF:

### 3.1 `node_text`

This category is extracted from text groups attached to TikZ nodes, including:

- `node[...] { ... }`
- `node[...](){ ... }`
- `\node[...] { ... }`
- `\node[...](){ ... }`

Direct `\node` commands are reported as `node_command_text`; node clauses
attached to paths are reported as `node_text`. Positioning tokens between the
command and its final text group do not hide the visible label.

Examples:

```tex
\draw[DARCblue](top2.north) node[anchor=south] {Inversionsschicht};
\draw(foo.center) node[anchor=south east](){Anode};
\node[above] {\small LR41 \qty{1.5}{\volt}};
```

When present, the extractor currently treats these commands as leading format
commands rather than as text to translate:

- `\bfseries`
- `\mdseries`
- `\itshape`
- `\slshape`
- `\upshape`
- `\scshape`
- `\rmfamily`
- `\sffamily`
- `\ttfamily`
- `\tiny`
- `\scriptsize`
- `\footnotesize`
- `\small`
- `\normalsize`
- `\large`
- `\Large`
- `\LARGE`
- `\huge`
- `\Huge`
- `\centering`

Protected non-translatable technical tokens currently include:

- `\includegraphics[...] {...}`
- `\qty{...}{...}`
- `\SI{...}{...}`
- `\unit{...}`
- `\num{...}`
- unit and magnitude macros such as `\volt`, `\ohm`, `\percent`
- math fragments delimited by `$...$`

### 3.2 `pgftext_text`

This category is extracted from PGF text placement commands:

- `\pgftext{ ... }`
- `\pgftext[<options>]{ ... }`

Example:

```tex
\pgftext[x=0.45\pgf@circ@res@left]{\ctikzvalof{bipoles/twoport/text}}
```

### 3.3 PGFPlots labels and legends

The extractor covers braced and unbraced `title`, `xlabel`, and `ylabel`
values, plus `legend entries={...}` and `\addlegendentry{...}`. This includes
forms such as:

```tex
xlabel=Zeit,
ylabel={Höhe [km]},
legend entries={Winter Nacht, Sommer Nacht}
```

Legend entries are split only on top-level commas so nested TeX groups remain
intact.

## 4. What Is Explicitly Not Treated As Authoritative Text Yet

The current candidate extractor does not attempt to interpret or translate:

- arbitrary trailing brace groups in unrelated TeX commands;
- math expressions as such;
- style arguments, coordinates, or node identifiers;
- macro definitions;
- labels inferred indirectly through custom macros.

Those cases must be reviewed separately if later evidence shows that they
produce user-visible translatable text.

## 5. Review Rule

When a row is ambiguous:

- do not translate automatically;
- inspect the generated image visually;
- decide manually whether the candidate is:
  - visible business text to translate;
  - visible but not to translate;
  - not actually the intended visible business text.

The extractor may therefore over-report some labels on purpose. Missing visible
business text is considered worse than presenting a few false positives for
review.

## 6. Render and Audit Commands

Render localized SVG assets from the import report:

```bash
uv run python tools/render_localized_drawing_svgs.py --from-import-report --skip-existing
```

To check all existing TeX assets in all three languages after an independent
canonical TeX edit, omit `--from-import-report` and specify every language:

```bash
uv run --locked python tools/render_localized_drawing_svgs.py \
  --language de --language fr --language it --skip-existing
```

The renderer shares its LuaLaTeX font cache under
`work/drawing_text_audit/texmf-cache/`. It links that cache into each temporary
compilation directory because `latexmk` sets `TEXMFOUTPUT=.` and LuaLaTeX
cannot write to an absolute external cache from there. No caller-side
`TEXMFCACHE` or `TEXMFVAR` override is needed. Check `failed_count` in the
render report before committing SVGs; the renderer continues after individual
failures.

Current renderer behavior:

- `--language` accepts `de`, `fr`, and `it`; without an explicit language it
  retains the localization default `fr` and `it`;
- `--metadata-only` repairs localized asset metadata without requiring the
  rendering dependencies or modifying SVG files;
- it rerenders when the localized `.tex` is newer than the `.svg`;
- a difference in SVG width does not trigger rendering; width differences are
  a visual-review issue, not evidence that the TeX input changed;
- an included canonical photo newer than the target SVG also makes that SVG
  stale, even when the TeX itself is unchanged;
- it skips only up-to-date SVG files when `--skip-existing` is used;
- it continues after per-file failures;
- it prints every `START`, `OK`, `SKIP`, and `FAIL` event immediately in the
  terminal while retaining the same events in the detailed log;
- it writes a short summary report to
  `work/drawing_text_audit/drawing_svg_render_report.json`;
- it writes a detailed log to
  `work/drawing_text_audit/drawing_svg_render.log`.

Required workstation tools:

- `latexmk`
- `lualatex`
- `pdftocairo`

Required repository support files:

- `latex/FiftyOhm.cls`
- `latex/DARC-ausbildungsmaterialien.sty`
- `latex/settings.tex`
- `latex/settings-pre.tex`

The renderer also copies the generated SVG files to:

- `work/drawing_svg_review/fr/`
- `work/drawing_svg_review/it/`

These review directories are the expected input for the post-render audit.

### 6.1 Trilingual browser review

First rebuild the review export from the current canonical state:

```bash
python tools/prepare_drawing_svg_review.py
```

The command stages the complete export in a temporary directory and replaces
`work/drawing_svg_review/` only after successful validation and copying. Each
run therefore removes stale files left by earlier rendering or review runs.
The exported language directories contain explicit assets only: all German
SVGs and the French or Italian SVGs that actually exist in canonical.

Then start the local visual comparison tool:

```bash
uv run python tools/serve_drawing_svg_review.py
```

Then open:

```text
http://127.0.0.1:8765/
```

The server reads every German SVG under:

- `work/drawing_svg_review/de/`

For each FR or IT panel, it uses the explicit localized SVG when present and
otherwise serves the German SVG as fallback. A visible `Fallback DE` marker
identifies that situation. The interface shows all three panels simultaneously
and supports:

- previous and next buttons;
- direct drawing selection;
- left and right keyboard arrows;
- a synchronized zoom for all three panels;
- direct links such as `http://127.0.0.1:8765/#689`.

The interface is read-only. It does not change canonical assets, review status,
or files under `work/`.

Export the fallback text worklist after visual inspection:

```bash
python tools/export_fallback_drawing_text_review.py
```

The resulting
`work/drawing_text_audit/fallback_drawing_german_text_review.xlsx` contains one
row per unique `[text, drawing]` tuple. `text` is the first column and
`drawing_number` the second. Previously rejected candidates are omitted;
newly covered syntax is marked `newly_detected` and still requires human
validation.

It displays exported review copies rather than reading canonical SVGs directly.
After a canonical SVG changes, rebuild the review export. Incremental copies
made by the renderer are not a substitute for this clean reconstruction.

Install and run the reusable browser checks with:

```bash
npm install
npx playwright install chromium
sudo env PATH="$PATH" npx playwright install-deps chromium
npm run test:drawing-review
```

Playwright writes its review screenshots and transient results below
`work/drawing_svg_review/`. They are intentionally excluded from Git.

## 7. Current Audit Rule

SVG generation success is not sufficient to declare the drawing localization
complete.

After each render run:

1. inspect the localized SVG review directories visually;
2. record remaining German labels or incorrectly translated labels;
3. decide whether the cause is:
   - missing glossary coverage;
   - a filtered candidate that should have been translated;
   - a multi-fragment compound that needs dedicated handling;
   - a deliberate fallback to German.

Examples already observed during the current audit cycle include figure `865`
(`Reflektion`, `Bodenwelle`) and figure `972` (`NF`).

The trilingual view also makes geometric regressions visible. For example,
figure `689` currently shows overlapping localized labels in French and
Italian even though all TeX structure and SVG rendering checks pass. Rendering
success must therefore remain distinct from visual approval.
