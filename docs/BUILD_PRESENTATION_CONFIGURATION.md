# Multilingual build presentation configuration

The canonical wrapper writes the normal generator's `config/config.json` for
each language. Its optional `--config` file selects presentation settings;
input/output paths, language and question catalog selection remain managed by
the wrapper. The standalone generator variable `OHM_CONFIG` is not forwarded. This is a smaller schema than a standalone generator config.

| Key | Default without a file | Meaning |
|---|---|---|
| `shuffle_answers` | `false` | Shuffle complete answer buttons on browser page load, preserving correctness and images. |
| `show_rationale` | `true` | Display editorial rationale. False hides it in generated HTML without deleting canonical data. |
| `hide_missing_questions` | `false` | Omit missing, retired or empty text-only questions before rendering, search indexing and solution generation. Image-only questions are retained. |
| `buttons` | `{}` | Optional booleans for individual existing toolbar buttons. |
| `review_workflow` | `false` | Include review-service editing, feedback and workflow controls. |
| `build_profile` | `training` if shuffle is enabled, otherwise `publication` | `publication` uses `work/build/`; `training` uses `work/build-training/` and cannot promote into the official release checkout. Select publication explicitly for a shuffled public site. |

JSON booleans must be actual `true`/`false` values. Unknown keys are rejected.
Explicit CLI options override the file, then documented defaults apply.
Examples: `--no-shuffle-answers`, `--show-rationale`, `--no-show-rationale`,
`--enable-review-workflow`, `--no-enable-review-workflow`, and `--build-profile`.
Legacy `--shuffle-answers` calls without an explicit profile remain isolated.

Two maintained examples are provided:

- `config/publication-presentation.json`: shuffled answers, no rationale, no
  review controls, ordinary publication output.
- `config/review-presentation.json`: fixed answer order, rationale and review
  controls. The profile selects the ordinary local output tree; it does not
  publish review branches or modify workflow databases.

From the orchestrator, a **local three-language validation build** is:

```bash
pushd /home/jjcarron/proj/50-Ohms/ham-translator >/dev/null
pushd 50ohm-contents-ch >/dev/null
uv run --locked python tools/run_multilingual_canonical_build.py \
  --config config/publication-presentation.json
popd >/dev/null
popd >/dev/null
```

Add the separately agreed `--release-id`, `--beta`, `--feedback-url`, question
`--tag` and `--release-output` only for an authorized final release. A presentation
file does not select a source commit, create a Git tag, publish a site or change
the default feedback endpoint. Resolved visibility/profile flags are recorded
in the build report and release manifest. Per-language generator configs remain
in the validation run for inspection.

The generator supports `show_rationale` and alternate standalone files via
`OHM_CONFIG`; see its `doc/CONFIGURATION.md`. Use a generator version containing
that option before hiding rationale in a publication build.

## Visibility profiles

The publication example enables `hide_missing_questions` and hides tools,
editing, review feedback, diff and question-only mode buttons. Videos and slides
retain their ordinary availability conditions. The review example keeps missing
question placeholders and all existing button defaults (`buttons: {}`). These
examples are explicit profiles; calls without them keep the previous behavior.

Supported button keys are `video`, `slides`, `download_tools`, `edit`,
`review_feedback`, `diff` and `quiz_mode`. An omitted key preserves its existing
condition; quiz mode is hidden by default. True does not override a missing
repository/video or a disabled review service. Public release feedback is
separate and unaffected. Unknown names and non-boolean values are rejected.

Use `--hide-missing-questions` or `--no-hide-missing-questions` to override the
file. Per-button settings are supplied in the presentation JSON. Missing
metadata or images on an otherwise available question are not silently hidden.

Each filtered language build must produce an omission report. The wrapper moves
it from the site output into its validation run as `<lang>-omitted-questions.json`
and records its SHA-256 and unique omitted-question count in the run report.
This diagnostic is not published with the site. It does not change canonical
question status or remove source references; those require a separate content
operation. Use a generator containing these configuration options before
selecting the updated publication profile.

## Canonical question presentation files

The selected language catalog supplies all website question presentation:
`picture_question`, `picture_a` through `picture_d`, and `layout`. The question
snapshot's own publication check runs before staging. The wrapper copies the
catalog to both `fragenkatalog_4.json` and `fragenkatalog_4pre.json` without
changing current publication bytes. It never copies presentation from an
independent metadata file. Stale staged `metadata3b.json` and `metadata-ch.json`
are removed, and no `question_metadata_file` option is generated.

The independent `question_layout-ch.json` is staged under `contents/metadata/`
when present in the same snapshot. Its absence does not prevent website
construction. HTML does not consume its LaTeX scaling factors.

Transfer enriched catalogs before deploying the new generator or updating
review CI. The generator reads only the configured catalog, even if an old web
metadata file still exists. An explicit empty `layout` means the standard CSS
arrangement. Missing/invalid question presentation produces diagnostic warnings
and safe rendering; missing or invalid global catalogs remain build errors.

Public release builds use `https://50ohm.uska.ch/isq/feedback/` by default.
The release manifest identifies `USKA-FOS/50ohm-site-releases`. The feedback
service reads the manifest from its existing read-only release checkout;
updating that checkout updates the recognized release without copying the
manifest or restarting the service.
