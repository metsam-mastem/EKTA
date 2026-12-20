# EKTA Pin Communication Protocol (EPCP)

**Protocol ID:** EPCP · **Revision:** 1.0-prototype · **Status:** PROPOSED

## Purpose
Transport-independent command model for EPF host, RP2040 and auxiliary controllers. First implementation uses newline-delimited UTF-8 JSON over USB CDC and a restricted UART subset between RP2040 and AVR.

## Request
~~~json
{
  "version": 1,
  "request_id": "host-000001",
  "device": "EPF-01",
  "operation": "PIN.READ",
  "target": "RP2040:GP3",
  "parameters": {}
}
~~~

## Response
~~~json
{
  "version": 1,
  "request_id": "host-000001",
  "ok": true,
  "result": {"value": 1},
  "error": null
}
~~~

## Prototype operations
DEVICE.INFO, DEVICE.STATUS, PIN.LIST, PIN.READ, PIN.WRITE, PIN.CONFIGURE (allowlisted pins only), PIN.MONITOR (future stream), AVR.PING, SYSTEM.SAFE.

## Validation
- Exact protocol version; bounded unique request ID.
- Reject unknown operations, targets and unexpected parameters.
- Enforce per-pin operation allowlists and numeric bounds.
- Never accept arbitrary pin numbers or raw register writes from host.
- Bound message length and parser memory.
- Set outputs safe on malformed messages and watchdog/transport failure.
- Return structured error codes, not stack traces.

## Error codes
BAD_JSON, BAD_VERSION, BAD_REQUEST, UNKNOWN_TARGET, OP_NOT_ALLOWED, OUT_OF_RANGE, DEVICE_FAULT, TIMEOUT, NOT_IMPLEMENTED.

## Evolution
JSON-lines is for bring-up. High-rate capture/multi-device routing needs framed transport with explicit length, message type, sequence number, CRC and flow control. Preserve operation semantics and version the envelope. CRC is error detection, not cryptographic authentication.

EPCP is not a safety interlock. Firmware allowlists supplement, never replace, independent hardware protection and physical output disable.
