# EKTA Identity & Media Standard (EIMS)
**Document:** EIMS-ARCH-001  
**Version:** 0.1.0 (design baseline)  
**Status:** Proposed architecture — not yet a certified or deployed security standard  
**Repository:** `metsam-mastem/EKTA`

## Architecture diagram

Editable SVG: [EIMS architecture](../../assets/identity-media/eims-architecture.svg).

## 1. Purpose

EIMS defines one interoperable identity and provenance layer for EKTA cards, physical objects, hardware nodes, NFC/RFID tags, removable storage, optical media and archival media. A physical token is a pointer and proof carrier; the authoritative identity record and signed claims live in the EKTA registry.

Design principles:
- Local-first and offline-verifiable by default.
- Open formats, documented interfaces and replaceable hardware.
- Separate public identifiers from secrets and private keys.
- Cryptographic authenticity, physical tamper evidence and visual design are complementary layers, not substitutes.
- Every generated identifier is unique, versioned, revocable and auditable.

## 2. Identity object model

An EIMS identity record contains:
- `id`: globally unique UUIDv7 (or UUIDv4 where UUIDv7 is unavailable).
- `ekta_id`: human-readable, namespaced identifier such as `EKTA.HW.NFC.000001.V1`.
- `entity_type`: card, person-role, agent, device, component, document, dataset or media.
- `class`, `issuer`, `created_at`, `expires_at`, `status`.
- `claims`: typed assertions with issuer, issue time, expiry and evidence references.
- `media_bindings`: NFC, QR, barcode, optical disc, USB or archive references.
- `integrity`: SHA-256 digests of canonical manifests and payloads.
- `signatures`: detached signatures over canonicalized records.
- `events`: append-only lifecycle events (issued, bound, verified, transferred, suspended, revoked).

Never encode passwords, private keys, recovery codes or sensitive personal data in a QR code, barcode, NDEF record or public identifier.

## 3. Identifier and encoding profiles

| Mechanism | EIMS role | Payload guidance | Verification |
|---|---|---|---|
| QR (signed pointer) | Human/mobile entry point | HTTPS/local URI + opaque ID + compact signed claim or manifest digest | Verify issuer signature and status |
| Data Matrix | Small parts, labels and components | Compact opaque ID; optional lot/serial | Decode then resolve against registry |
| Code 128 | Logistics and inventory | Human-readable serial / asset number | Registry lookup; not cryptographic proof |
| NFC NDEF | Tap-to-open / tap-to-identify | URI + public ID; no secrets | Reader resolves ID and performs challenge-response where supported |
| Secure NFC | Authenticity and anti-cloning | Secure tag with per-tag keys and dynamic authentication | Verify cryptographic response and issuer policy |
| RFID | Inventory and proximity tracking | Random or namespaced asset ID | Backend/local registry; privacy-aware reader policy |
| Microtext / UV / IR / diffractive hologram | Visual and forensic tamper-evidence | Repeated micro-pattern, serial and optical feature | Human inspection / appropriate optical reader |
| PUF | Device-bound hardware fingerprint | Enrollment template or derived verifier, protected against leakage | Challenge-response protocol; evaluate environmental stability |
| FIDO2 / passkey | Operator authentication | Credential held by authenticator | WebAuthn/FIDO2 verifier |

Important: ordinary QR, barcodes, printed serials and decorative holograms are copyable. They identify an object but do not independently prove authenticity.

## 4. Security architecture

### 4.1 Trust layers
1. **Visual layer:** holographic foil, guilloché, microtext, UV/IR marks, laser engraving and tamper-evident substrate.
2. **Identifier layer:** UUID + EKTA namespace + serial; public and non-secret.
3. **Integrity layer:** SHA-256 digest of canonical JSON manifests and files.
4. **Signature layer:** Ed25519 detached signatures for software-issued records; key rotation and revocation metadata.
5. **Hardware layer:** secure NFC IC / secure element for device-held keys and challenge-response; FIDO2 for operator login.
6. **Audit layer:** append-only event log, signed checkpoints and exportable offline verification bundles.

### 4.2 Key management
- Private issuer keys must not be embedded in QR/NFC payloads or committed to Git.
- Keep production keys in a secure element, hardware security token or dedicated offline signing machine.
- Separate root, issuing and device keys; use scoped certificates and key IDs.
- Define key rotation, backup, revocation, compromise response and recovery before production.
- Development keys must be clearly marked and never trusted by production verifiers.

### 4.3 Offline verification
A verifier bundle contains issuer public keys, trust policy, signed identity manifest, file digests, revocation snapshot and verifier version. The verifier checks canonicalization, signature, digest, validity interval and revocation state without a network connection. Offline revocation is only as fresh as the latest imported revocation snapshot; display that timestamp.

### 4.4 Threat model
Threats include copied QR/barcodes, cloned low-cost tags, stolen devices, counterfeit labels, malicious firmware, compromised issuer keys, stale offline revocation data and archive bit-rot. Controls include cryptographic challenge-response, secure boot where available, signed firmware, least privilege, key rotation, tamper evidence, multiple backups and periodic restore tests.

## 5. Physical media families

| EIMS family | Examples | Best role | Notes |
|---|---|---|---|
| NFC plaque/card | ISO/IEC 14443 Type A/B; secure NFC tags/cards | Identity, tap-to-verify, access workflows | Use a secure tag/card when authenticity matters; basic NFC is only a data carrier |
| RFID asset tag | HF / UHF variants | Inventory and asset discovery | Read range, privacy and regional radio rules vary |
| USB Vault | USB flash, external SSD, hardware-encrypted drive | Portable offline workspace and transfer | Prefer encrypted storage, signed manifests and read-only recovery copy |
| Optical archive | DVD, DVD-DL, Blu-ray, BDXL | Offline distribution and cold copies | Verify media after writing; store multiple copies |
| Long-life optical | M-DISC-compatible media | Long-term cold archive | Longevity depends on media, drive, handling and storage; do not rely on marketing claims alone |
| Tape archive | LTO generations | Large-scale cold backup | Requires compatible drive, catalog, migration plan and periodic restore tests |
| Advanced research | Holographic / volumetric optical storage | Future technology research | Treat as R&D until a purchasable, interoperable and independently validated system exists |

DVD is not the endpoint: Blu-ray and BDXL increase capacity; tape is practical for large offline archives; future holographic or volumetric media remains a research track. No medium is permanent: maintain migration and checksum audits.

## 6. Proposed device profiles

### EIMS-NFC-01 — Identity plaque
- Printed/engraved EKTA ID, QR and optional Data Matrix.
- NFC NDEF record stores only a URI and opaque public ID.
- Optional secure NFC chip for cryptographic tag authentication.
- Metal/plastic/laminated substrate with tamper-evident overlay.
- Offline verifier can resolve a locally cached signed manifest.

### EIMS-USB-01 — USB Vault
- Encrypted volume, signed manifest, portable verifier and recovery documentation.
- Optional hardware-encrypted USB or separate FIDO2 authenticator.
- Read-only master image plus writable working partition where practical.
- No private signing keys stored as ordinary files.

### EIMS-OPT-01 — Optical archive
- Disc contains a manifest, file tree, SHA-256 checksums, signatures, README and verifier.
- Include media ID, write date, drive/software details and verification result.
- Verify after writing and at scheduled intervals; retain at least two independently stored copies.

### EIMS-TAPE-01 — Deep archive
- LTO cartridge label + barcode + unique media ID.
- Catalog maps media ID to signed archive manifest and file inventory.
- Track generation, drive compatibility, write date, verification and migration status.

## 7. Filesystem and repository conventions

Suggested structure for each physical/digital identity:
```text
identities/<entity-type>/<ekta-id>/
  identity.json
  manifest.json
  manifest.sig
  checksums.sha256
  media/
    qr.svg
    datamatrix.svg
    label.svg
  evidence/
  events/
  README.md
```

Large binaries should use Git LFS or release assets only when appropriate; source manifests, schemas, firmware, CAD source and documentation remain version-controlled. Never commit secrets, personal data or raw private-key material.

## 8. Canonicalization and signing

- Serialize JSON using RFC 8785 JSON Canonicalization Scheme before hashing/signing.
- Compute SHA-256 over canonical manifest bytes.
- Sign the digest or canonical bytes with the issuer's Ed25519 key.
- Store detached signature, algorithm, key ID and signature timestamp in a separate envelope.
- Verification must reject unknown algorithms, malformed canonicalization, invalid signatures and revoked keys.
- Do not invent a custom cryptographic algorithm or claim quantum resistance.

## 9. Implementation roadmap

**P0 — Software-only prototype**
- JSON Schema validation, UUID generation, EKTA ID allocator.
- QR/Data Matrix generation with opaque ID and signed manifest digest.
- Ed25519 signing, SHA-256 integrity verification and local revocation list.
- CLI: `eims create`, `eims sign`, `eims verify`, `eims revoke`, `eims export`.

**P1 — NFC prototype**
- Start with a low-cost NDEF tag for tap-to-open.
- Add a secure NFC tag/card for challenge-response; compare tag capabilities, key diversification and reader support.
- Test Android phone compatibility and a USB NFC reader.
- Record cloning, replay, lost-tag and offline-verification tests.

**P2 — USB and optical**
- Build encrypted USB Vault image and portable verifier.
- Create reproducible optical archive layout and post-write checksum verification.
- Test restore on a separate machine.

**P3 — Hardware and production**
- Prototype tamper-evident label, microtext and optical marks.
- Evaluate secure element, FIDO2 and PUF only against a documented threat model.
- Define manufacturing QA, serial issuance, key ceremony and revocation operations.

**P4 — Research**
- Evaluate holographic/volumetric storage and post-quantum cryptography using published standards and independently validated hardware/software.

## 10. Acceptance criteria

- Two independent machines can verify a signed identity offline.
- Altering one manifest byte causes verification failure.
- Duplicate EKTA IDs are rejected by the allocator.
- Revoked issuer keys and revoked identities are visibly rejected.
- QR/barcode copies are not treated as proof of authenticity.
- NFC clone/replay tests are documented for each selected tag type.
- USB and optical archives restore with matching checksums.
- Every device/media profile has a bill of materials, threat model, test plan and lifecycle policy.

## 11. Standards and references

- ISO/IEC 14443 — Proximity cards.
- ISO/IEC 15693 — Vicinity cards.
- ISO/IEC 18000 — RFID air-interface standards.
- ISO/IEC 16022 — Data Matrix.
- ISO/IEC 15417 — Code 128.
- ISO/IEC 18004 — QR Code.
- FIDO Alliance — FIDO2 / WebAuthn.
- RFC 8032 — Ed25519.
- RFC 8785 — JSON Canonicalization Scheme.
- NIST FIPS 180-4 — SHA-2.
- NIST FIPS 203 — ML-KEM (post-quantum key encapsulation; research/integration track, not a drop-in replacement for signatures).
- ECMA-378 — DVD.
- ECMA-319 / relevant Blu-ray specifications — optical media formats.
- LTO Consortium — LTO technology and generation compatibility.

**Disclaimer:** EIMS v0.1 is an EKTA design proposal, not a certification, security audit or claim of compliance with every cited standard. Validate exact editions, licensing, tag capabilities and regional requirements before procurement or production.
