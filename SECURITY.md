# Security policy

## Reporting a vulnerability

Do not open a public issue for an unpatched vulnerability, leaked credential,
unsafe release path, archive traversal issue, or instruction-injection weakness.
Use GitHub's private vulnerability reporting for this repository:

<https://github.com/jwshive/wow-forever-addon-builder/security/advisories/new>

Include affected versions, reproduction steps, impact, and any proposed
mitigation. Do not include real secrets or private user data.

## Supported versions

Before the first stable release, only the latest commit on `main` receives
security fixes. After `1.0.0`, the support window will be documented here for
each maintained release line.

## Scope

Security reports may cover the skill instructions, validators, packaging and
deployment scripts, GitHub Actions, archive handling, generated addon safety,
credential handling, and prompt-injection resistance.
