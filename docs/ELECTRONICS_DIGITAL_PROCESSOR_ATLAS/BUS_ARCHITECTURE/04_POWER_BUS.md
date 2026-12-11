# 04 — Power bus and power-distribution network engineering

## 1. Definition and boundary

A power bus is an electrical path distributing energy from a source or conversion stage to one or more loads. The complete power-distribution network (PDN) includes source, protection, connectors, cables, copper planes/traces, regulators, filters, decoupling, return conductors and monitoring.

Power distribution is not a data-transfer bus. It may coexist with data signaling in one connector or cable, but each path has separate electrical, protocol, thermal and safety requirements.

## 2. Power architecture

Document input source and operating envelope; power entry, connector and polarity; protection (fuse/current limit, reverse-polarity/reverse-current blocking, OVP, UVLO, OCP, SCP, surge and ESD as applicable); conversion stages and regulator topology; named rails and voltage tolerances; steady-state, peak, inrush and transient current; sequencing, enable dependencies and reset thresholds; return path, ground domains and isolation; decoupling, filtering and stability; thermal path and derating; telemetry, fault latching, retry and recovery.

## 3. Rail and load model

Use explicit rail identifiers such as VIN, VBUS, 5V_SYS, 3V3_SYS, 1V8_IO or VCORE only when they match the actual design. Names are not electrical specifications. Each rail record must state voltage range, current budget, source, loads, tolerance, ripple/noise limit, sequence, protection and measurement point.

## 4. First-order calculations

For a resistive path, voltage drop = current × resistance; conductor dissipation = current squared × resistance. Estimates require actual loop resistance at operating temperature, including connector and return path. Copper resistance rises with temperature.

For a load transient, first-order capacitor droop is approximately current step × time interval / capacitance, before ESR/ESL, regulator response and distributed impedance are considered. This is sizing intuition, not PDN sign-off.

For DC steady-state, power = voltage × current. For time-varying or AC systems, use appropriate RMS, real/reactive/apparent power and power-factor definitions.

## 5. Signal/power coexistence

For mixed connectors and cables, define power pins, return pins, signal pins, shield/chassis, sequencing, hot-plug behavior, current rating, cable loss, negotiated power contract and fault isolation independently. A protocol's data capability does not guarantee a particular power capability.

## 6. Safety and design constraints

Verify exact component ratings, derating curves, thermal conditions and manufacturer guidance. Review creepage, clearance, isolation, touch safety, fusing and protective-earth requirements for the applicable voltage/category. Treat batteries, mains, high-energy capacitors and high-current sources as hazardous energy sources. Do not energize an unknown board or connector based on visual similarity or assumed pinout. Do not bypass protection, interlocks or current limits.

Applicable standards depend on product class, jurisdiction, voltage, environment and use. The source register is a discovery index, not a compliance determination.

## 7. Verification

Verify rail tolerance, startup/shutdown sequence, ramp rate, inrush, steady and peak current, ripple/noise, transient response, load regulation, line regulation, reverse current, fault response, thermal rise and recovery. Record probe method, bandwidth limit, grounding, load profile, instrument calibration, ambient temperature and exact hardware revision.

Simulation, spreadsheet calculation and bench measurement are distinct evidence classes. None alone proves regulatory compliance.
