# Forever client targeting

Compatibility is evidence, not an inference from Retail documentation or an old
manifest.

## Verification order

When a local client is available, identify its product flavor, build, interface
value, supported Lua behavior, and relevant API/frame definitions from that
installation. Confirm that the destination is the Forever client before copying
files. When no client is available, use current authoritative sources and record
their date and scope; do not claim an in-game result.

Keep transient build and interface values in configuration, fixtures, or release
metadata that can be updated deliberately. Do not freeze them into general
engineering prose.

## Mixed repositories

Locate the Forever manifest and runtime boundary before editing. Preserve Retail
and other flavor implementations, tests, packages, and compatibility claims.
Shared code may be changed only when the Forever task requires it and the effect
on other flavors is understood and reported.

## Evidence record

Report the exact client build and interface value, how each was obtained, static
checks run, live behaviors observed, and checks not performed. An addon parsing
or loading is not proof that protected interactions, combat paths, persistence,
or patch compatibility work.
