# Universal Device Driver Framework (UDDF)

**Version:** 0.1.0  
**Status:** IMPLEMENTED (documentation + simulator prototype); Android/Windows hardware adapters NOT IMPLEMENTED  
**Project class:** Cross-platform device integration framework  
**Target platforms:** Android and Windows  
**Hardware baseline:** Unspecified; device-agnostic architecture

## 1. Purpose

UDDF defines reusable contracts and a reference implementation for discovering, describing, communicating with, testing and packaging hardware integrations across Android and Windows.

UDDF is an independent EKTA project. It reuses EKTA's existing UEIL device descriptor and device-integration controls rather than creating a parallel device identity system.

## 2. Scope

- Device profiles and capability declarations.
- Transport-neutral protocol framing and command model.
- Replaceable transport adapters.
- Android USB Host integration boundary.
- Windows HID, WinUSB and serial integration boundaries.
- Virtual-device simulator and automated protocol tests.
- Diagnostics, permission boundaries and evidence records.
- Platform packaging guidance.

## 3. Explicit non-goals for 0.1.0

- No universal claim that one driver works for every device.
- No kernel driver implementation.
- No physical USB, UART, Bluetooth, I2C or SPI adapter is claimed implemented.
- No firmware flashing, electrical actuation or destructive device operation.
- No unsigned Windows kernel driver or Android system modification.
- No VID/PID assignment; identifiers must be validly allocated by the device vendor or USB-IF process.

## 4. Architecture decisions

1. Prefer standard OS class drivers (HID, CDC/ACM) when the hardware fits the class.
2. On Android, prefer app-scoped USB Host API access; an APK is not a kernel driver.
3. On Windows, prefer inbox class drivers or WinUSB for vendor-specific USB interfaces before considering a custom kernel driver.
4. Keep protocol logic transport-neutral and platform APIs behind adapters.
5. Default discovery to read-only. Any write/actuation requires explicit capability and operation-level authorization.
6. Reuse `schemas/ueil-device.schema.json` for the device descriptor.
7. Keep simulator evidence separate from physical-device verification.

## 5. Repository layout

- `ARCHITECTURE.md` — system boundaries and component responsibilities.
- `PROTOCOL.md` — binary framing and command contract.
- `IMPLEMENTATION_PLAN.md` — phases, gates and acceptance criteria.
- `device-profile.example.json` — UEIL-compatible virtual device descriptor.
- `runtime/uddf_simulator.py` — Python standard-library protocol simulator.
- `tests/test_uddf_simulator.py` — protocol and fault-path tests.

## 6. Run the prototype

Requires Python 3.10+; no third-party packages.

```bash
python projects/uddf/runtime/uddf_simulator.py ping
python projects/uddf/runtime/uddf_simulator.py info
python projects/uddf/runtime/uddf_simulator.py status
python -m unittest discover -s projects/uddf/tests -v
```

The simulator encodes and decodes the same framed messages used by its virtual endpoint. It is a protocol reference, not a physical transport implementation.

## 7. Maturity and evidence

| Capability | State |
|---|---|
| Architecture and platform boundaries | IMPLEMENTED |
| Protocol framing reference | IMPLEMENTED |
| Virtual endpoint | IMPLEMENTED |
| Unit tests | IMPLEMENTED; execution evidence pending |
| UEIL profile example | IMPLEMENTED; schema validation pending |
| Android USB Host adapter | NOT IMPLEMENTED |
| Windows HID/WinUSB/Serial adapter | NOT IMPLEMENTED |
| Physical hardware integration | BLOCKED — device/interface unspecified |
| Installer/signing/release pipeline | NOT IMPLEMENTED |

## 8. EKTA relationships

- [UEIL device integration](../../docs/UNIVERSAL_ENGINEERING_LAB/DEVICE_INTEGRATION.md)
- [UEIL device schema](../../schemas/ueil-device.schema.json)
- [Hardware engineering atlas](../../docs/HARDWARE_ENGINEERING/README.md)
- [EKTA agent operating contract](../../AGENTS.md)

## 9. External technical references

Use the exact platform and OS version when validating an adapter:
- Android USB Host: https://developer.android.com/develop/connectivity/usb/host
- Windows USB driver overview: https://learn.microsoft.com/windows-hardware/drivers/usbcon/usb-3-0-driver-stack-architecture
- WinUSB: https://learn.microsoft.com/windows-hardware/drivers/usbcon/winusb
- Windows HID: https://learn.microsoft.com/windows-hardware/drivers/hid/
- Windows driver packages: https://learn.microsoft.com/windows-hardware/drivers/install/driver-packages

References are research entry points; platform support and current requirements must be verified before release.

## 10. Current blockers

- Physical device model, controller/MCU and board revision are unknown.
- Electrical interface, voltage levels, connector pinout and protocol are unknown.
- Android versions/devices and Windows versions/architectures are not yet fixed.
- No hardware-in-loop test fixture exists.

Do not infer pinouts, voltage levels, VID/PID or protocol semantics from a product name or connector shape.
