# Review the 7 December German source refresh translations

Frozen German source: `1e9aae9ecc2a90c046c1b212e5f35e5cdb3c793b`, retrieved
7 December2026 at20:24:14CET, imported at20:27:00CET. See the accepted source
import audit and retrieval record under review/source_imports/2026-12-07/.

DeepSeek candidates are complete:237units per language, all source-format
checks passing. No candidate has been applied to canonical. The Italian binaer
candidate recovery audit is preserved here; raw AI responses remain untouched.

The review loader now reconstructs chunked long fields before matching them to
German source. N_Ende and schwingkreis_1 are included; missing/duplicate chunks
and unmatched translated fields block preparation. This fixes a silent omission,
not the translation source or scope. All37review/arbitration/import tests pass.
Prepared review:68items,64objects,zero missing language pairs,65batches.
Current source hashes, candidate hashes and reviewer code hash are recorded in
preparation.json. No AI call was made by the agent.

Operator command (writes review outputs only; no canonical apply):

```bash
pushd /home/jjcarron/proj/50-Ohms/ham-translator >/dev/null
canonical_repo="$PWD/tmp/content-integration-20261207/canonical"
pushd 50ohm-ai-translation-tool >/dev/null
uv run --locked python -m question_pipeline.run_canonical_content_review \
  --config config/local.toml \
  --task-id content-review-1e9aae9ec-20261207-luna-filtered-v1 \
  --canonical-root "$canonical_repo/canonical" \
  --translation-run-fr work/ai_output/runs/content-fr-1e9aae9ec-20261207-deepseek-v3.2-v1 \
  --translation-run-it work/ai_output/runs/content-it-1e9aae9ec-20261207-deepseek-v3.2-v1 \
  --model openai/gpt-5.6-luna \
  --batch-size 3 --max-batch-chars 7000 \
  --output work/ai_output/content_review/content-review-1e9aae9ec-20261207-luna-filtered-v1/review.json
popd >/dev/null
popd >/dev/null
```

Same filtered-glossary/static-system reviewer and internal temperature0.0 as
the preceding Luna run. After completion, check all items assessed with no
failures, perform Codex arbitration, obtain human validation, then apply accepted
candidates/corrections with the recorded guards. Preserve these preparation and
recovery records alongside the final accepted manifest. Do not publish the new
review sites or release before this validation sequence is complete.

## Completed Luna review and Codex arbitration

Luna assessed68/68items,0failures. Codex examined85findings:73retained and12rejected, yielding67complete-field replacements after merging. Six additional source-format/terminology proposals remain separate from Luna findings. The operator workbook review_codex_arbitration.xlsx and its full JSON manifest are under the named review task in the translation tool work directory; hashes are recorded in preparation.json. Human validation is pending.

H1 asks to align Saugkreis/Sperrkreis with approved ED214/ED215 translations in Revision_3.0.10, including the corresponding glossary entries; the content/slide proposals also distinguish the series passage circuit Leitkreis. No canonical payload or glossary entry was changed. Retain original Luna proposals, candidate checkpoints and offline recovery audit for the later guarded integration.

## Human validation — 8 December2026

ISQ approved integration and entered the Leitkreis correction in the workbook: circuit passe-bande série (Italian equivalent circuito passa-banda serie). The follow-up fixes Frequenzgang as réponse en fréquence; five French figure captions and the Leitkreis label/body are updated in the approved supplementary plan. Original operator input is preserved byte-for-byte in human_decisions.xlsx; review_validated.xlsx is the consolidated importer input.

The glossary is explicitly outside this apply: its general revision is deferred. The accepted candidate layer,73Luna findings(67mergedfields), and six supplementary fields must be applied sequentially with stale-content guards and accepted audits. No German wording or media is changed by this translation application.

## Applied and verified

237cachedunits per language reconstructed64FRand64ITpayloads. Native guarded review import applied67mergedcomplete-field corrections from73accepted findings(12rejected). Six supplementary fields were then applied after before/sourcehash checks.136complete language fields across all64objects match the approved final values exactly. The German payload tree has no differences from the pre-application state. Canonical model:2368objects,0errors,0warnings.

Global source-format audit:29hard scanner errors;27outside this64-object refresh,2known false positives in the German N_Ende sandbox because deliberately unbalanced dollar examples hide a source numbered list. No unexplained hard error in scope. Seven review signals are classified individually in verification.json; merged synonymous emphasis and source-specific word quotation are not forced to match raw counts.

FRFrequenzgang captions now use réponse(s) en fréquence; Leitkreis uses circuit passe-bande série / circuito passa-banda serie. Glossary remains unchanged by explicit ISQ instruction. No question-pool payload or question review status was changed by this content operation.

## Publication verification — 8 December2026

The regular three-language release Beta-2026-12-08 was built from canonical
commit386879832 and question-pool Revision_3.0.10. All artifact hashes, relative
search indexes and selected localized drawing hashes passed verification.
Drawing-review contains917drawings. Generated whitespace from existing
templates was retained; no cosmetic rewriting was applied to generated HTML.

PDFs completed two LuaLaTeX passes: DE417pages, FR418pages, IT414pages.
No missing characters; residual underfull boxes DE8/IT41 and one French TOC
overfull4.57323pt=1.607mm. Pages3and10 were visually checked in each language.
The French TOC overflow is small and corresponds to the previously accepted
visual condition; no change to layout or canonical content was made.

Corrective review refresh PRs81(FR) and82(IT) each contain85changed payloads
with zero reviewer conflicts. Full local builds, searches, source-language
navigation and language-specific widgets/diff routes passed. The pure export
baselines are recorded in publication-verification.json and each proposal's
review/updates/2026-12-08.json. Live databases and original comparison worktrees
are unchanged. Merge and baseline/gate rollout remain separate from release
publication; current proposed eligibility is340allowed/40blocked.

## Review rollout completed — 8 December2026

ISQ subsequently authorized fusion and rollout of PR81/82. Both deployment
workflows succeeded. The accepted pure export baselines are now installed as
original; both live workflow databases have340available/40blocked sections.
Users and existing review history were preserved, with nine gate-change audit
entries appended per language. See deployment/2026-12-08/ for accepted dry-run,
apply, backup checksums and server verification. The German instance is unchanged.
