# SBHAE — Safety, Security and Verification Requirements

**Status:** PROPOSED | **Revision:** 0.1.0 | **Date:** 2026-12-11

## 1. Hazard classes

| Hazard | Examples | Required engineering response |
|---|---|---|
| Electric shock / fire | Mains switching, undersized wiring, poor isolation | Qualified design, enclosure, overcurrent protection, insulation and installation review |
| Thermal | Heaters, boilers, motors, power supplies | Independent thermal cut-outs, rated components and fault analysis |
| Gas / combustion | Gas valves, CO, combustible gas | Certified detection and control equipment; no hobby-board substitution |
| Fire / smoke | Smoke and heat detection, alarm signaling | Certified life-safety system remains primary |
| Water damage | Leak, pump failure, stuck valve | Leak detection, manual shutoff, position/flow feedback and timeout |
| Mechanical | Blinds, gates, doors, motors | Obstruction sensing, force/torque limits, emergency stop and manual override |
| Access / egress | Locks, strikes and doors | Mechanical egress and emergency access must remain available |
| Cybersecurity | Unauthorized command, weak credentials, exposed broker | Unique identity, least privilege, segmentation, secure update and audit |
| Privacy | Occupancy, camera, microphone, access logs | Data minimization, local processing, retention limits and explicit access control |

## 2. Electrical design gates

- Begin with isolated, current-limited extra-low-voltage prototypes.
- Treat relay coil ratings, contact ratings, inrush, load type, creepage, clearance, thermal rise and enclosure rating as separate checks.
- Do not infer mains safety from a relay-board marketing label or PCB appearance.
- Use certified protective devices and qualified installation for fixed building wiring.
- Verify protective earth, residual-current protection, overcurrent protection and surge protection according to the actual installation and jurisdiction.
- Document isolation barriers and measurement category before connecting instruments.
- Keep low-voltage logic and mains wiring physically segregated.
- A software-off command is not an electrical isolation device.

## 3. Safety state and command contract

Every actuator command should include target identity, requested state, authorization context, preconditions, expiry/deadline and correlation ID. The device response must distinguish rejected, accepted, executing, completed, failed and unknown.

Every actuator class must define:
- De-energized or fallback state and whether it is actually safe.
- Maximum continuous activation and timeout.
- Interlock and limit-switch requirements.
- Manual override and local isolation method.
- Behavior during reboot, watchdog reset, network loss and brownout.
- Independent feedback proving the physical outcome.
- Recovery and inspection procedure after a fault.

Do not assume OFF is universally safe: a pump, ventilation fan, heating circuit, medical support device or security lock may require a different hazard-specific state.

## 4. Cybersecurity baseline

- Unique per-device identity; no shared default passwords.
- Authenticated commissioning and explicit ownership transfer.
- TLS or equivalent protected transport where supported.
- Broker/API authorization by device and topic/resource.
- Network segmentation between IoT, user, guest and infrastructure zones.
- No direct public exposure of MQTT, Modbus, BACnet, device web UIs or debug ports.
- Signed firmware and authenticated update channels where available.
- Secure boot, protected key storage and rollback strategy where hardware supports them.
- Audit configuration changes and actuator commands.
- Rate-limit command paths and defend against replay, stale commands and duplicate delivery.
- Keep secrets out of Git, logs and model prompts.
- Define vulnerability intake, patch windows, end-of-life and recovery procedures.

## 5. Verification strategy

| Stage | Verification | Evidence |
|---|---|---|
| Requirements | Requirement review and hazard analysis | Requirement-to-hazard traceability |
| Component selection | Datasheet and certification review | Exact part number, revision and source |
| Schematic/PCB | ERC/DRC, isolation and thermal review | Native project revision and reports |
| Firmware | Unit tests, static checks and watchdog/fault tests | Build manifest, logs and test output |
| Protocol | Conformance/interoperability tests | Device/controller/version matrix |
| Simulation | Model-based functional and fault simulation | Inputs, models, assumptions and results |
| Bench | Current-limited low-voltage tests | Instrument, calibration, setup and measurements |
| Installation | Qualified inspection and commissioning | As-built record, checklist and sign-off |
| Operations | Backup/restore, update rollback and fault injection | Recovery drill and incident evidence |

Simulation, bench verification, field validation and certification are separate claims. A passed unit test cannot establish electrical safety or regulatory compliance.

## 6. Mandatory stop conditions

Stop testing and isolate the system if there is unexpected heating, smell, smoke, arcing, exposed hazardous voltage, battery swelling, uncontrolled motion, repeated protection trips, water ingress, loss of protective earth, unknown wiring, or contradictory sensor/actuator feedback.

For hazardous systems, do not continue from a chat-generated wiring guess. Obtain exact device documentation and qualified review.
