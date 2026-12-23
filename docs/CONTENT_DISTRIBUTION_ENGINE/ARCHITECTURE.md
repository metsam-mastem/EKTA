# CDX Architecture

## 1. Runtime topology

```mermaid
flowchart TB
  CLI[CLI / Web App / Android UI]
  API[Versioned API]
  MCP[MCP Adapter]
  POLICY[Existing EKTA Policy and Runtime]
  PY[Python Control Plane]
  RUST[Rust Data Plane]
  DB[(SQLite Session Journal)]
  CAS[(Content-addressed Store)]
  HYPER[HyperCompress Adapter]
  DCP[Delivery Control Plane]
  KNOW[Knowledge Intelligence]
  TRANS[Transport Providers]
  DEST[Receiver / Offline Media]
  CLI --> PY
  API --> PY
  MCP --> POLICY --> PY
  PY --> RUST
  PY --> DB
  RUST --> CAS
  PY --> HYPER
  PY --> DCP
  PY --> KNOW
  RUST --> TRANS --> DEST
```

## 2. Control plane vs data plane

Python owns policy, orchestration, metadata and human-readable diagnostics. Rust owns bounded-memory streaming, chunk hashing, content-defined chunking, concurrency and high-throughput I/O. Both implement the same versioned transfer contract. The CLI must be able to run the Rust engine directly; Python bindings are an optimization, not a hard runtime dependency.

### Python responsibilities
- Parse and validate requests and JSON/TOML configuration.
- Resolve adapter capability, policy and target profile.
- Estimate resources and select a transfer strategy.
- Maintain lifecycle and SQLite transaction boundaries.
- Produce structured logs and receipts.
- Invoke existing HyperCompress, AEDS, UAPGE and Knowledge Intelligence authorities.

### Rust responsibilities
- Read streams in bounded buffers.
- Compute chunk and object digests.
- Detect content-defined chunk boundaries.
- Schedule bounded parallel transfers.
- Retry idempotent chunk operations.
- Reconstruct output streams and verify byte counts.
- Expose stable CLI and optional PyO3 binding.

## 3. Content identity model

Use distinct identifiers for distinct claims:

- `file_digest`: digest of the complete original byte sequence.
- `chunk_digest`: digest of a single chunk's bytes.
- `tree_digest`: commitment to normalized path entries and metadata.
- `package_digest`: digest of the exact package bytes.
- `source_revision`: immutable Git commit or source snapshot identifier.
- `session_id`: unique transfer attempt/workflow identity; not content identity.

BLAKE3 is a fast content fingerprint candidate. SHA-256 remains useful for compatibility with the existing Delivery Control Plane. Store algorithm and digest explicitly; never compare digest strings without their algorithm identifiers. Hashes detect corruption relative to a trusted digest but do not authenticate the publisher.

## 4. Three-tree architecture

### Filesystem Tree
Represents directories and entries. Path policy must define Unicode normalization, case sensitivity, reserved names, symlink policy, hard links, sparse files, timestamps and permission preservation. A portable profile should preserve only metadata it can safely and consistently reproduce.

### Content Merkle DAG
Represents byte identity independent of filename. A file maps to an ordered sequence of chunk references; a directory maps to normalized child entries; a package root commits to the tree. Repeated chunks are stored once in the content store. This is a storage and integrity graph, not a blockchain.

### Knowledge Graph
Represents semantic relationships: project → artifact → source commit → package → transfer receipt → evidence. It reuses EKTA's canonical typed graph and provenance contracts. Search/vector indexes are derived projections.

## 5. Storage model

- **SQLite portable database:** session journal, chunk map, retry state, local inventory and adapter metadata. WAL and transaction policy must be selected per filesystem and portability profile.
- **Content store:** immutable objects addressed by algorithm-qualified digest. Local filesystem implementation first; optional object-store adapters later.
- **Distributed database:** not a synonym for copying SQLite files. Multi-node coordination requires replication semantics, conflict policy, ownership, consistency model, tombstones and recovery. Use an event log/outbox plus explicit replication adapter; do not assume arbitrary multi-writer SQLite file sharing is safe.
- **Git:** source code, specifications, schemas and reviewed knowledge records. Large binary payloads should use a content store or approved release/object store, not ordinary Git blobs by default.

## 6. Session and transaction boundaries

1. Create a session record in PLANNED.
2. Snapshot source identity and policy.
3. Persist transfer plan before sending.
4. Persist chunk completion only after receiver acknowledgement and digest validation.
5. Reconcile receiver state after reconnect; sender-local progress alone is not authoritative.
6. Reconstruct to a unique staging path.
7. Verify whole-object digest and metadata policy.
8. Atomic rename/commit on the same filesystem where supported.
9. Emit receipt; preserve failed staging for diagnostics only under retention policy.

## 7. Resource governor

Every session declares limits for memory, disk, CPU, bandwidth, concurrent files, concurrent chunks, decompressed bytes, archive member count, wall-clock time and retry budget. Adaptive tuning must never exceed hard limits. Device thermal state, battery and Android background execution restrictions may reduce concurrency.

## 8. Security boundaries

- No arbitrary shell command from transfer metadata.
- SSH uses host-key verification and explicit credentials; no password or private key in JSON.
- API and MCP operations use existing authorization and audit paths.
- Archive extraction rejects traversal, absolute paths, duplicate normalized paths, symlink escapes, hardlink escapes, device files and resource bombs.
- QR payloads are untrusted input and must be size-limited, authenticated and expiry-bound.
- Boot images and APKs are treated as executable artifacts; signature, provenance and target compatibility checks are separate from transfer integrity.
