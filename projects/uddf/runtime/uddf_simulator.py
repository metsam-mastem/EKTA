"""UDDF 0.1.0 reference frame codec and virtual endpoint.

Standard-library only. This is a simulator, not a physical device driver.
"""
from __future__ import annotations

import argparse
import json
import struct
import zlib
from dataclasses import dataclass
from typing import Any

MAGIC = b"UDDF"
VERSION = 1
REQUEST = 0x01
RESPONSE = 0x02
ERROR = 0x7F
MAX_PAYLOAD = 4096
HEADER = struct.Struct(">4sBBHH")


class ProtocolError(ValueError):
    """Raised when a frame violates the UDDF protocol contract."""


@dataclass(frozen=True)
class Frame:
    message_type: int
    sequence: int
    payload: dict[str, Any]


def encode_frame(frame: Frame) -> bytes:
    if frame.message_type not in (REQUEST, RESPONSE, ERROR):
        raise ProtocolError("unsupported message type")
    if not 0 <= frame.sequence <= 0xFFFF:
        raise ProtocolError("sequence out of range")
    if not isinstance(frame.payload, dict):
        raise ProtocolError("payload must be a JSON object")
    payload = json.dumps(
        frame.payload, separators=(",", ":"), sort_keys=True
    ).encode("utf-8")
    if len(payload) > MAX_PAYLOAD:
        raise ProtocolError("payload too large")
    header = HEADER.pack(MAGIC, VERSION, frame.message_type,
                         frame.sequence, len(payload))
    body = header + payload
    return body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)


def decode_frame(raw: bytes) -> Frame:
    if len(raw) < HEADER.size + 4:
        raise ProtocolError("truncated frame")
    magic, version, message_type, sequence, payload_length = HEADER.unpack(
        raw[:HEADER.size]
    )
    if magic != MAGIC:
        raise ProtocolError("invalid magic")
    if version != VERSION:
        raise ProtocolError("unsupported protocol version")
    if message_type not in (REQUEST, RESPONSE, ERROR):
        raise ProtocolError("unsupported message type")
    if payload_length > MAX_PAYLOAD:
        raise ProtocolError("payload too large")
    expected_size = HEADER.size + payload_length + 4
    if len(raw) != expected_size:
        raise ProtocolError("frame length mismatch")
    body, checksum_bytes = raw[:-4], raw[-4:]
    expected_crc = struct.unpack(">I", checksum_bytes)[0]
    if (zlib.crc32(body) & 0xFFFFFFFF) != expected_crc:
        raise ProtocolError("checksum mismatch")
    try:
        payload = json.loads(raw[HEADER.size:-4].decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ProtocolError("invalid JSON payload") from exc
    if not isinstance(payload, dict):
        raise ProtocolError("payload must be a JSON object")
    return Frame(message_type, sequence, payload)


class VirtualDevice:
    def __init__(self) -> None:
        self.info = {
            "device_id": "uddf.virtual.reference-001",
            "manufacturer": "UDDF",
            "model": "Virtual Reference Device",
            "firmware": "simulator-0.1.0",
            "protocol_version": VERSION,
        }

    def handle(self, request: Frame) -> Frame:
        if request.message_type != REQUEST:
            raise ProtocolError("virtual endpoint accepts request frames only")
        command = request.payload.get("command")
        if command == "PING":
            result = {"ok": True, "command": command, "data": {"reply": "PONG"}}
            kind = RESPONSE
        elif command == "GET_INFO":
            result = {"ok": True, "command": command, "data": self.info}
            kind = RESPONSE
        elif command == "GET_STATUS":
            result = {
                "ok": True, "command": command,
                "data": {"state": "READY", "simulated": True}
            }
            kind = RESPONSE
        else:
            result = {
                "ok": False,
                "error": {
                    "code": "UNSUPPORTED_COMMAND",
                    "message": "Command is not supported",
                },
            }
            kind = ERROR
        return Frame(kind, request.sequence, result)


def transact(command: str, sequence: int = 1) -> dict[str, Any]:
    request = Frame(REQUEST, sequence, {"command": command})
    wire_request = encode_frame(request)
    decoded_request = decode_frame(wire_request)
    wire_response = encode_frame(VirtualDevice().handle(decoded_request))
    return decode_frame(wire_response).payload


def main() -> None:
    parser = argparse.ArgumentParser(description="UDDF virtual device simulator")
    parser.add_argument("command", choices=("ping", "info", "status"))
    args = parser.parse_args()
    command = {"ping": "PING", "info": "GET_INFO", "status": "GET_STATUS"}[
        args.command
    ]
    print(json.dumps(transact(command), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
