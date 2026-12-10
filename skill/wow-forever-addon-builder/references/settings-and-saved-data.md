# Settings and saved data

Choose account-wide or per-character storage from product semantics. Separate
preferences from character gameplay facts, scans, progress, history, and caches.

Define defaults and a schema version in one place. Normalize loaded values,
validate types and enums, clamp geometry and numeric ranges, and recover from
corruption without silently erasing unrelated data. Preserve unknown fields when
forward compatibility requires it.

Migrations must be ordered, deterministic, idempotent, and testable from every
supported prior schema. Keep a backup or non-destructive fallback when a
migration cannot prove that the source is compatible.

Use the settings APIs actually available in the verified Forever client. Apply
safe changes immediately, defer protected changes during combat, and explain
when `/reload` is required. Options and child dialogs should close through normal
Escape behavior without stealing gameplay input when closed.

Reset actions must state their scope and require confirmation when they discard
substantial customization. Verify settings across reload, relog, resolution and
UI-scale changes, combat, and corrupted or partially missing SavedVariables.
