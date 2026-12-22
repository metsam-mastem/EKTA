# SBHAE — System Architecture

**Status:** PROPOSED | **Revision:** 0.1.0 | **Date:** 2026-12-11

## 1. Logical architecture

    User Interfaces
      Web / Mobile / Wall HMI / Voice / Service Console
                             |
                      API / Identity
                             |
                 Automation Supervisor
           Rules / Events / Schedules / Scenes
                             |
                 Device & State Registry
           Identity / Capabilities / Health / Metadata
                             |
                  Integration Gateway
       Matter | Zigbee | KNX | Modbus | BACnet | MQTT
             |       |      |       |        |
             +-------+------+-------+--------+
                             |
                    Local Control Network
                             |
              Distributed Controllers / Edge Nodes
              MCU | PLC | SBC | Dedicated Safety Logic
                             |
              +--------------+---------------+
              |              |               |
           Sensors        Actuators       Metering
              |              |               |
              +--------- Physical Systems ---+
           Lighting / HVAC / Water / Shading / Access

This is a target logical architecture, not a deployed system. Not every protocol or controller is required in one installation.

## 2. Control planes

| Plane | Responsibilities | Failure boundary |
|---|---|---|
| Device | Sensors, relays, motors, valves, meters and local controllers | Must expose power, state, limits and safe default |
| Network | Wired/wireless transport, routing, addressing and segmentation | Network loss must not silently imply successful actuation |
| Integration | Protocol drivers, bridges, discovery and data normalization | Adapter failure is isolated from local protective logic |
| Automation | Rules, schedules, scenes, state machines and policy | Commands are bounded, logged and idempotent where possible |
| Application | User controls, dashboards, notifications and administration | UI failure must not disable independent protection |
| Evidence | Event history, configuration revision, test results and audit | Data freshness and provenance are explicit |

## 3. Controller partitioning

### MCU nodes
Use for sensor sampling, deterministic local logic, low-power endpoints and bounded actuator control. Typical interfaces include GPIO, ADC, PWM, I²C, SPI, UART, CAN and radio modules. MCU nodes require watchdog behavior, brownout handling, safe boot state and bounded command parsing.

### SBC / edge host
Use for local orchestration, protocol services, history, dashboards, voice/vision inference and integrations. It is not the only safety mechanism for hazardous equipment. Storage health, backup, update rollback and host recovery are required.

### PLC / building controller
Use where deterministic industrial control, maintainability, certified installation practice or established building-management interfaces justify it. Selection depends on environment, I/O, lifecycle, serviceability and applicable standards.

### Dedicated protection
Overcurrent protection, thermal cut-outs, residual-current protection, pressure relief, fire detection and other protective mechanisms must remain independent where required by hazard analysis. General-purpose software automation is not a substitute.

## 4. Canonical device model

Every integrated device should expose or be mapped to:

- Stable EKTA device class and source-backed manufacturer/model identity.
- Device instance identifier scoped to the installation; no personal identifiers in canonical records.
- Capability set such as temperature.measure, switch.command or cover.position.
- Interface and protocol stack, including bridge/gateway path.
- Electrical supply, isolation class, voltage/current limits and power state.
- Physical location reference at room/zone granularity where privacy permits.
- Telemetry schema, units, sampling/heartbeat interval and timestamp quality.
- Command schema, authorization, timeout, acknowledgement and idempotency behavior.
- Health state, firmware version, configuration revision and update channel.
- Failure mode, safe state, recovery path and maintenance requirements.
- Evidence links: datasheet, certification, configuration, test and provenance.

Unknown fields remain unknown; they must not be filled from product-family assumptions.

## 5. Event and command semantics

Separate observation from command:

- Telemetry event: observed value with timestamp, unit, source and quality.
- State estimate: derived state with algorithm/version and confidence.
- Command request: authorized intent, target, preconditions, deadline and correlation ID.
- Command acknowledgement: accepted/rejected/started/completed/failed state.
- Physical confirmation: independently observed evidence that the requested effect occurred.

A successful API response is not proof of physical actuation. Timeouts and lost acknowledgements produce UNKNOWN until reconciled by observation.

## 6. Local-first and cloud boundary

- Core automation, local user control and protective behavior should remain available on the LAN.
- Cloud services are optional for remote access, push notifications, backup replication or external analytics.
- Cloud connectivity loss must be modeled as degraded mode, not total system failure.
- Remote access requires authenticated, encrypted access; do not expose device control ports directly to the public internet.
- Configuration export, backup restore and local recovery must be tested before relying on cloud services.

## 7. Data and observability

Record device availability, telemetry freshness, command outcomes, automation execution, configuration changes, firmware updates, clock synchronization and gateway health. Apply retention and access controls to occupancy, camera, audio, access and presence data. Do not retain raw audio/video by default when derived event data is sufficient.

## 8. Integration with HES and EKTA

- EID remains the canonical component identification authority.
- HES remains the owner of PCB, firmware, embedded device, measurement and hardware verification workflows.
- EKTA taxonomy, source registry, evidence model, graph and stable IDs remain authoritative.
- SBHAE-specific records may add building-device attributes but must reference existing component and source identities.
- External automation platforms are replaceable integration targets, not canonical knowledge stores.
