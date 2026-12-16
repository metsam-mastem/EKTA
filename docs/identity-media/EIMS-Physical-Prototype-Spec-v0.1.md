# EIMS Physical Prototype Specification
**Document:** EIMS-HW-001 · **Version:** 0.1.0 · **Status:** Prototype plan

## 1. Prototype family

Build four demonstrators that share one signed identity manifest:
1. **NFC Identity Plaque** — a physical card/plaque that opens the local identity record and, with a secure tag, can prove tag authenticity.
2. **USB Vault** — an encrypted portable archive containing the manifest, signed verifier bundle and selected EKTA files.
3. **Optical Archive Disc** — a reproducible DVD/Blu-ray/BDXL data layout with signed manifest and checksums.
4. **Deep Archive Cartridge** — a labeled LTO cartridge and catalog record; defer purchase until a compatible drive and realistic archive volume are available.

## 2. NFC plaque

### Functional variants
- **Basic demonstrator:** ordinary NFC Forum Type 2 / NDEF tag, URI + opaque EIMS ID only. This is for convenience, not anti-cloning.
- **Security demonstrator:** secure NFC tag/card supporting cryptographic authentication and per-tag keys (evaluate NTAG 424 DNA or an equivalent secure product against current vendor documentation).
- **Reader:** Android phone for basic NDEF; add a USB NFC reader for repeatable lab testing and secure-tag command support.

### Physical construction
- Substrate: PVC/PETG/acrylic or thin non-metallic laminate for the first prototype.
- Antenna: use a pre-made inlay/tag for prototype one; custom coil design is a later RF engineering task.
- Finish: printed serial, QR pointer, Data Matrix, optional diffractive foil and tamper-evident overlay.
- Avoid placing a metal layer directly over the antenna; tune and test the final assembled stack.

### Test plan
- Read/write NDEF with at least two reader devices.
- Measure read reliability at several orientations and distances.
- Confirm the tag never contains private keys, passwords or recovery codes.
- For secure tags, test challenge-response, cloned-memory behavior, replay resistance and key diversification.
- Record tag UID privacy limitations and avoid using a static UID as the sole authenticator.

## 3. USB Vault

- Prototype on a reputable USB flash drive or external SSD; do not begin with a custom PCB.
- Create an encrypted volume using a maintained, audited disk-encryption tool supported by the target operating systems.
- Include a signed archive manifest, checksums, portable verifier source/binary and recovery instructions.
- Maintain a separate offline recovery copy; test restore on a second machine.
- Do not store issuer private keys on the same portable volume as the data being verified.

## 4. Optical archive layout

Disc root:
```text
/EKTA_ARCHIVE/
  README.txt
  archive-manifest.json
  archive-manifest.sig
  checksums.sha256
  /IDENTITY/
  /DOCUMENTS/
  /MEDIA/
  /SOFTWARE/
  /VERIFIER/
```

- Generate checksums before burning.
- Burn using a supported drive and finalize the disc.
- Read the entire disc back and verify every checksum.
- Record disc ID, media type, manufacturer batch, drive model, software version and verification date.
- Keep two or more copies in separate locations and periodically migrate data to current media.
- Treat M-DISC as an archival medium option, not a guarantee of permanent retention.

## 5. Initial bill of materials

| Item | Prototype quantity | Notes |
|---|---:|---|
| Basic NFC tags/cards | 3–5 | NDEF workflow |
| Secure NFC tags/cards | 2–3 | Only after checking datasheet and supply |
| USB flash or SSD | 2 | One working copy, one recovery copy |
| DVD or Blu-ray media | 2–4 | Use a compatible writer and reader |
| Non-metallic card substrate | 3 | For antenna-safe construction |
| Tamper-evident label stock | 1 small pack | Physical evidence layer |
| Optional holographic foil | 1 sample pack | Visual anti-counterfeit aid only |
| USB NFC reader | 1 | Optional; check supported tag commands |
| Storage cases | As needed | Dry, cool, dark storage |

## 6. Safety, privacy and acceptance

- Do not use prototype tags for door access, payment, safety-critical control or production identity.
- Do not publish personal records or secrets in a public Git repository.
- A copied QR or barcode must never be accepted as proof of authenticity.
- Pass criteria: successful tap-to-resolve, offline manifest verification, tamper detection, reproducible optical restore and documented limitations.
- Each physical sample receives a unique EIMS ID and a signed manifest; sample keys are development-only.
