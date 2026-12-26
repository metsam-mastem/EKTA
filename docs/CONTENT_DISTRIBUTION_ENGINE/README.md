# Content Distribution & eXchange Architecture (CDX)

**Domain ID:** EKTA-CDX-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — integration architecture and contracts; runtime extensions NOT IMPLEMENTED by this package  
**Parent:** File Transfer & Distribution Engine (FTM)  
**Scope:** Content identity, packaging, transport, offline exchange, distribution, reconstruction and knowledge integration.

## 1. Purpose

CDX defines the integration architecture for moving arbitrary files, directory trees, source repositories, databases, application packages, models and knowledge collections between local devices, removable media, networks and approved distribution services.

It is not a competing archive engine, delivery registry, package manager, RAG runtime, MCP gateway, installer or Git implementation. It composes existing EKTA authorities:

| Concern | Existing authority | CDX role |
|---|---|---|
| Compression and archive inspection | `projects/hypercompress/` | Select and invoke adapters; no duplicate compressor |
| Delivery identity, manifest and lifecycle | Delivery Control Plane, `schemas/delivery-manifest.schema.json` | Add transfer-session references through additive migration only |
| Artifact formats and target profiles | AEDS / Artifact Atlas | Resolve artifact class and delivery profile |
| Installer and portable deployment | UAPGE | Delegate APK/portable/installer production |
| Android project generation | JARYAN Android Forge | Delegate Android build and APK validation |
| Knowledge retrieval | Knowledge Intelligence | Publish rebuildable indexes and evidence references |
| MCP execution policy | Plugin Orchestration / EKTA Runtime | Expose bounded operations through approved adapters |
| Source provenance | Git and SOURCE/RAKE | Preserve immutable source revisions and acquisition records |
| QR response and decoding | QR_FAST_RESPONSE | Reuse for QR parsing/security where compatible |

## 2. Architectural model

```text
Sources → Inventory → Identity → Plan → Package → Verify
   → Session → Transport → Receive → Reconstruct → Verify
   → Delivery Control Plane → Optional Knowledge Index
```

The system separates three trees and never treats them as interchangeable:

1. **Filesystem Tree (FST):** directories, paths, names, file metadata and hierarchy.
2. **Content Merkle DAG (CMD):** immutable byte/chunk identities and parent-child commitments.
3. **Knowledge Graph (KGR):** semantic entities, concepts, typed relations, citations and provenance.

A fourth structure, the **Transfer Session Graph (TSG)**, records source, destination, attempts, chunk receipts and recovery dependencies. It is operational state, not canonical knowledge.

## 3. Processing planes

- **Control plane (Python):** request validation, profile selection, policy evaluation, orchestration, JSON contracts, scheduling and reporting.
- **Data plane (Rust):** streaming I/O, content-defined chunking, hashing, bounded concurrency, transport framing and reconstruction.
- **Persistence plane:** SQLite session state, filesystem content store and optional remote object store.
- **Interoperability plane:** CLI, versioned HTTP API, MCP adapters, SSH/SFTP and removable-media handoff.
- **Knowledge plane:** canonical Git records plus rebuildable lexical/vector/graph projections.

Rust is a proposed performance core, not a prerequisite for the existing Python HyperCompress or AEDS vertical slice. The first integration should use adapters and preserve a working Python fallback.

## 4. Capability modules

| ID | Module | Responsibility |
|---|---|---|
| CDX-ID | Content Identity | BLAKE3/SHA-256 identities, file and chunk fingerprints |
| CDX-CDC | Content-Defined Chunking | Gear/FastCDC-style boundaries, stable chunk references |
| CDX-PKG | Package Coordination | HyperCompress adapter and package profiles |
| CDX-XFER | Transfer Session | Streaming, retries, resume and concurrency |
| CDX-TRN | Transport Adapters | LAN, HTTP, SSH/SFTP, USB, browser and approved remote stores |
| CDX-QR | Optical Rendezvous | QR pairing, session descriptor, compact chunk locator |
| CDX-REC | Reconstruction | Ordered chunk resolution, safe path restoration and verification |
| CDX-DB | State Persistence | SQLite session journal and content-store metadata |
| CDX-KNOW | Knowledge Integration | Git references, RAG projections and evidence links |
| CDX-API | Interfaces | CLI, API and policy-gated MCP tools |
| CDX-BOOT | Bootable Distribution | Verified boot media profile; delegates image building to target-specific tools |

## 5. Design invariants

- Original bytes are preserved unless an explicitly declared transformation is selected.
- A file extension is a hint, never a trusted content identity.
- All paths are normalized and confined to an explicit destination root.
- A receiver writes to staging and atomically finalizes only after verification.
- Every chunk has an index, length and digest; the complete object has an independent digest.
- Resume state is durable and validated against source identity and transfer-plan version.
- Network discovery never grants write or install permission.
- QR codes carry rendezvous metadata or compact references by default, not bulk file bytes.
- Fractal coding is experimental and cannot replace a lossless codec without round-trip proof.
- Blockchain is optional; local signed manifests and Merkle commitments are the default trust mechanism.
- Git remains source-history authority; derived indexes are rebuildable.
- No archive, APK, script, firmware or boot image is executed automatically after receipt.

## 6. State model

`PLANNED → PREPARING → TRANSFERRING → RECEIVED → VERIFYING → COMMITTED`

Failure/recovery states: `PAUSED`, `RETRY_WAIT`, `FAILED`, `QUARANTINED`, `CANCELLED`.

A transfer is not `COMMITTED` until the receiver has verified all required chunks, the reconstructed object digest, path policy and destination commit. Delivery lifecycle remains governed by Delivery Control Plane.

## 7. Integration workflow

1. Resolve source and target identities.
2. Inventory without mutating source.
3. Determine file types, sizes, sparse regions, compression characteristics and rights.
4. Build a deterministic transfer plan.
5. Select direct stream, chunked, content-addressed, optical-rendezvous or offline package mode.
6. Transfer through an explicit adapter.
7. Verify chunk and whole-object integrity.
8. Reconstruct in isolated staging.
9. Re-verify final paths, bytes and metadata.
10. Emit a receipt and attach evidence to the canonical delivery record.
11. Update only rebuildable knowledge indexes after authorization.

## 8. Maturity

This document defines an integration target. It does not claim that Rust runtime, adaptive chunker, QR payload transport, fractal codec, blockchain anchoring, generalized MCP/API endpoints, distributed database replication, APK installer, bootable image builder or end-to-end cross-device tests are implemented.

See [Architecture](ARCHITECTURE.md), [Protocol](PROTOCOL.md), [Patterns and algorithms](PATTERNS_AND_ALGORITHMS.md), [Interfaces and distribution profiles](INTERFACES_AND_PROFILES.md), [Operations and verification](OPERATIONS_AND_VERIFICATION.md), and [integration matrix](INTEGRATION_MATRIX.md).
