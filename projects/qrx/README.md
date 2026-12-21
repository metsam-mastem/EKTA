# EKTA QRX — Universal Matrix & Visual Encoding Engine

**Status:** architecture and reference implementation in progress; image decoder and language bridges are not validated.

QRX is the visual-carrier subsystem of EKTA. It must not duplicate identity, cryptographic trust, canonical knowledge, or action execution registries.

## Parent-system ownership
- EIMS: persistent identity, issuer trust, signatures, key lifecycle and revocation.
- UCODE: universal object envelopes, media-neutral manifests and object resolution.
- QRX: visual symbol profiles, image preprocessing, symbol encoding/decoding and carrier diagnostics.
- MUA: mathematical object and coordinate-frame contracts.
- Graph Runtime: canonical concept graph semantics.
- EKTA Runtime: allowlisted local actions; decoding never implies execution.
- MCP: explicit, permission-scoped tools and resources.

## Package map
- ARCHITECTURE.md — layers, pipeline, security and workbench.
- SPECIFICATION.md — draft interchange profile.
- INTEROPERABILITY.md — Rust, Go, Python, MATLAB and MCP.
- SOURCES.md — standards and dependency evaluation.
- ROADMAP.md — phases, acceptance and evidence.
- ../../runtime/ekta_qrx/README.md — Python reference package.

## Principles
1. Preserve ISO/IEC 18004 QR and ISO/IEC 16022 Data Matrix compatibility.
2. Use maintained upstream engines through adapters; do not silently fork standards.
3. Preserve source bytes, hashes, metadata and provenance.
4. Distinguish checksum integrity from issuer authenticity.
5. Never execute decoded content, fetch URLs or load scripts automatically.
6. Pin dependencies and produce shared conformance vectors.
7. Offline-first operation.
8. Reuse EKTA schemas, IDs, taxonomies and registries.

## Current implementation boundary
The Python package provides a deterministic binary envelope and optional QR PNG generation through the qrcode extra. It does not yet decode images, implement Data Matrix, implement Reed–Solomon, sign payloads or execute actions.
