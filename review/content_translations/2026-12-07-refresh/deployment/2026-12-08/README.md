# Accepted French and Italian review-site rollout

PR81(FR) and82(IT) were merged after explicit ISQ authorization. Both GitHub
deployment workflows succeeded. All4310exported files per language match the
accepted manifests and pure export baselines; widgets, language navigation,
relative search indexes and original/review diff routes passed server checks.

The existing workflow databases now each allow340sections and block40. Only
nine status values per database changed. Users, stage/assignment/timestamp
fields and all previous audit records were preserved; nine new audit records
per language document the changes. Private SQLite online backups are retained
on the server. The German instance was not modified.

The included gate runner records this exact guarded operation; it is not a
new-database initializer or permission for a recurring overwrite. It refuses
new review activity, a stale manifest or database snapshot and changed section
membership/order. Dry-run and apply reports preserve the exact before hashes.
Basic Auth remains active on the static review sites. Workflow endpoints are
available; an authenticated user should still check their normal OAuth flow.
