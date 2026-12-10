# Profile migration

Use this reference only when transferring settings between characters or
migrating a legacy profile store.

Build logical identity from normalized character name and realm while retaining
readable display metadata. Prefer full-name APIs, then verified fallbacks; defer
capture when identity is incomplete. Keep game version as compatibility metadata,
not part of the logical-character key.

Canonicalize the complete store before listing or importing. Merge duplicate
records deterministically: prefer structurally valid and schema-compatible data,
then newer timestamps, then stable lexical tie-breakers. Merge independent addon
namespaces separately when a composite store contains them. Replace obsolete keys
so a second migration is a no-op.

Deep-copy imported data. Validate and clamp values before applying them. Import
preferences such as layout, scale, opacity, filters, and visibility, but exclude
source-character gameplay facts and caches unless the product explicitly defines
them as transferable.

Return structured applied, deferred, skipped, and failed results. A missing or
incompatible source must not reset destination settings. Test duplicate identity
variants, schema incompatibility, equal timestamps, repeated migration, current
character exclusion, and resolution/UI-scale changes.
