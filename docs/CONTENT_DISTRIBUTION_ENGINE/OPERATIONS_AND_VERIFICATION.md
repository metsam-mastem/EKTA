# CDX Operations and Verification

## 1. End-to-end workflow

### A. Intake
- Resolve source path or connector reference.
- Confirm caller authorization and source rights.
- Inventory without changing source files.
- Reject unsupported filesystem objects explicitly.
- Record source revision, path policy and inventory digest.

### B. Plan
- Resolve target platform, storage and transport.
- Estimate bytes, chunks, compression benefit, memory, CPU and bandwidth.
- Select adapter only when its capability record is AVAILABLE.
- Declare hard quotas, retry policy and overwrite behavior.
- Require explicit approval for overwrite, publish, install, execute or boot.

### C. Package
- Reuse HyperCompress for supported archive formats.
- Use Delivery Control Plane as the canonical delivery identity and manifest authority.
- Add a transfer-session record as a separate operational record; do not create a competing delivery manifest.
- Include license/provenance and SBOM where relevant.

### D. Transfer
- Negotiate protocol and target capabilities.
- Stream or send independently verifiable chunks.
- Persist receiver acknowledgements and retry state.
- Throttle based on resource governor and target constraints.

### E. Receive and reconstruct
- Validate session identity and expiry.
- Verify every chunk before accepting it.
- Reconstruct under a staging root.
- Normalize and validate paths.
- Enforce file count, expanded bytes, compression ratio, nesting depth and storage quotas.
- Do not execute received content.

### F. Commit and handover
- Verify final file and tree digests.
- Atomically finalize where filesystem semantics permit.
- Generate transfer receipt and link it to delivery evidence.
- Update searchable indexes only through approved ingestion workflow.
- Retain or clean temporary data according to explicit retention policy.

## 2. Acceptance matrix

| ID | Test | PASS condition |
|---|---|---|
| CDX-T01 | Small/empty files | Exact bytes and names |
| CDX-T02 | Large stream | Bounded memory; no full-file buffering |
| CDX-T03 | Chunk integrity | Corrupt chunk rejected |
| CDX-T04 | Resume | Receiver-confirmed chunks reused safely |
| CDX-T05 | Source mutation | Stale session rejected or replanned |
| CDX-T06 | Duplicate chunks | Reuse without content mutation |
| CDX-T07 | Path attacks | Traversal, absolute path and normalized collisions rejected |
| CDX-T08 | Archive bomb | Quotas stop extraction safely |
| CDX-T09 | Disk full | No partial final commit |
| CDX-T10 | Interrupted commit | Recoverable staging and journal state |
| CDX-T11 | Offline | Network-disabled workflow completes with included dependencies |
| CDX-T12 | QR pairing | Expiry, authentication and replay rejection |
| CDX-T13 | Multi-device | Supported target matrix verified |
| CDX-T14 | SSH | Host-key mismatch fails closed |
| CDX-T15 | APK | Signature, ABI, SDK and installation evidence |
| CDX-T16 | Bootable | Image boots on named hardware/firmware profile |
| CDX-T17 | Database | Snapshot consistency and restore verification |
| CDX-T18 | RAG | Source revision and provenance retained |
| CDX-T19 | MCP | Unauthorized operations denied and audited |
| CDX-T20 | Fractal experiment | Bit-exact round trip and measured benefit before promotion |

## 3. Benchmark protocol

Run on a declared device, OS, filesystem, CPU/RAM, storage medium and network topology. Use at least:
- small text/configuration files;
- source repositories with repeated content;
- mixed document/image/media folders;
- already-compressed archives;
- high-entropy/random data;
- large sparse files;
- model weights and database snapshots.

Measure:
- throughput (MiB/s);
- end-to-end latency;
- CPU time and peak RSS;
- bytes read/written;
- compression ratio;
- duplicate bytes avoided;
- retransmitted bytes;
- recovery time after interruption;
- verification overhead;
- energy/battery impact on mobile devices.

Record raw results, exact commit, toolchain, adapter versions, parameters and dataset digest. No benchmark result is transferable to other hardware without qualification.

## 4. Test status policy

Use only `PASS`, `FAIL`, `NOT RUN`, `BLOCKED`. A planned test is NOT RUN. Missing target hardware or credentials is BLOCKED. A passing unit test does not prove a real cross-device transfer or production readiness.

## 5. Rollout gates

- **G0 Architecture:** ownership and integration review complete.
- **G1 Python vertical slice:** local directory → chunked package → verify → restore.
- **G2 Rust data plane:** same protocol, differential tests against Python reference.
- **G3 LAN/QR:** authenticated pairing and nearby transfer.
- **G4 Resume/CAS:** interruption recovery and deduplication.
- **G5 Remote adapters:** SSH/SFTP and HTTP API security tests.
- **G6 App outputs:** Web/PWA and APK delegated to existing owners.
- **G7 Offline/bootable:** cold-start and named target hardware tests.
- **G8 Knowledge integration:** RAG/MCP adapters with policy and provenance.
- **G9 Experimental codecs:** fractal/Fibonacci/optical research accepted only by evidence.

## 6. Explicit non-goals

No kernel driver, firmware flashing, bootloader unlocking, device rooting, arbitrary remote shell, unreviewed archive execution, automatic public upload, or cross-tenant deduplication leakage.
