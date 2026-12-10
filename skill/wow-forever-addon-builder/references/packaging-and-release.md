# Packaging and release

Treat local testing and public publication as separate authorization boundaries.
Installing a test build does not authorize a commit, push, tag, upload, release,
deployment, or announcement.

Use one canonical version and require manifests, changelog, filenames, tags, and
release metadata to agree. Build archives in temporary or ignored output paths.
Reject absolute paths, traversal, unexpected symlinks, secrets, local paths,
caches, editor files, tests, and development-only content from runtime packages.

Every distribution must include the applicable license and attribution files.
Generate a file manifest and SHA-256 checksum for each published archive. Make
archives deterministic by sorting entries, normalizing timestamps and permission
bits, and fixing compression settings.

Before publication, rerun validation from the exact tagged commit and extract the
curated notes for that version. Publication, replacement of existing assets,
deployment, and announcements each require explicit authorization. Reruns must
recognize completed targets and must not duplicate an upload after a partial
failure.
