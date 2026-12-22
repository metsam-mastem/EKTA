# Compute Atlas Validation Report

**Review date:** 2026-12-17  
**Scope:** EKTA SOURCE compute atlas, repository allowlist, acquisition tooling  
**Status:** partial validation; acquisition and offline workload tests remain NOT RUN.

| Check | Result | Evidence |
|---|---|---|
| SOURCE catalog structure and IDs | PASS | `validate_compute_catalog.py` executed successfully in PR #305 and #306 validation jobs |
| Repository allowlist/profile references | PASS | Registry validator; 111 unique repository entries |
| Model candidate identifiers | PASS | Registry validator; 16 unique candidate records |
| Downloader unit tests | PASS | Unit tests executed by source validation workflow; includes profile selection, duplicate rejection, streaming hash and partial-file cleanup |
| EKTA full documentation/runtime CI | PASS | Existing docs-and-runtime workflow completed successfully in PR #305 and PR #306 |
| Core repository metadata resolution | PASS | GitHub metadata API confirmed 12 core repositories exist and returned default branch/license metadata |
| Remaining 99 repository metadata resolution | NOT RUN | Must be checked by subsequent bounded profile dry-runs |
| Full source archive acquisition | NOT RUN | No mass download started |
| Actions artifact upload/download | NOT RUN | Workflow is active; operator dispatch required |
| Full license and third-party notice review | NOT RUN | All candidate records remain review-required |
| Model weight downloads and model license review | NOT RUN | Model catalog only; weights intentionally excluded from GitHub source workflow |
| Offline build and workload benchmarks | NOT RUN | Requires platform-specific workers and reference workloads |
| Commercial-grade parity | NOT RUN | No parity claim is made |

## Core metadata probe

The following 12 repositories returned valid GitHub repository metadata:

- AcademySoftwareFoundation/OpenTimelineIO
- blender/blender
- FFmpeg/FFmpeg
- FreeCAD/FreeCAD
- ggml-org/llama.cpp
- godotengine/godot
- GStreamer/gstreamer
- KiCad/kicad-source-mirror
- microsoft/onnxruntime
- opencv/opencv
- PixarAnimationStudios/OpenUSD
- pytorch/pytorch

The API-reported license values are preliminary. For several projects GitHub returned `NOASSERTION`; this does not mean the project is unlicensed. Inspect upstream LICENSE/COPYING files and third-party notices before redistribution.

## Operational boundary

No upstream source was executed, extracted, built, installed, or committed. No 111-repository acquisition was started. The next safe operation is a `core` dry run from GitHub Actions, followed by a small actual acquisition batch after reviewing its metadata manifest.


## 2026-12-17 audit extension

- Discovery inventory: 111 unique repository candidates.
- Capability audit of original 111: 49 KEEP, 44 CONDITIONAL, 18 DROP.
- Acquisition allowlist: `curated-repository-set.json` with 50 entries (49 original KEEP candidates plus the maintained Piper replacement).
- Original 111-entry inventory is retained unchanged for traceability.
- Downloader workflow now defaults to the curated allowlist.
- New push-triggered preflight workflow resolves metadata and immutable commit SHAs for all 51 curated repositories sequentially in three batches (0, 20, 40); it performs no source downloads.
- Full audit and PDF review: [REPOSITORY_AUDIT_2026-12-17.md](REPOSITORY_AUDIT_2026-12-17.md).
- Dropbox archival workflow and resumable uploader have been added. Live Dropbox transfer remains BLOCKED until OAuth app credentials and refresh token are configured as GitHub Secrets.
- The new Python uploader tests and curated-registry validator have been added; the preflight workflow completed with PASS for registry validation and the full Python unit-test suite. A second preflight run is resolving the revised 50-entry set.

- The original `rhasspy/piper` repository is archived and marked REJECTED in the SOURCE catalog. It is replaced in the curated allowlist by `OHF-Voice/piper1-gpl` (GPL-3.0 code; voice models have separate license terms).
- Kdenlive is CONDITIONAL rather than a source-download default: MLT is the selected media backend, and GitHub reports the Kdenlive repository at approximately 5.2 GiB.
- FreeCAD and KiCad remain KEEP but are isolated in the `large` profile; their GitHub repository-size metadata is approximately 2.94 GiB and 4.39 GiB respectively. The downloader cap was raised to 8 GiB with sequential transfer and no parallel jobs.

- Content audit found that GitHub's generated Ardour tarball contained only a 588-byte README-GITHUB.txt placeholder. It is not accepted as source. A separate pinned Git-worktree acquisition workflow now validates the required Ardour source directories.
- Bulk acquisition must be evaluated by archive content, not HTTP 200 or SHA-256 alone. The special Ardour workflow is in progress; the placeholder archive is excluded from valid-source counts.


## Source acquisition progress (2026-12-17)

- Batch 0: 5/5 GitHub source snapshots downloaded; raw archives total 168,670,689 bytes; artifact successfully finalized.
- Batch 5: 4/5 valid source snapshots. Ardour's GitHub tarball was only 588 bytes and contained one README placeholder; this item is excluded and superseded by the special Git worktree archive.
- Batch 10: 5/5 source snapshots downloaded; artifact finalized at 985,345,076 bytes.
- Batch 15: 5/5 source snapshots downloaded; artifact finalized at 2,047,410,537 bytes. The workflow run was subsequently cancelled while queued batches were being resumed; the finalized artifact remains available.
- Ardour special acquisition: PASS; 23,506,063-byte source archive, 6,782 members, required source paths present, SHA-256 verified.
- Remaining batches 20, 25, 30, 35, 40 and 45 are being acquired by the sequential remainder workflow.
- Dropbox: BLOCKED because GitHub Actions does not yet have Dropbox OAuth secrets. Source artifacts are temporarily retained in Actions for 30 days.


## Final source acquisition status

- Selected repositories: **50/50 source snapshots downloaded**.
- Corrected Ardour snapshot replaces the 588-byte GitHub export-ignore placeholder.
- Total raw upstream archive bytes: **3,369,550,719 bytes (3.138 GiB)**.
- Per-batch download and SHA-256 generation: PASS.
- Cross-batch verification of all 50 archives against the immutable commit pins: PENDING; integrity-ledger workflow is queued.
- Dropbox persistence: BLOCKED pending OAuth secrets. GitHub Actions artifacts are retained for 30 days.
- Model weights, package dependency closures, SDKs and documentation/data packs: NOT RUN.


## Post-acquisition reconciliation — 2026-12-20

This section supersedes earlier acquisition NOT RUN statements for the curated 50-repository source snapshot set only.

| Check | Result | Evidence |
|---|---|---|
| Curated source snapshots | PASS — 50/50 | Acquisition ledger artifact from run 50599498912; 11 batches; 3.138 GiB source payload |
| Ardour source snapshot | PASS | Corrected pinned GIT_WORKTREE archive; the placeholder GitHub tarball was superseded |
| Inner archive SHA-256 records | RECORDED | Per-resource SHA-256 values in the acquisition ledger; independent restore verification remains required |
| Durable storage migration | BLOCKED | Current storage is temporary GitHub Actions artifacts; retention register lists 11 artifacts and expiry timestamps |
| Dropbox upload | BLOCKED / NOT EVIDENCED | Existing workflow requires DROPBOX_APP_KEY, DROPBOX_APP_SECRET and DROPBOX_REFRESH_TOKEN repository secrets; successful remote receipt not present in the ledger |
| Other PDF resource classes | NOT RUN | Toolchains, package dependency closures, model weights, technical documents, knowledge datasets, device-service tools, reverse-engineering tools and automation stack remain separate acquisition queues |
| Full offline readiness | NOT RUN | Requires dependency closure, runtime, models/data, license review, platform compatibility and offline workload/restore tests |

**Important distinction:** 50/50 refers only to the curated Git source snapshot allowlist. It does not mean all 111 discovery candidates, the 17 model candidates, toolchains, package caches or knowledge datasets have been acquired. GitHub Actions artifacts are temporary staging objects, not a durable offline vault.

See [ARTIFACT_RETENTION_REGISTER_2026-12-20.md](ARTIFACT_RETENTION_REGISTER_2026-12-20.md) for exact artifact IDs, sizes and expiry times. See [RAKE](../RAKE/README.md) for the new manifest-driven acquisition and content-addressed cache implementation.
