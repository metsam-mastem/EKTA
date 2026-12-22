# SBHAE — Implementation Roadmap

**Status:** PROPOSED | **Revision:** 0.1.0 | **Date:** 2026-12-11

## Phase 0 — Domain baseline and evidence

Deliverables: taxonomy entry, HES navigation, module catalog, architecture, protocol matrix, safety requirements, source register and crosswalk to EID/HES/taxonomy/schemas/evidence.

Exit criteria: taxonomy and navigation validate; no duplicate component identity or graph authority; unsupported implementation claims remain NOT_RUN.

## Phase 1 — Read-only local inventory

Target: local controller-host inventory, protocol adapter capability declarations, device discovery, metadata import, telemetry ingestion into a local test store, device health, timestamp quality and source provenance.

Constraints: no actuator writes, no physical installation changes, no vendor-cloud dependency for core discovery where local interfaces exist.

Exit criteria: device identity and provenance recorded; stale/disconnected/unknown states represented; adapter permissions deny undeclared operations.

## Phase 2 — Low-voltage sensor/actuator demonstrator

Candidate: one MCU node, temperature/humidity sensor, low-voltage LED or resistive indicator output, one local gateway and local dashboard, event log, watchdog, safe boot state and telemetry freshness.

Exclusions: no mains relay, gas valve, door lock, boiler, pump or life-safety device; no unattended OTA update or firmware flashing in the first demonstrator.

Exit criteria: reproducible BOM and wiring; firmware source and build manifest; unit/integration/fault-injection tests; measured supply current, sensor accuracy check and response latency; all conditions and deviations recorded.

## Phase 3 — Multi-protocol integration

Select protocols only after actual hardware and compatibility matrix are known. Prioritize one IP-based path and one low-power radio path; add KNX/Modbus/BACnet only when a real target device and documented interface justify them.

Exit criteria: protocol/version/device matrix; pairing and recovery procedures; network segmentation and authentication tests; offline operation and gateway restart tests.

## Phase 4 — Energy and building-service controls

Add energy metering, lighting, HVAC, shading and water only with exact device ratings, independent interlocks and hazard analysis. Fixed wiring and building plant interfaces require qualified installation.

Exit criteria: load and thermal analysis; fail-safe and manual override tests; physical feedback for critical state changes; installation and maintenance procedures.

## Phase 5 — Productization

Deliverables: modular PCB and enclosure variants, manufacturing BOM and sourcing alternates, lifecycle status, EMC/EMI/radio/electrical safety/environmental test plans, installation and commissioning manuals, certification gap assessment, cost model, warranty assumptions and field-service process.

No certification or market-readiness claim is made until applicable conformity assessment is completed.

## Initial product hypothesis

A practical first product candidate is a local multi-protocol monitoring and automation gateway with Ethernet backbone, replaceable radio interface selected after compatibility review, isolated RS-485 for documented Modbus equipment, low-voltage sensor/actuator expansion, local event/rule engine and web UI, MQTT integration with strict ACLs, offline operation and exportable configuration.

This is a product hypothesis, not an approved BOM or validated market opportunity. Compare it against simpler ESP32 sensor nodes and off-the-shelf gateways before committing to custom PCB tooling.

## TEIR acceptance loop

For every phase: Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate. Record PASS, FAIL, NOT RUN or BLOCKED with exact commit, environment, command, output and evidence reference.
