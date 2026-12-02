# Electrical Test Planning and Safety Procedure

**ID:** EKTA-EID-SOP-0004 · **Revision:** 0.1.0 · **Status:** PROPOSED — qualified review required

## Scope
This is a planning/recording framework, not a substitute for equipment manuals, applicable safety standards, training or risk assessment. Unknown devices must not be energized merely to discover what they are.

## Pre-test gate
Confirm bounded device-class hypothesis; known terminal numbering/polarity; bounded voltage/current/energy; safe isolation from hazardous board energy; verified discharge of energy storage; appropriately rated instruments/leads/probes/fixtures; ESD controls; documented stop limits and responsible operator. If a critical condition is unknown, mark BLOCKED.

## Test categories
**Non-powered inspection:** visual, continuity, resistance, diode mode, capacitance and mechanical inspection. In-circuit paths can mislead and simple tests rarely prove device technology.

**Low-energy tests:** use a current-limited fixture designed for the suspected class. Record test circuit, polarity, current limit, voltage and dwell. Do not improvise gate drive or high-voltage tests from guessed pinout.

**Datasheet-characteristic tests:** only after exact device/package verification. Respect absolute maximum ratings, SOA, pulse duration, thermal limits, gate limits, avalanche limits and fixture parasitics.

**In-circuit diagnostics:** record parallel paths and mark results IN_CIRCUIT. Do not treat them as intrinsic values without isolation.

**High-voltage/mains/power tests:** qualified personnel, documented risk assessment, rated/guarded equipment, isolation where applicable, controlled energy, interlocks, safe discharge and verified absence of hazardous voltage before contact. No casual live-mains probing.

## Test report
Case/sample; objective/hypothesis; procedure revision; operator role; instrument make/model/serial; calibration status; fixture/wiring; environment; temperature; stimulus/limits; measurements/units/uncertainty; waveform/log/photo; deviations; result; safety review and discharge verification.

## References
Consult IEC 61340-5-1:2024 for ESD control-program requirements and IEC 61010-1:2010+AMD1:2016 for safety requirements applicable to measurement, control and laboratory equipment. Verify exact edition, applicability and national adoption before claiming compliance.

## Stop conditions
Unexpected heating, smell, smoke, arcing, unstable readings, unexpected current, insulation breakdown, unknown stored energy, damaged leads or readings outside planned limits. De-energize by approved procedure and verify safe state.

## Interpretation
A passing simple test does not prove full datasheet compliance. A failed in-circuit test does not prove the component itself is defective.