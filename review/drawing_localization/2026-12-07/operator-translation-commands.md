# Operator drawing-translation commands — 7 December 2026

These commands were retained from the operator’s local notes during checkout
reconciliation. They describe the recorded preparation, not a new provider run.
For the completed import and image validation, see [README](README.md).

## French

```bash
pushd /home/jjcarron/proj/50-Ohms/ham-translator >/dev/null
drawing_input="$PWD/tmp/content-integration-20261207/canonical/review/drawing_localization/2026-12-07/drawing_tex_translation_input.json"
pushd 50ohm-ai-translation-tool >/dev/null

uv run --locked python -m question_pipeline.run_external_content_translation \
  --config config/local.toml \
  --task-id drawing-tex-fr-f125dc928-20261207-deepseek-v3.2-v1 \
  --input-json "$drawing_input" --target-language fr \
  --model deepseek/deepseek-v3.2 \
  --max-batch-items 5 --max-batch-chars 7000 --temperature 0.1

popd >/dev/null
popd >/dev/null
```

## Italian

```bash
pushd /home/jjcarron/proj/50-Ohms/ham-translator >/dev/null
drawing_input="$PWD/tmp/content-integration-20261207/canonical/review/drawing_localization/2026-12-07/drawing_tex_translation_input.json"
pushd 50ohm-ai-translation-tool >/dev/null

uv run --locked python -m question_pipeline.run_external_content_translation \
  --config config/local.toml \
  --task-id drawing-tex-it-f125dc928-20261207-deepseek-v3.2-v1 \
  --input-json "$drawing_input" --target-language it \
  --model deepseek/deepseek-v3.2 \
  --max-batch-items 5 --max-batch-chars 7000 --temperature 0.1

popd >/dev/null
popd >/dev/null
```
