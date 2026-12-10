# WoW Forever Addon Builder

WoW Forever Addon Builder is a public, vendor-neutral agent skill for designing,
building, auditing, testing, and preparing releases for addons targeting World
of Warcraft: Forever. It does not create, validate, or claim support for Retail
or another World of Warcraft client flavor.

The project is in pre-release development at version `0.1.0`. GitHub Releases,
not the moving `main` branch, will be the stable distribution channel beginning
with `1.0.0`.

## Repository layout

```text
skill/wow-forever-addon-builder/  Canonical shared skill
scripts/                          Repository packaging and verification
tests/                            Deterministic fixtures and behavioral cases
.github/                          Governance, CI, and release automation
```

The canonical `SKILL.md`, references, validator, and shared assets are used for
both OpenAI and Anthropic packages. Vendor-specific metadata is added only to the
corresponding distribution.

## Development

Requirements:

- Git 2.41 or later for cloning an empty GitHub SHA-256 repository;
- Python 3.11 or later; and
- no third-party Python packages for validation and packaging.

Run the repository checks:

```shell
python scripts/verify_repository.py
python -m unittest discover -s tests -v
python scripts/build_distributions.py --output build
python scripts/verify_distribution.py "build/*.zip"
```

The build creates deterministic OpenAI and Anthropic archives plus
`SHA256SUMS`. The `build/` directory and archives are ignored by Git.

## Installation lifecycle

No stable package exists yet. After `1.0.0`, download the package for the target
agent platform and `SHA256SUMS` from the same tagged GitHub Release. Verify the
archive before installation using a SHA-256 tool available on the operating
system.

Install the extracted `wow-forever-addon-builder` directory in the platform's
documented user-scoped or project-scoped skill location. Do not keep both scopes
active unless the platform documents deterministic precedence; duplicate copies
can load different versions unexpectedly.

To update, download and verify a newer tagged release, then replace only the
installed skill directory. To pin or roll back, repeat the process with the
desired tagged release. To uninstall, remove that installed skill directory and
leave repositories and generated addons untouched.

Local GitHub-installed copies and privately hosted provider versions are separate
deployments. Updating one does not update the other.

## Repository integrity

This repository uses Git's SHA-256 object format. Confirm the format in a local
clone with:

```shell
git rev-parse --show-object-format
```

Published release files will be accompanied by a `SHA256SUMS` file. Git object
IDs and release-file checksums are separate integrity mechanisms; see
[LICENSING.md](LICENSING.md#git-object-format-and-checksums).

Tools and integrations that receive Git object IDs must support both 64-character
SHA-256 IDs from this repository and 40-character compatibility IDs from
external SHA-1 repositories.

## Contributing and support

Read [CONTRIBUTING.md](CONTRIBUTING.md) and sign off commits under the included
[Developer Certificate of Origin](DCO). Use the structured issue forms for bugs,
Forever client compatibility, and guidance corrections. Report vulnerabilities
privately as described in [SECURITY.md](SECURITY.md).

## License

Copyright 2026 Jason Shive.

Licensed under the [Apache License, Version 2.0](LICENSE). See [NOTICE](NOTICE),
[LICENSING.md](LICENSING.md), and
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for attribution, contribution,
third-party material, and distribution requirements.

World of Warcraft and Blizzard Entertainment are trademarks or registered
trademarks of Blizzard Entertainment, Inc. This project is not affiliated with
or endorsed by Blizzard Entertainment, OpenAI, or Anthropic.
