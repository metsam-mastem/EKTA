# EKTA Resource Storage Architecture

## Storage classes

| Class | Canonical path | Content | Versioning |
|---|---|---|---|
| Source metadata | resources/** | Manifests, catalogs, licenses, provenance, SHA-256, usage notes | Git commits |
| Release packages | GitHub Releases | ZIP bundles, offline packs, generated deliverables | Immutable release tag + asset checksum |
| Large object archive | External S3-compatible storage (future) | Large collections, mirrors, backups | Object versioning + lifecycle + checksum |
| Git LFS | Selective use only | Large files that must participate in Git checkout workflows | LFS pointer + remote object |

## Current implementation

The workflow .github/workflows/resource-release.yml publishes successful EKTA Office + Design Resource Launch artifacts as GitHub Release assets. It also supports manual recovery using a source workflow run ID.

It validates the source workflow identity and success state, downloads the named artifact, checks required files, creates a ZIP package, tests archive integrity, calculates SHA-256, writes a release manifest and checksum file, then creates a release only if its tag does not already exist. Existing assets are never overwritten.

Release tag format: resources-run-<workflow-run-id>.

## Placement policy

- Keep source code, schemas, metadata, manifests, licenses and small configuration files in Git.
- Store downloadable ZIPs, binaries, installers and offline bundles in GitHub Release assets.
- Do not commit generated binary payloads into ordinary Git history.
- Use Git LFS only where a binary must be checked out with the source tree; account for bandwidth and storage quotas.
- Move multi-GB collections and frequently updated mirrors to S3-compatible object storage when Release assets become operationally inefficient.
- Keep independent SHA-256 and provenance records in Git for every external binary.
- Do not execute downloaded source archives. Verify checksums, archive structure, licenses and path traversal safety before extraction.

## Recovery of the current acquisition

The current source artifact is workflow run 50685076443, artifact ekta-resource-launch, ID 17389927388. After this workflow is merged into the default branch, run EKTA Resource Release Publisher manually with run ID 50685076443. This converts the temporary Actions artifact into a persistent versioned Release asset.

The workflow_run trigger publishes future successful resource-launch runs automatically.

## Operational constraints

Release assets remain until their release or asset is deleted, subject to GitHub service policies and account limits; they are not an independent backup. Publication requires Actions read and repository contents write permissions. The workflow refuses to overwrite an existing tag.
