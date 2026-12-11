# UDDF Protocol Contract 0.1.0

## 1. Scope

This document defines a minimal reference framing protocol for the virtual device. It is not asserted to match any existing physical hardware. Physical protocol reverse engineering requires captures, datasheets or controlled measurements.

## 2. Frame format

All multi-byte integers are unsigned big-endian.

| Offset | Width | Field | Rule |
|---:|---:|---|---|
| 0 | 4 | Magic | ASCII `UDDF` |
| 4 | 1 | Protocol version | `0x01` |
| 5 | 1 | Message type | `0x01` request, `0x02` response, `0x7F` error |
| 6 | 2 | Sequence | 0–65535 |
| 8 | 2 | Payload length | 0–4096 |
| 10 | N | Payload | UTF-8 JSON object in prototype |
| 10+N | 4 | CRC-32 | CRC-32/ISO-HDLC over bytes 0 through 9+N |

Total frame size is exactly `14 + payload_length`. A receiver MUST reject invalid magic, unsupported version/type, truncated frames, extra trailing bytes, oversized payloads, invalid UTF-8/JSON and checksum mismatch.

The prototype uses JSON payloads for inspectability. A production binary payload schema may be defined only through a versioned compatibility decision.

## 3. Message types

- `REQUEST = 0x01`
- `RESPONSE = 0x02`
- `ERROR = 0x7F`

Sequence numbers correlate request/response pairs. A request sequence must not be reused while an operation is outstanding.

## 4. Commands

| Command | Payload | Permission |
|---|---|---|
| `PING` | `{}` | READ |
| `GET_INFO` | `{}` | READ |
| `GET_STATUS` | `{}` | READ |

No write, flash, erase or actuation command is included in 0.1.0.

## 5. Response envelope

Success response payload:

```json
{
  "ok": true,
  "command": "PING",
  "data": {"reply": "PONG"}
}
```

Error response payload:

```json
{
  "ok": false,
  "error": {
    "code": "UNSUPPORTED_COMMAND",
    "message": "Command is not supported"
  }
}
```

## 6. Timeout and retry

Timeouts are transport/operation policy, not encoded into the frame. A retry MUST preserve operation semantics and use a new sequence number unless the transport guarantees exactly-once delivery. Read-only commands may be retried under a bounded policy. Future non-idempotent commands require operation IDs and explicit deduplication semantics.

## 7. Compatibility

A major protocol version change is incompatible. Minor/patch compatibility rules must be defined before adding optional fields or commands. Unknown fields should be handled according to the negotiated schema version, not silently reinterpreted.
