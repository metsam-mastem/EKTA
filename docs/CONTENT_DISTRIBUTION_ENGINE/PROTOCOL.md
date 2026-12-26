# CDX Transfer Protocol

## 1. Protocol layers

1. **Session negotiation:** protocol version, capabilities, limits, nonce, receiver identity and expiry.
2. **Manifest exchange:** object metadata, normalized paths, content digests and chunk map.
3. **Data transfer:** bounded binary frames carrying session ID, object ID, chunk index, offset, length and payload.
4. **Acknowledgement:** receiver-confirmed digest, durable-write state and retry classification.
5. **Reconstruction:** ordered chunk resolution and safe filesystem materialization.
6. **Commit receipt:** final digest, byte count, target path policy, timestamp, adapter and validation evidence.

JSON is used for control-plane records. Binary frames carry file bytes. MessagePack or CBOR may be evaluated for compact control messages, but JSON remains the initial interoperable representation.

## 2. Chunking strategy

Use content-defined chunking (CDC) for versioned or repeated datasets because fixed boundaries shift when bytes are inserted. Use fixed-size chunking for simple streaming, optical framing and predictable memory/resource envelopes. Chunker parameters are versioned and recorded.

Initial benchmark candidates:
- fixed 1, 4, 8, 16 and 32 MiB blocks;
- FastCDC/GearHash CDC with measured minimum/target/maximum sizes;
- adaptive selection based on file size, entropy/compressibility, storage, network and CPU budget.

No chunk size is universally optimal. Benchmark on representative files and target devices before changing defaults.

## 3. Resume semantics

A chunk is complete only when:
- payload length matches expected length;
- receiver recomputes and matches the expected digest;
- data is durably written according to the adapter's durability contract;
- acknowledgement identifies the exact session, object and chunk.

Resume negotiation exchanges receiver-confirmed chunks, not only sender-side progress. A changed source digest or incompatible plan version creates a new session or explicit re-plan; it must not silently reuse stale chunks.

## 4. Idempotency and retries

Every chunk write is idempotent for the tuple `(session_id, object_id, chunk_index, chunk_digest)`. Retry classification distinguishes transient network failure, quota exhaustion, authorization failure, integrity failure, unsupported format and permanent destination conflict. Use capped exponential backoff with jitter as the default. Fibonacci backoff is an optional benchmark candidate, not an assumed improvement.

## 5. Integrity hierarchy

- Chunk digest: verifies one received chunk.
- File digest: verifies reconstructed file bytes.
- Tree digest: verifies normalized directory structure and selected metadata.
- Package digest: verifies exact archive/container bytes.
- Signature: authenticates a signer under a configured trust policy.
- Merkle root: commits to a set of chunk/file digests and supports inclusion proofs.

A Merkle root is a compact commitment, not an independent cryptographic signature. Blockchain anchoring does not replace signatures, access control or local verification.

## 6. Transfer modes

| Mode | Use |
|---|---|
| DIRECT_STREAM | Small files, low-latency path |
| FIXED_CHUNK | Simple resume and constrained clients |
| CDC_INCREMENTAL | Evolving repositories, datasets and large files |
| CAS_SYNC | Shared content across packages/devices |
| MULTIPART_PARALLEL | High-bandwidth, stable links |
| LAN_PEER | Nearby devices, local hotspot/Wi-Fi |
| SSH_SFTP | Authenticated remote filesystem transfer |
| OFFLINE_PACKAGE | USB, SD card, local archive |
| QR_RENDEZVOUS | Establish a local session and exchange compact references |
| OPTICAL_DATA | Experimental multi-symbol optical payload transfer; separate codec and error-control layer |

## 7. QR and optical data

QR is primarily a rendezvous and bootstrap channel: session URI or local address, ephemeral public key/fingerprint, session nonce, protocol version, expiry and compact manifest reference. Do not put a multi-gigabyte file into a QR image.

For optical data experiments:
- split encoded bytes into independently numbered frames;
- include session ID, frame index/count, codec version and per-frame checksum;
- use erasure/error-correction coding above the QR symbol layer;
- tolerate missing, duplicated and out-of-order frames;
- authenticate the reconstructed payload;
- measure camera focus, exposure, screen refresh, motion, lighting and decoder throughput.

QR capacity is bounded; ISO/IEC 18004 describes a maximum Version 40-L byte-mode payload of 2,953 bytes, with lower capacity at stronger error-correction levels. Structured Append can associate multiple symbols, but receiver support and practical scan reliability must be tested. For large payloads, use QR to establish Wi-Fi/LAN transfer, not as the bulk channel.

## 8. Fractal and Fibonacci research boundary

Fractal transforms, self-similar representations and Fibonacci-derived layouts may be explored as optional transforms or coding experiments. They must be reversible, versioned, bounded in CPU/RAM and tested against random, compressible, incompressible and adversarial data. A fractal image codec is not a general-purpose lossless arbitrary-file compressor. The production default remains conventional lossless compression and byte-exact reconstruction.

Fibonacci sequences may inform deterministic sampling, progressive preview schedules or exploratory partition layouts. They are not intrinsically superior chunk sizes or retry schedules. Use measured adaptive chunking and capped exponential backoff as baselines.

## 9. Versioning and compatibility

Every control record includes protocol major/minor, schema version, algorithm IDs and adapter version. Unknown mandatory features fail closed; optional unknown metadata may be ignored only when explicitly marked optional. A protocol upgrade must retain a tested migration path for persisted sessions.
