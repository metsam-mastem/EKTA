# ADR-QR-0001: Offline-first QR action runtime

- **Status:** PROPOSED
- **Date:** 2026-12-20
- **Scope:** QR & Fast Response Engineering
- **Decision owner:** EKTA maintainers

## Context

EKTA needs a cross-platform identification and response capability that remains useful without network access. A decoded QR payload is untrusted input; decoding success does not establish identity, authorization, freshness, or safety. Camera capture and symbol decoding also have different performance and dependency profiles from action validation and local execution.

## Decision

1. Keep capture, symbol decoding, payload normalization, trust validation, action routing, local execution, and telemetry as separate interfaces.
2. Make the critical action path local-first and network-independent.
3. Accept only versioned, bounded, signed action envelopes for automatic local action dispatch.
4. Route actions through an explicit local allowlist; never execute arbitrary commands or scripts embedded in a QR payload.
5. Treat external HTTP(S) destinations as user-confirmation requests. Do not fetch or open them in the decoder/runtime layer.
6. Use transactional SQLite nonce consumption to prevent replay within the local trust domain.
7. Use HMAC-SHA256 only for the first local prototype. Publicly distributed QR labels require an asymmetric signature profile, public-key trust registry, rotation and revocation.
8. Evaluate ZXing-C++ as the first multi-platform decoder adapter candidate; do not make it a mandatory dependency until platform builds, format coverage, license and performance are verified.

## Consequences

- The initial Python vertical slice can be tested without camera hardware or network access.
- The Python runtime is a contract/reference implementation, not the final high-throughput native decoder.
- Decoder integration, Android/PWA/Desktop UX, key lifecycle, public-key signatures, and hardware benchmarks remain separate acceptance gates.
- A local device clock is a trust dependency for expiry checks; deployments requiring strong time guarantees need a trusted time policy or short-lived offline authorization window.
- A copied signed QR can still be used by the first device that consumes its nonce. Preventing cross-device first-use races requires a shared authority or device-bound token policy, which is outside the offline-only prototype.

## Rejected alternatives

- **Open any decoded URL automatically:** rejected due to QR phishing and navigation risks.
- **Embed a shared secret in the QR code:** rejected because the payload would disclose the signing key.
- **Use a network verification call for every scan:** rejected for the offline-first critical path.
- **Couple image decoding and action execution into one component:** rejected due to lifecycle, testability and security-boundary coupling.

## Reconsideration triggers

Revisit this ADR before public product launch, multi-device shared inventory, payment/identity workflows, regulated traceability, or any use case requiring third-party public signature verification.
