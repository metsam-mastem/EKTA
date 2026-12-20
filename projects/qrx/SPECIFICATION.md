# QRX Interchange Profile — Draft 0.1

**Status:** proposed internal profile; not an ISO/IEC standard and not yet frozen.

## Compatibility
QRX carries opaque UCODE-compatible objects inside standard carrier formats. The visual symbol remains standards-conformant QR/Data Matrix/etc.; QRX metadata does not alter the underlying symbol standard.

## Envelope fields
- profile: ekta.qrx.binary.v1
- media_type: IANA-style media type or application/octet-stream
- compression: none or zlib
- original_size: uncompressed byte count
- sha256: lowercase SHA-256 of original bytes
- payload_b64: base64 of stored bytes

Canonical serialization: UTF-8, sorted keys, compact separators, no NaN/Infinity. This is deterministic transport serialization, not a digital signature format. Use EIMS-approved signature envelopes for authenticity.

## Limits
Consumers MUST impose configurable maximum input, decoded, decompressed and image dimensions; reject malformed base64, unsupported profiles, unknown compression and size/hash mismatches. Decompression must be bounded. Never deserialize executable object formats or evaluate embedded code.

## Chunking (future profile)
Large objects require a separately specified chunk manifest with object ID, chunk index/count, per-chunk digest, total digest, ordering, duplicate policy, expiry and recovery strategy. Chunking is not implemented in v0.1.

## Error correction
QR error-correction levels and Data Matrix symbol constraints belong to the relevant standard and encoder adapter. QRX records selected profile and encoder version; it does not invent an incompatible parity scheme. Optical damage tolerance is distinct from cryptographic integrity.

## Versioning
Major versions break wire compatibility; minor versions add optional fields; consumers reject unknown required features. Every implementation must pass shared positive/negative vectors before claiming compatibility.
