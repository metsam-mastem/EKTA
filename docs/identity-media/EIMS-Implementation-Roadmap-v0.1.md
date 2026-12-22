# EIMS Implementation Roadmap
**Version:** 0.1.0 · **Status:** Proposed

## Work packages

| ID | Work package | Deliverable | Exit gate |
|---|---|---|---|
| EIMS-001 | Identity model | JSON Schema, UUID/EKTA-ID allocator | Schema tests pass; duplicate IDs rejected |
| EIMS-002 | Signing & integrity | SHA-256 + Ed25519 CLI | Tamper test fails verification |
| EIMS-003 | QR / Data Matrix | Printable labels with signed pointer | Scanner resolves local manifest; no secrets embedded |
| EIMS-004 | Offline verifier | Trust store + revocation snapshot | Verify with network disabled |
| EIMS-005 | NFC | NDEF prototype, then secure-tag evaluation | Clone/replay tests and phone compatibility report |
| EIMS-006 | USB Vault | Encrypted portable archive + verifier | Restore on a second machine |
| EIMS-007 | Optical archive | DVD/Blu-ray/BDXL/M-DISC layout | Post-write checksum and restore test |
| EIMS-008 | LTO archive | Media catalog and barcode workflow | Cataloged restore test |
| EIMS-009 | Physical security | Tamper seal, microtext, UV/IR and holographic samples | Inspection protocol and counterfeit limitations documented |
| EIMS-010 | Advanced research | Holographic storage / PUF / PQC evaluation | Evidence-based feasibility report |

## First prototype sequence

1. Implement schema validation and a local SQLite registry.
2. Generate UUID and human-readable EKTA ID; enforce uniqueness.
3. Canonicalize manifests using RFC 8785 and hash with SHA-256.
4. Sign using Ed25519 development keys stored outside the repository.
5. Generate QR and Data Matrix that contain only an opaque ID and manifest digest / signed pointer.
6. Build a CLI verifier that checks issuer trust, signature, digest, expiry and revocation.
7. Export an offline verification bundle with public keys and a timestamped revocation snapshot.
8. Add NFC NDEF tap-to-open; only then evaluate secure NFC challenge-response.
9. Package the same signed manifest and checksums into USB and optical archive images.
10. Add automated tests for tampering, duplicate IDs, expired identities, revoked keys, missing media and restore integrity.

## Safety and scope controls

- No custom cryptography.
- No private keys, passwords or recovery codes in Git.
- Do not treat visual holograms, QR codes or barcodes as cryptographic authentication.
- Do not promise archival lifetime; schedule periodic verification and media migration.
- Treat PUF, holographic storage and post-quantum integration as research until validated.
