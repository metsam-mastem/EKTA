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
- Capability audit: 51 KEEP, 43 CONDITIONAL, 17 DROP.
- Acquisition allowlist: `curated-repository-set.json` with 51 KEEP candidates.
- Original 111-entry inventory is retained unchanged for traceability.
- Downloader workflow now defaults to the curated allowlist.
- New push-triggered preflight workflow resolves metadata and immutable commit SHAs for all 51 curated repositories sequentially in three batches (0, 20, 40); it performs no source downloads.
- Full audit and PDF review: [REPOSITORY_AUDIT_2026-12-17.md](REPOSITORY_AUDIT_2026-12-17.md).
- Dropbox archival workflow and resumable uploader have been added. Live Dropbox transfer remains BLOCKED until OAuth app credentials and refresh token are configured as GitHub Secrets.
- The new Python uploader tests and curated-registry validator have been added; their execution result must be taken from GitHub Actions, not inferred from the file changes.
