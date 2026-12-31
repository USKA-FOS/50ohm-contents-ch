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

For question snapshots containing the presentation migration, the wrapper checks
and stages `metadata-ch.json` and `question_layout-ch.json` alongside the five
question catalogs. Both originate from the same selected question commit or
`--tag`; local unrelated content-support copies are not their source. The files
are placed under `contents/questions/` and `contents/metadata/` respectively.
The generator config explicitly selects `metadata-ch.json`. Historical snapshots
without presentation exports retain the legacy metadata input path.

The HTML generator does not consume the LaTeX layout/scaling file. Staging it
keeps the input contract available to the separate slide builder; it does not
introduce new HTML scaling. Existing legacy support assets remain archival or
backward-compatibility inputs until review CI consumers have been migrated.
Transfer the new metadata file with the selected question catalog when updating
those workflows; do not rename an unsynchronized old file on the server.
