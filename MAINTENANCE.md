# Maintenance policy

## Forever client updates

New World of Warcraft: Forever client builds should receive an initial
compatibility triage within seven days. Guidance or fixtures are updated only
after the relevant interface value, API behavior, and Lua behavior are verified
from the installed client or an authoritative current source.

## Release support

Before `1.0.0`, fixes land on `main`. After the first stable release, the newest
minor release receives fixes; security or severe compatibility fixes may be
backported when maintainers explicitly designate an older supported line.

## Vendor formats

OpenAI and Anthropic format changes are reviewed when official specifications
change. One canonical shared skill tree remains authoritative; vendor packages
must not fork the core instructions.

## Deprecation

Deprecated guidance remains documented for at least one minor release when doing
so is safe. Unsafe or factually incorrect guidance may be removed immediately and
called out in the changelog.
