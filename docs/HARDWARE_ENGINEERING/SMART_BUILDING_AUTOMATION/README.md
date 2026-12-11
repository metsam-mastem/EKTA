# Smart Home & Building Automation Engineering (SBHAE)

**Domain ID:** building-automation  
**Parent:** Hardware & Embedded Systems Engineering (HES)  
**Status:** PROPOSED — initial architecture and source-backed research baseline  
**Revision:** 0.1.0  
**Captured:** 2026-12-11

## Purpose

SBHAE covers residential and small-building automation: sensing, actuation, embedded control, wired/wireless communication, gateways, local automation, energy, HVAC, water, lighting, security, access, user interfaces, commissioning, maintenance and productization.

SBHAE is a specialization inside HES, not a separate repository, parallel electronics taxonomy or replacement for mature automation platforms. It reuses EID for component identity, HES for electronics/firmware/test workflows, EKTA taxonomy and evidence graph, and existing security and safety controls.

## Scope map

| Engineering area | Primary responsibility |
|---|---|
| Sensor systems | Environmental, occupancy, position, safety and metering inputs |
| Actuator systems | Switching, dimming, motor, valve, lock and HVAC outputs |
| Embedded control | MCU, SBC, PLC and distributed controllers |
| Connectivity | IP, low-power mesh, fieldbus and serial interfaces |
| Gateway and integration | Protocol bridging, discovery, normalization and device lifecycle |
| Automation runtime | Events, state, rules, schedules, scenes and policy |
| Building services | Lighting, climate, ventilation, water, shading and appliances |
| Energy systems | Metering, load control, PV, storage and demand management |
| Security and safety | Access, intrusion, hazard detection, isolation and fail-safe behavior |
| Human-machine interface | Wall panels, mobile/web UI, voice and accessibility |
| Operations | Commissioning, diagnostics, updates, backup, maintenance and lifecycle |
| Product engineering | BOM, PCB, enclosure, installation, support and certification planning |

## Architecture principles

1. Local-first control: essential local functions must not depend on vendor cloud or internet reachability.
2. Protocol-aware interoperability: distinguish application protocols, network transports, radio technologies, fieldbuses and message brokers.
3. Distributed control with bounded authority: local nodes perform deterministic safety-relevant functions; supervisory software coordinates but does not replace independent protective devices.
4. Read-only before actuation: discovery, inventory and telemetry precede write or execute capabilities.
5. Explicit failure states: stale telemetry, disconnected nodes, unknown state and command timeout must be represented explicitly.
6. Security by design: identity, least privilege, secure commissioning, signed updates, network segmentation and auditability are required.
7. Evidence-based maturity: a document, simulation, bench prototype, installed system and certified product are different maturity states.
8. No vendor lock-in by architecture: use adapters and canonical device capabilities; preserve native configuration and export paths.

## Documents

- [Architecture](ARCHITECTURE.md)
- [Module catalog](MODULE_CATALOG.md)
- [Protocol and interface matrix](PROTOCOL_MATRIX.md)
- [Safety and verification](SAFETY_AND_VERIFICATION.md)
- [Implementation roadmap](IMPLEMENTATION_ROADMAP.md)
- [Primary source register](SOURCE_REGISTER.md)

## Boundaries

- SBHAE does not authorize direct connection to mains voltage, gas valves, boilers, locks or life-safety systems.
- Prototype circuits must use isolated, current-limited, low-voltage supplies unless professionally designed and reviewed otherwise.
- Fire, smoke, CO, gas and intrusion detection must not be replaced by hobby-grade automation devices or uncertified substitutes.
- No product certification, regulatory compliance, cyber-security assurance or field reliability is claimed by this documentation.
- No proprietary source, specification text, firmware, datasheet or binary is redistributed.

## Initial acceptance criteria

- The domain is registered in EKTA taxonomy and mapped to an existing engineering territory.
- Every device class has an explicit interface, power, environmental and failure model.
- Protocol mappings identify the layer and role of each technology.
- Safety-critical functions have independent protective paths and explicit stop conditions.
- Device records reuse canonical component identities and evidence references.
- Any future controller prototype has a reproducible BOM, wiring plan, firmware revision, test plan and evidence bundle.
- No physical actuation is enabled without an approved risk assessment and operation-specific authorization.
