# UDDF Implementation Plan

**Baseline:** 0.1.0  
**Current state:** simulator prototype staged; hardware adapters not implemented.

## Phase 0 — Contract baseline

- [x] Define architecture boundaries.
- [x] Define a bounded, versioned reference frame.
- [x] Reuse UEIL device identity schema.
- [ ] Validate profile example against the canonical schema.
- [ ] Run documentation/link and JSON checks in repository CI.

## Phase 1 — Simulator and protocol core

- [x] Implement frame encoder/decoder.
- [x] Implement virtual PING, GET_INFO and GET_STATUS endpoint.
- [x] Add malformed frame, CRC, version and payload-bound tests.
- [ ] Execute tests in a reproducible environment and attach CI evidence.

## Phase 2 — Platform adapters

Android:
- [ ] Enumerate supported Android API levels and USB Host requirements.
- [ ] Implement permission-mediated interface discovery.
- [ ] Implement endpoint selection and bounded bulk/interrupt transfers.
- [ ] Add lifecycle handling for detach, permission denial and process recreation.
- [ ] Build APK and test on physical Android hardware.

Windows:
- [ ] Choose HID, CDC/COM or WinUSB based on actual device descriptors.
- [ ] Implement adapter and device access policy.
- [ ] For WinUSB, define INF/package strategy only where required.
- [ ] Verify signing, installation and removal on supported Windows versions.
- [ ] Test x64/ARM64 only if included in support matrix.

## Phase 3 — Hardware characterization

Blocked until a physical target is identified:
- [ ] Record manufacturer/model/board revision and MCU/bridge IC markings.
- [ ] Capture connector pinout, voltage levels and electrical limits from authoritative evidence.
- [ ] Identify interface and descriptors without writing to device.
- [ ] Capture protocol traffic or obtain vendor protocol specification.
- [ ] Define non-destructive test fixture and isolation/current limits.
- [ ] Add hardware-in-loop tests with raw capture hashes.

## Phase 4 — Packaging and release

- [ ] Android APK signing and distribution manifest.
- [ ] Windows package/installer and signing plan appropriate to selected driver model.
- [ ] SBOM, license review, provenance manifest and checksums.
- [ ] Upgrade, rollback, uninstall and recovery tests.
- [ ] Compatibility matrix and release notes.

## Acceptance criteria

1. Protocol parser rejects malformed, truncated, oversized and checksum-invalid frames.
2. Simulator returns deterministic responses for all 0.1.0 commands.
3. Device profile validates against `schemas/ueil-device.schema.json`.
4. Platform adapters expose the same transport-neutral operation contract.
5. Permission denial and device detach produce bounded, structured errors.
6. No physical write/actuation occurs without explicit operation approval.
7. Hardware compatibility claims cite exact model, revision, OS and test evidence.

## Risk register

| Risk | Impact | Control |
|---|---|---|
| Unknown physical protocol | Incorrect implementation or device damage | Read-only characterization; no guessed commands |
| Wrong voltage/pinout | Hardware damage | Datasheet/measurement evidence and current-limited fixture |
| Unnecessary kernel driver | Signing, stability and security burden | Prefer OS class driver or WinUSB |
| Android host/device confusion | Integration failure | Confirm USB role, OTG support and power budget |
| VID/PID misuse | Enumeration conflict | Use legitimately assigned identifiers |
| False compatibility claim | User/device impact | Exact compatibility matrix and evidence states |
