# EKTA HyperCompress

**Status:** PROPOSED / MVP IMPLEMENTATION IN PROGRESS  
**Scope:** Local-first, lossless packaging and distribution of source-code and research-resource folders.

HyperCompress is an additive EKTA subsystem. It does not replace Git, Git LFS, package managers, or the existing repository/runtime architecture. Its first milestone is a usable local CLI that creates, inspects, verifies, and safely extracts reproducible archives.

## Goals

- Package mixed source-code and research-resource directories.
- Offer selectable compression profiles and multiple engines.
- Preserve relative paths and file bytes exactly.
- Produce a manifest with SHA-256 digests and file sizes.
- Verify archive contents before and after extraction.
- Support modular and incremental distribution in later milestones.
- Keep optional engines optional; a missing engine must fail clearly rather than silently changing the requested format.

## Non-goals for MVP

- Lossy compression or transcoding.
- Claiming a universal compression ratio.
- Replacing Git history or Git object storage.
- Automatically deleting duplicates from source directories.
- Executing extracted files.
- Cloud upload or remote synchronization.

## Architecture

`Scanner → Classifier → Planner → Engine Adapter → Package Writer → Verifier → Extractor`

The initial implementation uses Python 3.11+ and Python's standard-library archive engines (gzip, bzip2, xz). Zstandard and 7-Zip are planned adapters, not assumed dependencies. The CLI must report the selected engine and actual output size.

## Initial CLI contract

```bash
python tools/ekta_hypercompress.py compress ./resources --engine xz --output resources.ekpak
python tools/ekta_hypercompress.py inspect resources.ekpak
python tools/ekta_hypercompress.py verify resources.ekpak
python tools/ekta_hypercompress.py extract resources.ekpak --output ./restored
```

The MVP package is a tar-compatible archive with an embedded `EKTA-HYPERCOMPRESS-MANIFEST.json`. The `.ekpak` extension is a naming convention, not a claim of a finalized binary container specification.

## Profiles

| Profile | Initial policy |
|---|---|
| `fast` | gzip; prioritize throughput and compatibility |
| `balanced` | gzip; predictable resource use |
| `maximum` | xz; prioritize size over speed |
| `source-code` | xz initially; future dictionary and per-file routing |
| `portable` | gzip; broad standard-library compatibility |

Profiles are defaults, not guarantees. Users can override the engine explicitly.

## Integrity and safety

- SHA-256 is calculated for every regular file.
- Extraction rejects absolute paths, parent traversal, and links in the MVP.
- Extraction is staged in a new destination directory.
- Verification compares extracted file sizes and digests against the embedded manifest.
- Archive limits and resource quotas are required before processing untrusted archives at scale.
- Hashes provide integrity checks, not authenticity. Signing and encryption are separate future capabilities.

## Roadmap and acceptance

### M0 — Local CLI
- [ ] Compress a directory using gzip, bzip2, or xz.
- [ ] Embed a deterministic file manifest.
- [ ] Inspect archive metadata.
- [ ] Verify every member digest.
- [ ] Extract safely without path traversal.
- [ ] Add automated tests and CI coverage.

### M1 — Adaptive engines
- [ ] File classification and already-compressed detection.
- [ ] Zstandard and 7-Zip adapters with explicit availability checks.
- [ ] Benchmark harness reporting size, elapsed time, and peak memory.
- [ ] Profile recommendations based on measured results.

### M2 — Repository-scale packaging
- [ ] Chunking and content-addressable storage.
- [ ] Deduplication across packages without changing source files.
- [ ] Incremental package manifests and delta transfer.
- [ ] Modular package selection and resumable transfer.

### M3 — EKTA integration
- [ ] Runtime API and desktop UI.
- [ ] Package registry and provenance.
- [ ] Optional signatures, encryption, and recovery metadata.
- [ ] Offline distribution and USB workflows.

## Evidence policy

No compression ratio, benchmark, security audit, or production-readiness claim is valid until supported by reproducible test output. The current milestone is an implementation proposal plus initial code; unrun checks must remain marked **NOT RUN**.
