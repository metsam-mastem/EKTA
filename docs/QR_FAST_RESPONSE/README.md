# QR & Fast Response Engineering

**Domain ID:** \`qr-fast-response-engineering\` (proposed; not yet added to the canonical taxonomy)  
**Implementation:** \`qr_response.py\` vertical slice v0.1.0  
**Runtime profile:** Offline-first; Android, Web/PWA, Windows and Linux targets  
**Evidence state:** IMPLEMENTED for the decoded-text action runtime; camera decoding and platform packaging remain NOT RUN.

Architecture decision: [ADR-QR-0001](ADR-QR-0001-offline-first-runtime.md).\n\n## 1. Scope

This subsystem accepts decoded machine-readable identifiers and routes explicitly authorized local actions. The architecture separates image capture, symbol decoding, payload interpretation, trust validation, action routing, local execution, and telemetry.

The first executable slice begins after symbol decoding. It does not claim to implement camera acquisition, QR/Data Matrix/Aztec decoding, platform UI, or a full cross-platform scanner.

## 2. System boundaries

- Capture adapters: Android CameraX, browser MediaDevices, desktop camera adapters. Platform-specific; not implemented in this slice.
- Decoder adapter: ZXing-C++ is the preferred initial evaluation candidate because its upstream project documents Android, WebAssembly, Python, Rust and other bindings, plus QR, Micro QR, rMQR, Aztec and Data Matrix support. Adapter integration and license review are still required.
- Payload normalizer: converts decoded text to a bounded, typed input.
- Trust validator: verifies version, action identifier, time window, key identifier, signature and replay nonce.
- Action registry: maps an allowlisted action identifier to a local handler. Unknown actions are rejected.
- Local persistence: SQLite replay store and optional application cache.
- Presentation adapter: returns structured results to Android, Web/PWA, Windows and Linux clients.
- Optional synchronization: outside the critical path; disabled in the offline profile.

## 3. Processing sequence

\`\`\`text
Camera / Image / NFC / API
        |
        v
Capture Adapter
        |
        v
Multi-format Decoder ----> Decode Diagnostics
        |
        v
Payload Size & Type Gate
        |
        +---- HTTPS URL ----> REQUIRES_CONFIRMATION (no fetch/open)
        |
        v
Envelope Parser
        |
        v
Signature + TTL + Nonce Validation
        |
        v
Registered Action Lookup
        |
        v
Local Handler
        |
        v
Structured Result + Telemetry
\`\`\`

The runtime must not execute shell commands, evaluate embedded scripts, or navigate to external URLs automatically. A QR payload is untrusted input even when it decodes successfully.

## 4. Offline action envelope

Version 1 is a compact JSON object with the fields in \`schemas/qr-action-envelope.schema.json\`. The signature is HMAC-SHA256 over canonical UTF-8 JSON with sorted keys, compact separators and the \`signature\` field omitted.

HMAC is a suitable first local prototype mechanism when the verifier has a protected shared key. It is not a public-verification format: a distributed verifier holding the same secret can also mint envelopes. For externally verifiable product passports or public QR labels, use an asymmetric signature profile (for example Ed25519) with a pinned public-key registry and a documented key-rotation/revocation process. Do not embed signing secrets in QR codes or client bundles.

Nonce consumption is transactional in SQLite. A production deployment must use a private application data directory, database permissions appropriate to the OS, backup/restore policy and concurrency tests. The default in-memory store is for tests and short-lived embedding only.

## 5. Latency design

The critical path should be deterministic and local:

1. Restrict decoder formats and image region of interest where known.
2. Downscale only when symbol module resolution remains sufficient.
3. Reuse camera frames and avoid repeated full-resolution conversions.
4. Parse bounded payloads; reject oversized input before expensive processing.
5. Keep key lookup and action registry in memory.
6. Use a local transactional nonce store; do not make a network call for validation.
7. Execute only registered handlers with bounded input and execution budgets.
8. Emit timing spans for capture, decode, parse, verify, replay check and action execution.

Do not state a latency target as achieved until measured on representative Android and desktop hardware. Report p50/p95/p99, throughput, memory, CPU, image conditions and cold/warm state. A decode-only benchmark must be reported separately from end-to-end response latency.

## 6. Cross-platform implementation strategy

- Android: CameraX capture adapter + native ZXing-C++ binding; application data storage for SQLite.
- Web/PWA: MediaDevices capture + ZXing-C++ WebAssembly or another verified WASM decoder; IndexedDB for local state where appropriate. Service Worker controls offline asset availability.
- Windows/Linux: native ZXing-C++ adapter or Python runtime bridge; SQLite local state.
- Shared contracts: JSON envelope schema, action identifier registry, result model and security test vectors.
- Shared implementation: Python reference runtime is the first deterministic contract prototype, not the final high-performance native core.

## 7. Security and failure behavior

| Condition | Required result |
|---|---|
| Invalid JSON/schema | REJECTED |
| Unknown key | REJECTED |
| Invalid signature | REJECTED |
| Expired or future-issued envelope | REJECTED |
| Replay nonce | REJECTED |
| Unknown action | REJECTED |
| Replay store unavailable | BLOCKED |
| External HTTP(S) URL | REQUIRES_CONFIRMATION; no network access |
| Registered handler failure | ACTION_FAILED |
| Oversized input | REJECTED |

Additional production gates: key provisioning and rotation, trusted clock policy, rate limiting, handler sandboxing where required, audit log retention, QR phishing UX, accessibility, and privacy review.

## 8. Acceptance criteria

- The decoded-text runtime works without network access.
- Only valid, signed, unexpired, non-replayed envelopes reach registered handlers.
- Unknown actions and external links are never automatically executed or opened.
- Payload size and action identifiers are bounded.
- Unit tests cover tampering, expiry, replay, invalid shape, unknown actions and oversized input.
- Benchmarks separate parsing/verification/action time from image decoding.
- Platform adapters are independently validated before cross-platform claims.

## 9. Current implementation boundary

Implemented in this slice: Python decoded-text runtime, HMAC verification, transactional SQLite replay protection, allowlisted action routing, external URL confirmation response, JSON Schema and unit tests.

Not implemented / not run: camera capture, native/WASM decoder integration, QR generation, Android UI, PWA UI, desktop packaging, persistent-key provisioning, Ed25519 public-verification profile, hardware benchmarks, full EKTA test suite and platform matrix.

## 10. Primary references

- ZXing-C++ upstream and supported formats/bindings: https://github.com/zxing-cpp/zxing-cpp
- GS1 Digital Link overview: https://www.gs1.org/standards/gs1-digital-link
- GS1 General Specifications: https://www.gs1.org/standards/barcodes-epcrfid-id-keys/gs1-general-specifications
- QR Code specification family: ISO/IEC 18004 (consult the licensed current edition for conformance work).

Accessed: 2026-12-20. Source compatibility and license status must be rechecked before dependency adoption.
