# EIMS Prototype CLI

A small local-first prototype for EKTA identity manifests, SHA-256 integrity, Ed25519 signatures and QR pointers.

## Install

```bash
cd tools/eims-prototype
python -m venv .venv
. .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install -e .
```

## Quick start

```bash
eims keygen --private-key ./private/issuer.pem --public-key ./trust/issuer.pub.pem
eims create --serial 1 --domain HW --profile NFC --entity-type device \
  --issuer ekta-root --key-id dev-issuer-01 --output ./records/device-000001.json
eims sign ./records/device-000001.json --private-key ./private/issuer.pem --key-id dev-issuer-01
eims verify ./records/device-000001.json --public-key ./trust/issuer.pub.pem --key-id dev-issuer-01
eims qr ./records/device-000001.json --output ./records/device-000001.png
```

## Security notes

- The private key is encrypted with a passphrase and created with restrictive file permissions; this is still not a hardware security module.
- Keep private keys outside Git and preferably on an offline signing device; back them up securely.
- QR output contains a public identity URI and digest only. A QR code is copyable and is not authentication.
- This prototype checks the manifest signature and expiry/status fields. It does not yet implement a trusted issuer registry, signed revocation snapshots, secure NFC challenge-response, FIDO2, hardware key storage or formal certification.
- Do not use for access control, payment, safety-critical identity or production credential issuance without security review and additional controls.

## Scope

This is an experimental starting point for the EIMS architecture. See:
- `../../docs/identity-media/EIMS-Architecture-v0.1.md`
- `../../docs/identity-media/EIMS-Implementation-Roadmap-v0.1.md`
- `../../schemas/eims-identity.schema.json`
