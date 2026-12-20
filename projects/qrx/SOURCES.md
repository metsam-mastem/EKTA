# QRX Sources and Standards Register

Discovery register only. This is not blanket dependency approval or proof of conformance. Recheck versions, licenses, advisories and supported profiles before adoption.

| Source | Role | Status |
|---|---|---|
| ISO/IEC 18004 | QR Code symbology | Normative reference; obtain current licensed edition |
| ISO/IEC 16022 | Data Matrix symbology | Normative reference; obtain current licensed edition |
| ISO/IEC 21471 | Rectangular Micro QR (rMQR) | Verify current edition and scope |
| ZXing-C++ | Multi-format decoding / bindings | Candidate adapter; pin and license-review |
| Zint | Barcode generation library | Candidate adapter; pin and license-review |
| OpenCV | Image preprocessing / geometry | Optional CV adapter; pin and license-review |
| ZXing Java | JVM decoding/generation | Candidate adapter; compare feature and license fit |
| libsodium / Python cryptography | Cryptographic primitives | EIMS-owned trust integration |
| RFC 8785 | JSON Canonicalization Scheme | Relevant only if a signed JSON profile adopts it |
| RFC 8032 | Ed25519 | EIMS trust profile reference |

## Evaluation record
Record upstream URL, exact release/tag/commit, license expression and license-file hash, supported formats, platforms, bindings, maintenance signals, CVE/advisory review date, reproducible build, binary provenance, test corpus, limitations and approval decision.

No source code or binary is vendored by this document.
