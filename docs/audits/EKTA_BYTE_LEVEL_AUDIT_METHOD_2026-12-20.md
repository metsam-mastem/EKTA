# EKTA Byte-Level Audit Method — 2026-12-20

## Scope

The byte census operates on the Git object database at an exact commit, not on a possibly dirty working directory. Every tracked blob is read as raw bytes and SHA-256 hashed. Git blob IDs are recorded independently. This covers binary and text blobs equally.

## Required distinctions

- Git tree entry count is not blob count: trees, symlinks and gitlinks must be reported separately.
- A symlink blob contains a path target; do not follow it during census.
- A gitlink identifies a submodule commit; the submodule's bytes are not in the parent repository.
- A Git LFS pointer is a small text blob; the LFS payload is external and requires separate retrieval/rights/size accounting.
- Git history objects and dangling/unreachable objects are outside a tracked-tree census and require a separate object-database audit.
- SHA-256 equality is an exact-byte duplicate signal, not semantic equivalence.
- Empty files, generated files, vendored code and secrets need policy-aware review; never publish secret contents in reports.

## Reproducible command baseline

```bash
git rev-parse HEAD
git ls-tree -rz --full-tree HEAD
git ls-tree -r -l --full-tree HEAD
git cat-file blob <blob-sha>
```

The automated script added with this audit streams each tracked blob from Git, computes SHA-256, records size and path metadata, detects common LFS pointers, and emits JSON/CSV reports. It does not print file contents.

## Acceptance

- Record commit SHA and Git tree SHA.
- Enumerate all recursive entries and count blobs, trees, symlinks and gitlinks.
- Read every blob and calculate SHA-256; any failed read fails the census.
- Verify processed blob count equals the tree's blob count.
- Report exact duplicate groups, including path list and byte size.
- Report total tracked bytes and distributions.
- Record LFS pointers and explicitly state that external payload bytes were not included unless separately fetched and verified.
- Store reports as CI artifacts; do not commit generated sensitive manifests by default.
- Re-run after merge and compare manifests by path and digest.

## Limits

This is a tracked snapshot census, not proof of the absence of secrets in all Git history, not a full submodule/LFS payload scan, and not a semantic review. Add separate approved workflows for history scanning, submodule recursion, LFS payloads, and secret detection.
