# EKTA Resource Storage Architecture

## Storage classes

| Class | Canonical path | Content | Versioning |
|---|---|---|---|
| Source metadata | resources/** | Manifests, catalogs, licenses, provenance, SHA-256, usage notes | Git commits |
| Release packages | GitHub Releases | ZIP bundles, offline packs, generated deliverables | Immutable release tag + asset checksum |
| Large object archive | External S3-compatible storage (future) | Large collections, mirrors, backups | Object versioning + lifecycle + checksum |
| Git LFS | Selective use only | Large files that must participate in Git checkout workflows | LFS pointer + remote object |

## Current implementation

The primary publisher now runs inside `.github/workflows/resource-launch.yml` immediately after the Actions artifact upload. It packages the measured output, verifies ZIP integrity, calculates SHA-256, writes a provenance manifest and checksum file, then creates the immutable GitHub Release. `.github/workflows/resource-release.yml` remains the backfill/recovery path for previously completed runs and includes manual dispatch plus a push-triggered latest-successful-run recovery path.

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

The first acquisition run (`50685076443`) remains recorded as historical evidence. The latest successful acquisition run is `50707616536`; its Actions artifact (`17398791742`) was converted into a published Release:

- [EKTA Resource Bundle — Run 50707616536](https://github.com/metsam-mastem/EKTA/releases/tag/resources-run-50707616536)
- ZIP asset: `ekta-resource-launch-50707616536.zip` (95,189,118 bytes)
- Package SHA-256: `0858013a3d6ba4507464ad9cde83dd69b626ff6b30c1b36f38038651f2fe01aa`
- Supporting assets: `resource-release-manifest.json` and `SHA256SUMS.txt`

The source workflow publishes directly, so future successful acquisitions do not depend on cross-workflow event delivery. The `workflow_run` trigger remains an additional idempotent path; the recovery workflow refuses to overwrite an existing release tag.

## Operational constraints

Release assets remain until their release or asset is deleted, subject to GitHub service policies and account limits; they are not an independent backup. Publication requires Actions read and repository contents write permissions. The workflow refuses to overwrite an existing tag.
