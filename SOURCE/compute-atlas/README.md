# Compute Engine Atlas

Offline-first processing engine research, curated source acquisition and adapter planning. The 111-entry discovery inventory is retained for audit only; acquisition now defaults to the reuse-first curated allowlist.

## Source sets

- Discovery inventory (111 candidates): [repository-set.json](repository-set.json)
- Audited decisions for all 111 candidates and the supplied Dropbox PDF: [REPOSITORY_AUDIT_2026-12-17.md](REPOSITORY_AUDIT_2026-12-17.md)
- Acquisition allowlist (50 audited and commit-pinned entries): [curated-repository-set.json](curated-repository-set.json)
- PDF resource register (toolchains, package vaults, embedded, reverse engineering, device service, docs and model gates): [PDF_RESOURCE_REGISTER.md](PDF_RESOURCE_REGISTER.md)
- Model candidates (weights are a separate acquisition class): [model-candidates.json](model-candidates.json)
- Exact metadata and commit pins: [preflight-manifest-2026-12-17.json](preflight-manifest-2026-12-17.json)

KEEP does not mean legal approval, security approval, platform compatibility or offline readiness. Each acquisition still needs commit pinning, license/NOTICE inspection, dependency closure and size preflight.

## Acquisition workflow

The GitHub Actions workflow now reads curated-repository-set.json by default. All 50 selected repositories now have immutable commit pins from the successful metadata preflight. Piper now points to OHF-Voice/piper1-gpl; the archived rhasspy/piper repository is excluded. Kdenlive is conditional because MLT is the backend and its source repository is unusually large. A separate push-triggered preflight workflow resolved metadata and immutable commit SHAs for all 50 curated entries in sequential batches, without downloading source archives. A second workflow acquires the 50 snapshots in ten sequential five-repository batches. Ardour is a special case: GitHub's generated tarball omits source files, so it is fetched via a pinned full Git worktree with required-path checks. It runs bounded, sequential batches with a 1 GiB default transfer budget, a 300 MiB per-repository cap and a default batch size of five. Use dry_run first; this resolves metadata and immutable commit SHAs without downloading archives. Actual downloads must be limited to the curated registry.

For profile all with max_repos=10, offsets are 0, 10, 20, 30 and 40. The large profile isolates FreeCAD and KiCad; set max_total_mb=8192 and max_repo_mb=8192 for those source snapshots. Domain profiles use the same zero-based offsets into their own sorted selection. A repository larger than the per-repository cap is skipped rather than partially accepted.

## Archive strategy

Raw source archives are not committed into EKTA Git history. GitHub Actions is a bounded acquisition/staging worker, not permanent storage. Durable storage should use Dropbox with resumable upload sessions, per-file Dropbox content_hash verification, SHA-256 manifests and restore tests. The Dropbox workflow requires a one-time OAuth refresh token and app credentials stored as GitHub Secrets; the current connected GitHub integration cannot create those secrets.

Package caches are not downloaded wholesale. Build a separate dependency closure from each pinned project lockfile for each target triple (for example Android ARM64, Linux x86_64 and Windows x86_64). Model weights, datasets, installers and technical documents use separate manifests and license gates.

## Validation

See [VALIDATION_REPORT.md](VALIDATION_REPORT.md) for verified checks and NOT RUN items. The current adapter runtime is a limited local execution slice; it does not yet provide a general worker scheduler, sandbox, vector database, hardware I/O or production process isolation.


## Acquisition ledger reconciliation — 2026-12-20

The published acquisition ledger reports 50/50 curated repository snapshots and 3.138 GiB of source archive bytes across 11 acquisition batches, including the corrected Ardour Git-worktree snapshot. The ledger records GitHub Actions artifact storage with temporary 30-day retention; this is not durable offline-vault storage. Preserve the artifacts before expiry and migrate them to a configured durable backend with checksum verification and restore evidence. Remaining resource classes in `PDF_RESOURCE_REGISTER.md` are separate queues and are not implied to be downloaded. Generic resource acquisition and cache semantics are documented in [RAKE](../RAKE/README.md).
