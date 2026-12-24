# German site refresh — 24 December 2026

The normal generator main (`764cfb4`) successfully rebuilt the German site from
the current canonical content and the 1,672-question canonical publication.
There are 4,344 generated files. Both staged question inputs are byte-identical
to question-pool `question_pool_ch-de.json` (SHA-256
`5a10de27eda30a83212b1e54796c999da323c9f196c051ba2630d26954606a5b`).
All five question publications are synchronized with canonical. Search validation
passed: 1,745 index entries and 93 term entries. Search entry counts are not the
canonical question count.

The first strict staging check found identical JSON values but different byte
encoding. The wrapper now copies already normalized publications byte-for-byte;
legacy rationale normalization is retained. Six targeted tests passed, and the
build was repeated successfully. The generator repository/feature checkout was
not changed; no Next generator was used. Review controls and browser shuffling
are disabled. No old runtime-support manifest was used.

All seven reactivated questions are in the input catalogue. BE116 is referenced
by the learning source. VA305, AD621, VP003, VP004, VM003 and VU023 have no current
learning-page references: rebuilding does not invent pedagogical placement or
add source Markdown references. The canonical chapter placement and input
catalogue still contain all seven. No German pedagogical text was changed.

The isolated generated site and runtime reports are under orchestrator
`tmp/german-site-20261224/`. Final preview/release placement is awaiting operator
clarification. The three-language official release checkout remains untouched.
