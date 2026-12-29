# Multilingual build presentation configuration

The canonical wrapper writes the normal generator's `config/config.json` for
each language. Its optional `--config` file selects presentation settings;
input/output paths, language and question catalog selection remain managed by
the wrapper. This is a smaller schema than a standalone generator config.

| Key | Default without a file | Meaning |
|---|---|---|
| `shuffle_answers` | `false` | Shuffle complete answer buttons on browser page load, preserving correctness and images. |
| `show_rationale` | `true` | Display editorial rationale. False hides it in generated HTML without deleting canonical data. |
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
