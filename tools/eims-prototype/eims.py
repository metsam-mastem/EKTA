#!/usr/bin/env python3
"""EKTA EIMS prototype CLI — local-first identity manifests.

This is an experimental reference implementation, not a certified security product.
Keep private keys outside the repository and protect them with an offline backup.
"""
from __future__ import annotations

import argparse
import base64
import copy
import hashlib
import hmac
import getpass
import json
import os
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

try:
    import rfc8785
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric.ed25519 import (
        Ed25519PrivateKey,
        Ed25519PublicKey,
    )
except ImportError as exc:
    raise SystemExit(
        "Missing dependencies. Install with: python -m pip install -e ."
    ) from exc


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def canonical_bytes(value: Any) -> bytes:
    """RFC 8785 JSON Canonicalization Scheme."""
    return rfc8785.dumps(value)


def digest_record(record: dict[str, Any]) -> str:
    payload = copy.deepcopy(record)
    payload.pop("integrity", None)
    payload.pop("signature", None)
    return hashlib.sha256(canonical_bytes(payload)).hexdigest()


def signature_payload(record: dict[str, Any]) -> bytes:
    payload = copy.deepcopy(record)
    payload.pop("signature", None)
    return canonical_bytes(payload)


def read_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise SystemExit(f"Cannot read JSON file {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise SystemExit("Identity manifest must be a JSON object.")
    return value


def write_json(path: Path, value: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def command_keygen(args: argparse.Namespace) -> None:
    private_path = Path(args.private_key)
    public_path = Path(args.public_key)
    if private_path.exists() or public_path.exists():
        raise SystemExit("Refusing to overwrite an existing key file.")
    private_path.parent.mkdir(parents=True, exist_ok=True)
    public_path.parent.mkdir(parents=True, exist_ok=True)
    private_key = Ed25519PrivateKey.generate()
    passphrase = getpass.getpass("Set a passphrase for the private key: ")
    confirm = getpass.getpass("Confirm passphrase: ")
    if not passphrase or passphrase != confirm:
        raise SystemExit("A non-empty matching passphrase is required.")
    private_bytes = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.BestAvailableEncryption(passphrase.encode("utf-8")),
    )
    public_bytes = private_key.public_key().public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    fd = os.open(private_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "wb") as stream:
        stream.write(private_bytes)
    public_path.write_bytes(public_bytes)
    print(f"Private key: {private_path} (mode 0600; keep offline)")
    print(f"Public key:  {public_path}")


def command_create(args: argparse.Namespace) -> None:
    identity_uuid = str(uuid.uuid4())
    serial = str(args.serial).zfill(6)
    record = {
        "id": identity_uuid,
        "ekta_id": f"EKTA.{args.domain.upper()}.{args.profile.upper()}.{serial}.V1",
        "entity_type": args.entity_type,
        "class": args.class_name,
        "issuer": {"issuer_id": args.issuer, "key_id": args.key_id},
        "created_at": utc_now(),
        "expires_at": None,
        "status": "draft",
        "claims": [],
        "media_bindings": [],
        "integrity": {"algorithm": "SHA-256", "manifest_digest": "0" * 64},
        "signature": None,
        "events": [{"event": "created", "at": utc_now(), "actor_ref": args.issuer, "note": "Created by EIMS prototype"}],
    }
    write_json(Path(args.output), record)
    print(f"Created {record['ekta_id']} ({identity_uuid})")
    print(f"Manifest: {args.output}")
    print("Next: eims sign <manifest.json> --private-key <offline-key.pem> --key-id <key-id>")


def command_sign(args: argparse.Namespace) -> None:
    path = Path(args.manifest)
    record = read_json(path)
    try:
        passphrase = getpass.getpass("Private key passphrase: ")
        private_key = serialization.load_pem_private_key(
            Path(args.private_key).read_bytes(),
            password=passphrase.encode("utf-8") if passphrase else None,
        )
    except (OSError, ValueError) as exc:
        raise SystemExit(f"Cannot load private key: {exc}") from exc
    if not isinstance(private_key, Ed25519PrivateKey):
        raise SystemExit("The supplied private key is not Ed25519.")
    if record.get("status") == "draft":
        record["status"] = "active"
        record.setdefault("events", []).append(
            {"event": "issued", "at": utc_now(), "actor_ref": record["issuer"]["issuer_id"], "note": "Signed by EIMS prototype"}
        )
    record["integrity"] = {
        "algorithm": "SHA-256",
        "manifest_digest": digest_record(record),
    }
    signature = private_key.sign(signature_payload(record))
    record["signature"] = {
        "algorithm": "Ed25519",
        "key_id": args.key_id,
        "signature_base64": base64.b64encode(signature).decode("ascii"),
        "signed_at": utc_now(),
    }
    write_json(path, record)
    print(f"Signed {record.get('ekta_id')} with key {args.key_id}")


def command_verify(args: argparse.Namespace) -> None:
    record = read_json(Path(args.manifest))
    integrity = record.get("integrity") or {}
    signature = record.get("signature") or {}
    if integrity.get("algorithm") != "SHA-256":
        raise SystemExit("FAIL: unsupported or missing integrity algorithm.")
    expected = digest_record(record)
    if not hmac.compare_digest(expected, str(integrity.get("manifest_digest", ""))):
        raise SystemExit("FAIL: manifest digest mismatch (content changed).")
    if signature.get("algorithm") != "Ed25519":
        raise SystemExit("FAIL: missing or unsupported signature.")
    if args.key_id and signature.get("key_id") != args.key_id:
        raise SystemExit("FAIL: signature key ID does not match the requested key.")
    try:
        public_key = serialization.load_pem_public_key(Path(args.public_key).read_bytes())
        if not isinstance(public_key, Ed25519PublicKey):
            raise SystemExit("FAIL: supplied public key is not Ed25519.")
        raw_signature = base64.b64decode(signature["signature_base64"], validate=True)
        public_key.verify(raw_signature, signature_payload(record))
    except Exception as exc:
        raise SystemExit(f"FAIL: signature verification failed: {exc}") from exc
    if record.get("status") in {"revoked", "suspended", "expired"}:
        raise SystemExit(f"FAIL: identity status is {record.get('status')}.")
    expiry = record.get("expires_at")
    if expiry:
        parsed = datetime.fromisoformat(expiry.replace("Z", "+00:00"))
        if parsed <= datetime.now(timezone.utc):
            raise SystemExit("FAIL: identity has expired.")
    print("PASS: digest and Ed25519 signature verified.")
    print(f"Identity: {record.get('ekta_id')} | Status: {record.get('status')}")
    print("Note: revocation freshness and issuer trust must be checked against a trusted local registry.")


def command_qr(args: argparse.Namespace) -> None:
    try:
        import qrcode
    except ImportError as exc:
        raise SystemExit("Install QR support with: python -m pip install 'qrcode[pil]'") from exc
    record = read_json(Path(args.manifest))
    digest = (record.get("integrity") or {}).get("manifest_digest")
    if not digest or digest == "0" * 64:
        raise SystemExit("Sign the manifest before generating its QR pointer.")
    payload = f"ekta://identity/{record['id']}?digest={digest}"
    image = qrcode.make(payload)
    image.save(args.output)
    print(f"QR pointer written: {args.output}")
    print("The QR contains a public pointer and digest only; it is not proof by itself.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="eims", description="EKTA Identity & Media Standard prototype")
    sub = parser.add_subparsers(dest="command", required=True)

    keygen = sub.add_parser("keygen", help="Generate an Ed25519 issuer key pair")
    keygen.add_argument("--private-key", required=True)
    keygen.add_argument("--public-key", required=True)
    keygen.set_defaults(func=command_keygen)

    create = sub.add_parser("create", help="Create a draft identity manifest")
    create.add_argument("--domain", default="HW")
    create.add_argument("--profile", default="NFC")
    create.add_argument("--serial", type=int, required=True)
    create.add_argument("--entity-type", default="device",
                        choices=["card", "person-role", "agent", "device", "component", "document", "dataset", "media"])
    create.add_argument("--class-name", default="EKTA identity object")
    create.add_argument("--issuer", required=True)
    create.add_argument("--key-id", required=True)
    create.add_argument("--output", required=True)
    create.set_defaults(func=command_create)

    sign = sub.add_parser("sign", help="Hash and sign a manifest with Ed25519")
    sign.add_argument("manifest")
    sign.add_argument("--private-key", required=True)
    sign.add_argument("--key-id", required=True)
    sign.set_defaults(func=command_sign)

    verify = sub.add_parser("verify", help="Verify manifest digest and Ed25519 signature")
    verify.add_argument("manifest")
    verify.add_argument("--public-key", required=True)
    verify.add_argument("--key-id")
    verify.set_defaults(func=command_verify)

    qr = sub.add_parser("qr", help="Generate a QR pointer for a signed manifest")
    qr.add_argument("manifest")
    qr.add_argument("--output", required=True)
    qr.set_defaults(func=command_qr)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
