# CDX Patterns and Algorithms Atlas

## 1. Algorithm selection matrix

| Technique | Correct role | Default status |
|---|---|---|
| BLAKE3 / SHA-256 | Content fingerprint and integrity | Adopt as candidate; retain SHA-256 compatibility |
| Merkle DAG | Hierarchical content commitment and deduplication | Architecture pattern |
| Content-defined chunking | Stable boundaries across edits | Benchmark candidate |
| Fixed chunking | Simple bounded streaming | Initial implementation baseline |
| Zstandard | Lossless streaming compression | HyperCompress adapter candidate |
| Seekable Zstandard | Independent compressed frames and range access | Evaluate for large archives |
| ZIP / TAR | Interchange and packaging | Reuse HyperCompress |
| Reed-Solomon / fountain codes | Recovery from missing/corrupt optical frames | Research/adapter candidate |
| QR Code | Pairing, addressing, compact metadata | Reuse QR_FAST_RESPONSE where compatible |
| Fractal transforms | Experimental reversible transform | NOT PRODUCTION |
| Fibonacci patterns | Sampling/layout experiments | NOT PRODUCTION |
| Blockchain | Optional external commitment anchoring | NOT DEFAULT |
| Git | Versioned source and knowledge history | Existing authority |

## 2. Content-addressed storage

Store immutable chunks under algorithm-qualified keys. A file descriptor records ordered chunk references and the whole-file digest. Directory descriptors record normalized relative paths and child descriptors. This creates a Merkle DAG and enables:
- deduplication across packages and devices;
- incremental transfer of changed chunks;
- verification of partial downloads;
- reuse of identical model/data assets;
- reconstruction without relying on original filenames as identity.

Deduplication must not leak private cross-tenant content existence. Use tenant-scoped namespaces or keyed digests where the threat model requires it.

## 3. Compression routing

Classify before compression:
- already-compressed containers and media;
- high-entropy encrypted/random data;
- text/source/configuration;
- repetitive structured datasets;
- sparse files and zero runs;
- model weights and tensor formats.

Select no compression, fast compression or high-ratio compression based on measured benefit. Record input bytes, output bytes, elapsed time, CPU time and peak memory. Do not promise fixed ratios.

Seekable Zstandard uses independently compressed frames and a seek table to retrieve selected ranges without decompressing the whole archive. This is useful for large bundles and selective restore; frame size trades compression ratio against random-access overhead. See the [Zstandard seekable format](https://github.com/facebook/zstd/tree/dev/contrib/seekable_format).

## 4. QR-assisted transfer patterns

**Pattern A — Pair and stream:** QR encodes local endpoint, short-lived token, session nonce and protocol version; actual file bytes travel over Wi-Fi/LAN.

**Pattern B — Offline manifest exchange:** QR carries a compact signed manifest digest or package locator; files move via USB/SD or a local link.

**Pattern C — Optical frame experiment:** QR symbols carry numbered payload fragments protected by frame-level error correction and session authentication. This is experimental and likely lower-throughput than radio/network transfer.

Never encode a permanent bearer token, private key, password or unrestricted filesystem path in a QR symbol.

## 5. Blockchain and trust architecture

Default trust chain:
1. source revision and build provenance;
2. content digest and Merkle root;
3. signed manifest with key ID and signature algorithm;
4. trust-store verification;
5. receiver-side content verification;
6. append-only local audit event.

Optional external anchoring can publish a digest or Merkle root to a blockchain for cross-organization timestamp/consistency proofs. Never publish private file content, personal data or secret metadata. A blockchain does not prove that the original source was truthful, that the signer is authorized, or that a transfer is safe.

Git is already a content-addressed version-control system with object and tree structures; do not create a blockchain clone to solve ordinary repository history or integrity.

## 6. Tree model and knowledge integration

- Filesystem tree: where an item is located.
- Merkle DAG: which bytes are identical and how they compose.
- Knowledge graph: what an item means and how it relates to projects, decisions, evidence and sources.
- Transfer session graph: which device sent which content to which target and with what result.

RAG chunks must retain source revision, file digest, path, offsets, license/access state and parser version. Embeddings and retrieval indexes are rebuildable. MCP tools should expose bounded operations such as inspect, plan, verify and query receipt; destructive extraction, overwrite, publish, install or boot operations require explicit capability grants and approval.

## 7. Usability and useless-feature filter

Every feature proposal is scored on:
- user task completion improvement;
- reliability and recoverability;
- performance/resource cost;
- interoperability;
- security/privacy impact;
- implementation and maintenance cost;
- measurable evidence.

A feature is not accepted merely because it is novel. Mark it **USEFUL**, **EXPERIMENTAL**, **REDUNDANT**, or **UNJUSTIFIED**. Retire or defer a capability when no repeatable user outcome or measurable system property supports it. "Useless" is a negative design finding, not a runtime subsystem.

## 8. Fibonacci and fractal experiment protocol

For each candidate:
1. define the exact reversible transform or scheduling hypothesis;
2. establish baseline (fixed chunks, CDC, standard codec);
3. create representative and adversarial datasets;
4. run deterministic round-trip tests;
5. measure throughput, compression ratio, memory, CPU and failure recovery;
6. compare confidence intervals and repeatability;
7. accept only if it improves a stated metric without violating safety or compatibility.

Do not use mathematical visual resemblance as evidence of better compression or transfer performance.
