# UDDF Architecture 0.1.0

## 1. Design goals

- Transport-neutral protocol implementation.
- Platform-specific access isolated behind narrow interfaces.
- Explicit device identity and capability declarations.
- Read-only discovery by default.
- Deterministic simulator-based development before physical hardware is available.
- Auditable authorization and diagnostic events.

## 2. Logical layers

```text
Control / Management UI
        |
Device Registry + Session Manager + Permission Gate
        |
Protocol Engine (framing, parser, command dispatch, timeout)
        |
Transport Contract
        +-- Android USB Host adapter
        +-- Windows HID adapter
        +-- Windows WinUSB adapter
        +-- Serial adapter
        +-- Virtual transport
        |
Physical or virtual device
```

The protocol engine MUST NOT import Android SDK, Win32, HIDAPI, libusb or serial-port platform APIs.

## 3. Component contracts

### Device Registry
Stores a UEIL device descriptor, source/evidence references, supported adapter versions and lifecycle state. It MUST NOT mint manufacturer identity or USB identifiers.

### Discovery
Returns observed interface metadata only: interface family, VID/PID when exposed by the OS, endpoint/interface descriptors when permitted, and observation timestamp. Unknown devices remain UNKNOWN or UNSUPPORTED.

### Session Manager
Owns connection lifecycle, exclusive device locks where required, cancellation, bounded queues and deterministic cleanup.

### Permission Gate
Checks requested capability at operation time. Discovery and information reads are separated from writes, flashing and actuation. Platform permission is necessary but does not replace UDDF authorization.

### Protocol Engine
Implements frame encoding/decoding, sequence correlation, payload limits, command validation, timeout handling and structured errors.

### Transport Adapter
Implements open/read/write/close, capability discovery, cancellation and transport-specific error mapping. Adapter declares OS, adapter version, device/firmware compatibility and permission requirements.

### Diagnostics
Emits structured events with timestamp, device ID, adapter ID/version, operation ID, result, duration and evidence reference. Secrets and sensitive payloads are redacted.

## 4. Platform mapping

| Platform | Preferred path | Escalation |
|---|---|---|
| Android | USB Host API in application process; standard HID input APIs where appropriate | Native/JNI only for justified gaps; system driver changes are out of scope |
| Windows | Inbox HID/CDC class driver | WinUSB for vendor-specific USB; custom KMDF/WDF driver only if a documented requirement cannot be met otherwise |
| Both | Same protocol contract and profile | Separate transport adapters; never assume transport equivalence |

Android USB Host access is app-scoped and permission-mediated. Windows driver package installation, signing and policy depend on OS version, architecture and deployment channel.

## 5. State model

`REGISTERED → DISCOVERED → IDENTIFIED → COMPATIBILITY_CHECKED → READY`

Exception states: `UNKNOWN`, `UNSUPPORTED`, `FAULTED`, `DISCONNECTED`, `QUARANTINED`.

Transitions require evidence. A successful USB open does not prove protocol compatibility.

## 6. Security and safety

- Discovery starts read-only.
- No implicit fallback from read to write.
- No unbounded packet sizes, retries, queues or timeouts.
- Validate all lengths, enum values, sequence IDs and command arguments.
- Do not execute device-provided strings as shell commands or code.
- Require explicit approval for firmware update, erase, calibration write, power control or physical actuation.
- Preserve a local safe state on host disconnect where the device controls hazardous outputs.
- Never bypass OS driver-signing or platform permission mechanisms.

## 7. Failure model

Required normalized classes: `DEVICE_NOT_FOUND`, `PERMISSION_DENIED`, `UNSUPPORTED_INTERFACE`, `PROTOCOL_VERSION_MISMATCH`, `MALFORMED_FRAME`, `CHECKSUM_MISMATCH`, `PAYLOAD_TOO_LARGE`, `TIMEOUT`, `DISCONNECTED`, `DEVICE_FAULT`, `UNAUTHORIZED_OPERATION`.

## 8. Non-functional requirements

- Bounded memory and queue growth.
- Deterministic cleanup after cancellation/disconnect.
- Versioned protocol and profile schemas.
- Reproducible tests with simulator fixtures.
- Structured logs without secret leakage.
- Adapter compatibility matrix tied to exact OS and device revisions.
