# Scoped German drawing import — 25 December 2026

ISQ authorized importing and directly localizing the five changed/new drawings,
independently of description translation. Frozen source: `715e51029c79c02140537ccc2bd4cbf01ff9262a`.
Canonical baseline: `522152b66`; local recovery tag `before-drawing-update-20261225`.

The maintained `import_incremental_german_source.py` ran in dry-run first,
then applied the reviewed workbook with five `--only-object-id` arguments:
`dr_ec2725d9655a`, `dr_4c48a1d86f3a`, `dr_dc6007178dd4`,
`dr_8106c9026b2f`, `dr_01726e1e1728`.
Four changed objects and one added object; zero blocking errors or ambiguities.
No sections, slides, static pages, structures or extra content are imported.
German assets/descriptions are copied byte-identically from the frozen source;
existing FR/IT descriptions are retained without translation or approval.

## Deferred descriptions — mandatory next translation input

`pending-descriptions.json` lists descriptions for **668, 744, 745 and 10106**.
The description for 648 is unchanged and does not need retranslating.
Do not rely solely on the next German source diff: these drawings now match the
source, so that diff may no longer select their still-pending descriptions.
Include this deferred queue explicitly in the next translation preparation,
alongside the subsequent applied content-import audit. Validate its recorded
German hashes, or supersede them with newer accepted source bytes. Keep the
normal DeepSeek → deterministic checks → Luna → arbitration → human approval
workflow; do not mark this queue complete just because SVG localization is done.

`german-source-import.json` is the applied audit accepted by the content
translation tool. Its media-derived selection contains all five objects;
preparation must restrict description work to the four queued objects rather
than treating unchanged 648 text as a new requirement.

Drawing label mappings, SVG rendering and verification evidence are recorded
separately in `review/drawing_localization/2026-12-25-upstream/`.
This scoped operation does not change the full content synchronization baseline
of 23 December, and does not authorize a release or review-branch refresh.
