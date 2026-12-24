# Question catalogue staging

The question-pool repository owns the canonical questions and its five publication
catalogues. Before a site build consumes them, the wrapper verifies their
synchronization with the selected canonical snapshot.

For German, the source is `50ohm-question-pool/question_pool_ch-de.json`. For
French and Italian, it is `builds/<lang>/question_pool_rev1_ch-<lang>.json` in
that repository. The wrapper stages the selected catalogue as both
`contents/questions/fragenkatalog_4.json` and `fragenkatalog_4pre.json`.
Current canonical publications are copied byte-for-byte, preserving JSON
encoding, whitespace, all questions and the deletion register. Both staged
copies must be identical to their publication source. Historical catalogues
whose rationale fields still need normalization retain the existing
compatibility conversion to a list; the source file itself is never modified.

`tests/test_question_publication_guard.py` verifies the publication guard,
exact current-catalogue staging in each language, and legacy rationale support.
A one-language validation build is available with `--language de`; release
creation and promotion require the complete DE/FR/IT build.
