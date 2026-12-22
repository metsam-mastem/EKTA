# UEIL Device and Adapter Integration

## Purpose

Normalize discovery and controlled use of instruments, sensors, embedded boards, robots and fabrication machines without pretending all devices share one protocol.

## Adapter responsibilities

An adapter identifies its version and supported model/firmware matrix; discovers only explicitly allowed interfaces; exposes typed capabilities; validates arguments, units, ranges and preconditions; applies timeouts, rate limits, cancellation and resource limits; emits structured errors and health status; records operation IDs, timestamps, device identity and evidence; and never silently broadens permissions or substitutes an unknown device.

## Interface families

| Interface | Typical use | Required controls |
|---|---|---|
| USB / USB CDC | Instrument, MCU, programmer | VID/PID, serial identity, permission and device lock |
| UART / RS-232 / RS-485 | Embedded and instruments | Port ownership, framing, isolation and timeout |
| SCPI | Electronic instruments | Command allowlist, range validation and output interlock |
| VISA | Test and measurement | Runtime compatibility and resource allowlist |
| I2C / SPI | Board sensors | Bus ownership and voltage compatibility |
| GPIO / PWM | Edge control | Pin map, direction, current limits and hardware interlock |
| CAN / CAN-FD | Automotive/industrial | Bus segmentation, bitrate and message allowlist |
| Ethernet / Modbus TCP | Industrial devices | Network ACL, function allowlist and safety review |
| MQTT | Telemetry and bounded commands | TLS, broker ACL, namespace and replay protection |
| ROS 2 / DDS | Robotics and sensors | Domain isolation and topic/service allowlist |
| Vendor SDK/API | Proprietary devices | License, version and supported OS |

These are protocol families, not verified support for any specific device.

## Device identity and lifecycle

A device record distinguishes physical identity (manufacturer, model, revision, serial), logical alias/location, adapter identity/version, firmware/configuration revision, calibration and maintenance state, capabilities/restrictions, connection history and evidence.

Lifecycle: REGISTERED → DISCOVERED → IDENTIFIED → COMPATIBILITY_CHECKED → READY. Exception states: UNKNOWN, UNSUPPORTED, CALIBRATION_EXPIRED, FAULTED, DISCONNECTED and QUARANTINED.

## Safety and measurement

Discovery defaults to read-only. Write or actuation requires explicit operation-level permission. Hazardous outputs require independent physical controls such as emergency stop, enable key, guard/door interlock, limits and watchdog as applicable. Host, network, agent or runtime failure must lead to a documented local safe state.

Measurement records include instrument model/serial, calibration certificate and due date, range, resolution, sample rate, probe/fixture, connection diagram, environmental conditions, operator, procedure revision, uncertainty where known, raw data hash and transformations. Unknown calibration cannot be labeled calibrated.

## Adapter test strategy

Schema and manifest validation; unit tests for parsing/ranges/state machine; protocol tests with mocks/simulators; hardware-in-loop tests on a non-hazardous bench; fault injection for disconnect, timeout, malformed response and over-range; and independent documented safety tests.
