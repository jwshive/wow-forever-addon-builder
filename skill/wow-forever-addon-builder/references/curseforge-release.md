# CurseForge release

Use this reference only when CurseForge is a selected distribution target.

Confirm the project identifier, author-upload API contract, authentication header,
supported Forever game-version identifier, dependency relations, and file type
from current authoritative CurseForge information. Do not reuse private project
IDs, slugs, tokens, or fixed game-version values from another addon.

Derive the release version from the project's canonical manifest or declared
version source. Require a matching non-empty changelog section. Serialize upload
metadata with a JSON library rather than interpolating release notes into JSON,
and upload the same verified archive and curated notes used for the corresponding
GitHub release.

Keep author tokens in protected CI secrets and never print them. Preflight all
required configuration before creating either public release. Record returned
file IDs for recovery. A rerun for an existing version must use the exact commit
already associated with that release and skip completed uploads; replacing or
repairing an existing file requires explicit authorization.

Report the verified public addon page and uploaded file only after the service
confirms them. Do not claim that a manifest interface value automatically selects
the correct CurseForge game version.
