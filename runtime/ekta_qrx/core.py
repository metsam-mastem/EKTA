"""Bounded binary envelope codec for EKTA QRX v0.1."""
from __future__ import annotations

import base64
import hashlib
import json
import zlib
from typing import Any

PROFILE = "ekta.qrx.binary.v1"
DEFAULT_MAX_INPUT = 8 * 1024 * 1024
DEFAULT_MAX_OUTPUT = 32 * 1024 * 1024


class QRXError(ValueError):
    """Invalid or unsafe QRX envelope."""


def _canonical_json(value: dict[str, Any]) -> bytes:
    return json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False
    ).encode("utf-8")


def encode_envelope(
    data: bytes,
    media_type: str = "application/octet-stream",
    compress: bool = False,
    max_input: int = DEFAULT_MAX_INPUT,
) -> bytes:
    if not isinstance(data, bytes):
        raise TypeError("data must be bytes")
    if len(data) > max_input:
        raise QRXError("input exceeds configured limit")
    if not isinstance(media_type, str) or not media_type or len(media_type) > 255:
        raise QRXError("invalid media_type")
    stored = zlib.compress(data) if compress else data
    envelope = {
        "profile": PROFILE,
        "media_type": media_type,
        "compression": "zlib" if compress else "none",
        "original_size": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "payload_b64": base64.b64encode(stored).decode("ascii"),
    }
    return _canonical_json(envelope)


def decode_envelope(
    encoded: bytes,
    max_envelope: int = DEFAULT_MAX_INPUT * 2,
    max_output: int = DEFAULT_MAX_OUTPUT,
) -> tuple[bytes, dict[str, Any]]:
    if not isinstance(encoded, bytes):
        raise TypeError("encoded must be bytes")
    if len(encoded) > max_envelope:
        raise QRXError("envelope exceeds configured limit")
    try:
        obj = json.loads(encoded.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise QRXError("invalid UTF-8 JSON envelope") from exc
    required = {"profile", "media_type", "compression", "original_size", "sha256", "payload_b64"}
    if not isinstance(obj, dict) or set(obj) != required:
        raise QRXError("envelope fields do not match QRX v0.1")
    if obj["profile"] != PROFILE:
        raise QRXError("unsupported profile")
    size = obj["original_size"]
    if isinstance(size, bool) or not isinstance(size, int) or size < 0 or size > max_output:
        raise QRXError("invalid or excessive original_size")
    if not isinstance(obj["payload_b64"], str):
        raise QRXError("payload_b64 must be a string")
    try:
        stored = base64.b64decode(obj["payload_b64"], validate=True)
    except (ValueError, TypeError) as exc:
        raise QRXError("invalid base64 payload") from exc
    if obj["compression"] == "none":
        data = stored
    elif obj["compression"] == "zlib":
        decoder = zlib.decompressobj()
        data = decoder.decompress(stored, max_output + 1)
        if len(data) > max_output or decoder.unconsumed_tail:
            raise QRXError("decompressed payload exceeds configured limit")
        data += decoder.flush()
        if len(data) > max_output or not decoder.eof or decoder.unused_data:
            raise QRXError("invalid or excessive compressed stream")
    else:
        raise QRXError("unsupported compression")
    if len(data) != size:
        raise QRXError("original_size mismatch")
    digest = hashlib.sha256(data).hexdigest()
    if not isinstance(obj["sha256"], str) or digest != obj["sha256"]:
        raise QRXError("SHA-256 mismatch")
    if not isinstance(obj["media_type"], str) or not obj["media_type"] or len(obj["media_type"]) > 255:
        raise QRXError("invalid media_type")
    return data, {"media_type": obj["media_type"], "sha256": digest, "size": size}


def write_qr_png(envelope: bytes, output_path: str) -> None:
    """Render a standard QR PNG using the optional qrcode package."""
    try:
        import qrcode
    except ImportError as exc:
        raise QRXError("install optional dependency: pip install 'qrcode[pil]'") from exc
    qr = qrcode.QRCode(
        error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=8, border=4
    )
    qr.add_data(envelope)
    qr.make(fit=True)
    qr.make_image(fill_color="black", back_color="white").save(output_path)
