# Compute Atlas Source Artifact Recovery

**Recovery utility:** `tools/source_artifact_recovery.py`  
**Pinned artifact manifest:** `SOURCE/compute-atlas/acquisition-artifacts-2026-12-17.json`  
**Target:** an external/local source vault, not Git history  
**Snapshot:** 2026-12-24

## 1. Why recovery is required

The original acquisition workflow downloaded 50 pinned repository snapshots and verified all 50 archive SHA-256 values. The workflow's final ledger-commit step failed; the archive verification step itself succeeded.

The 11 batch artifacts remain in GitHub Actions temporary storage. Their total compressed artifact download size is 6,564,915,822 bytes (6.114 GiB). The 50 individual source archives total 3,369,550,719 bytes (3.138 GiB). The outer artifact ZIPs contain batch-level compressed bundles in addition to the individual source archives; the recovery utility keeps only the individual per-repository archives by default.

**Retention deadline:** all 11 source batch artifacts expire 2027-01-16. The separate integrity-ledger artifact expires 2027-01-19. Recover before these deadlines.

## 2. Storage requirements

- Final source archive vault: at least 3.2 GiB free.
- Sequential recovery staging: allow at least 2.1 GiB additional free space for the largest artifact ZIP.
- Recommended free space: 6 GiB or more.
- Keeping original artifact ZIPs with `--keep-artifact-zips` requires an additional 6.114 GiB; do not enable this unless duplicate archival evidence is required.

## 3. Authentication

The utility reads a token from `GITHUB_TOKEN`, `GH_TOKEN`, or the authenticated GitHub CLI session. Use a token with Actions read access. Never put a token in the repository URL, command arguments, a manifest or a log.

Termux:

```bash
pkg update
pkg install -y python gh
gh auth login
gh auth status
termux-setup-storage
```

## 4. Preflight

From the EKTA checkout:

```bash
python tools/source_artifact_recovery.py \
  --dry-run \
  --destination "$HOME/storage/shared/HEXA_SOURCE_VAULT_2026-12-17"
```

Preflight verifies that all 11 artifacts are still available, their IDs/names/run IDs/sizes/digests match the pinned manifest, and their retention deadlines have not passed. It does not download the archive payloads.

## 5. Recovery

```bash
python tools/source_artifact_recovery.py \
  --destination "$HOME/storage/shared/HEXA_SOURCE_VAULT_2026-12-17"
```

The utility:
1. Downloads artifacts sequentially to a temporary staging directory.
2. Verifies each complete artifact ZIP against GitHub's SHA-256 digest and exact byte count.
3. Reads the integrity ledger and checks the expected 50 repositories, zero missing IDs, zero rejected entries and total source bytes.
4. Extracts only the individual `SOURCE_ACQUISITION/repositories/*.tar.gz` members from each outer artifact ZIP.
5. Verifies each inner archive's exact size and SHA-256 against the ledger.
6. Promotes verified archives into `archives/<source-id>/` without overwriting conflicting files.
7. Writes the ledger, pinned artifact manifest, recovery report and `SHA256SUMS` under `metadata/`.
8. Deletes temporary artifact ZIPs unless `--keep-artifact-zips` is explicitly supplied.

The operation is sequential and resumable: already recovered files are retained if their digest matches; conflicting files are never overwritten.

## 6. Output structure

```text
HEXA_SOURCE_VAULT_2026-12-17/
├── archives/
│   ├── aider/
│   │   └── aider-<commit>.tar.gz
│   ├── qdrant/
│   └── ...
└── metadata/
    ├── acquisition-artifact-manifest.json
    ├── acquisition-ledger-2026-12-17.json
    ├── recovery-report.json
    └── SHA256SUMS
```

## 7. Extraction and use

Recovery intentionally does not extract source trees, install packages, run setup scripts, build projects or redistribute code. After recovery:

1. Register the vault directory as an optional HEXA mount.
2. Review the license and NOTICE files for each source.
3. Select only repositories needed for a specific workflow.
4. Extract with the existing RAKE safe-extraction command into an isolated workspace.
5. Inspect dependency closure and platform compatibility.
6. Run smoke tests in a sandbox before enabling a worker adapter.

## 8. License and provenance gate

The ledger's GitHub SPDX field is discovery metadata, not legal approval. `NOASSERTION`, missing-license and copyleft entries require explicit review. Source code, models, datasets, documentation, fonts and media may carry different terms. Recovery grants no right to redistribute or incorporate the sources into a commercial product.

## 9. Recovery acceptance

| Check | Expected |
|---|---|
| Artifact count | 11 |
| Artifact ZIP digest checks | 11/11 |
| Individual source archives | 50 |
| Per-archive SHA-256 | 50/50 |
| Total source archive bytes | 3,369,550,719 |
| Missing IDs / rejected entries | 0 / 0 |
| Source installation/execution | 0 |
| License approvals | 0 until separate review |
