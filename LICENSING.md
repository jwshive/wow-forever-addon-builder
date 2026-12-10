# Licensing policy

## Project license

WoW Forever Addon Builder is licensed under the Apache License, Version 2.0
(`Apache-2.0`). The unmodified authoritative license text is in [LICENSE](LICENSE),
and project attribution and trademark information is in [NOTICE](NOTICE).

Copyright 2026 Jason Shive.

Apache-2.0 includes an express patent grant from contributors. Contributions are
accepted under section 5 of that license and the [Developer Certificate of
Origin](DCO), version 1.1. The project does not require copyright assignment.

## File-level identifiers

New original source code and executable scripts should carry this identifier in
the file's comment syntax:

```text
SPDX-License-Identifier: Apache-2.0
```

Do not add that identifier to third-party files unless their license actually is
Apache-2.0. Do not edit the authoritative `LICENSE` or `DCO` texts.

Repository documentation is covered by Apache-2.0 unless a file states a
different license. Generated output does not acquire a license merely because
the generating script is Apache-2.0; templates must carry or document the terms
intended for their generated results.

## Third-party material

Every redistributed third-party work must have documented provenance and a
license compatible with its intended use. Record it in
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and include any license or NOTICE
text its terms require. Dependencies that are downloaded by users but not
redistributed should be recorded in the relevant dependency manifest rather
than presented as bundled content.

Do not add code, documentation, artwork, fonts, screenshots, fixtures, or other
assets whose license or redistribution rights are unknown.

## Distribution requirements

Every source archive and vendor-specific skill distribution must contain:

- `LICENSE`;
- `NOTICE`; and
- `THIRD_PARTY_NOTICES.md`.

Distribution verification must fail if those files are absent, altered
unexpectedly, or excluded from an archive. Release automation must generate a
`SHA256SUMS` file covering every published archive and manifest so users can
verify downloaded bytes independently of Git.

## Git object format and checksums

This repository uses Git's SHA-256 object format. Scripts must query it with
`git rev-parse --show-object-format` and must not infer it from object-ID length.
Tools that process object IDs must accept 64 hexadecimal characters and should
accept 40-character compatibility IDs when an external integration supplies
them.

Git object IDs and release-file checksums serve different purposes. Git object
IDs identify repository objects; entries in `SHA256SUMS` authenticate published
files. Release verification must not substitute one for the other.

## Trademarks and endorsement

The Apache-2.0 license does not grant trademark rights. Product and company names
may be used only as needed to describe compatibility or provenance. This project
must not imply endorsement by Blizzard Entertainment, OpenAI, Anthropic, or any
other third party.

This policy describes how the project is maintained; it is not legal advice.
