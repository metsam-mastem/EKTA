# 11 — Laboratory testing and hardware reverse-engineering

**Status:** engineering framework; all practical procedures require equipment-specific risk assessment.

## 1. Investigation boundary

The atlas supports safe identification and characterization. It is not a substitute for electrical safety training, manufacturer limits, calibrated instruments or specialist procedures for mains, high voltage, automotive safety, medical, RF power or battery systems.

## 2. Equipment classes

- Visual: microscope, macro camera, calipers, lighting and ESD-safe work surface.
- Passive electrical: rated DMM, LCR meter, component tester (limitations documented).
- Power: current-limited bench supply, electronic load, power analyzer, isolation equipment as appropriate.
- Timing: oscilloscope, differential probes, logic analyzer, frequency counter and protocol decoders.
- Programming/debug: voltage-compatible programmers, JTAG/SWD adapters, boundary-scan tools and vendor tools.
- Thermal: thermocouples, thermal camera and controlled airflow/ambient measurement.
- Board work: schematic capture, microscope, hot-air/rework station, preheater and fume extraction.

Record model, serial/inventory ID, calibration status, probe type, bandwidth, input impedance, voltage rating and test configuration.

## 3. Non-destructive first

Start with visual inspection and source research. Then perform only safe, unpowered measurements on known-safe circuits. In-circuit resistance and diode readings can be distorted by parallel paths, ESD structures, capacitors and other devices.

## 4. Power-up review

Before energizing:
- Identify input rails and polarity.
- Verify source current limit and voltage against a confirmed design specification.
- Check stored energy and discharge.
- Assess isolation and grounding.
- Confirm probe ratings and common-mode limits.
- Identify possible back-power paths through IO/programmer interfaces.
- Define stop thresholds for current, temperature, smell, noise and unexpected behavior.
- Keep a written wiring and measurement plan.

Never use a bench supply to "discover" an unknown chip's supply voltage by increasing voltage until it responds.

## 5. Signal observation

Clock/reset/boot and communication activity may be observed only after voltage levels and ground reference are established. Select probe bandwidth and loading appropriate to signal rise time and bus. Logic analyzer input thresholds and maximum voltage must be verified; protocol decode does not establish electrical compliance.

## 6. Firmware and debug access

Use exact device documentation and correct voltage/reference levels. Before writing:
- Back up readable firmware and configuration where legally authorized.
- Understand readout protection, secure boot, lifecycle and irreversible fuses.
- Confirm flash geometry, erase granularity, boot configuration and recovery path.
- Verify programmer support for exact device and silicon revision.
- Never attempt security bypass or unauthorized access.

## 7. Reverse engineering

Document board layers, net names, component reference designators, trace destinations, connector pinouts and observed behavior. Distinguish:
- Directly observed fact.
- Measurement result.
- Inference from topology.
- Hypothesis.
- External documentation claim.

Use confidence and source provenance. Do not label an inferred net as a confirmed signal without measurement or schematic evidence.

## 8. Failure analysis

Record symptoms, reproduction conditions, environmental conditions, visual defects, electrical readings, thermal behavior, suspected mechanisms, alternatives and evidence. Failure modes may include EOS/ESD, overvoltage, latch-up, thermal overstress, corrosion, fatigue, electromigration, bond-wire damage, package delamination and firmware/configuration faults.

## 9. Test report

A reproducible report includes unit/board identity, revision, setup diagram, instruments, calibration, probes, environmental conditions, procedure revision, raw observations, derived calculations, uncertainty, deviations, photos and conclusion.

## 10. Stop conditions

Stop if identity, pinout, energy source, grounding, isolation, voltage rating or safe discharge cannot be established. Escalate to a qualified specialist for hazardous or regulated systems.
