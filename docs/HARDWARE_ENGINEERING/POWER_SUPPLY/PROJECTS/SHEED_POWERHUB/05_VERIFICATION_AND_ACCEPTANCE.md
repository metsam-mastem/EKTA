# 05 — Verification and Acceptance Plan

**Current physical verification state:** NOT RUN — no hardware has been assembled.

## 1. Verification strategy

Use the sequence **Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate (TEIR)**. Every result applies only to the exact design and hardware revision tested. Preserve raw evidence, setup details, instrument identity and reviewer.

## 2. Design verification matrix

| Test ID | Requirement / objective | Method (high level) | Acceptance evidence | Current state |
|---|---|---|---|---|
| PH-TST-001 | 24 V rail accuracy | Measure unloaded and loaded output using suitable calibrated instrument | Recorded voltage within selected device/load limits | NOT RUN |
| PH-TST-002 | 12 V / 5 V regulation | Measure each converter across approved load range | Output within downstream device limits | NOT RUN |
| PH-TST-003 | Branch overload behavior | Controlled test by competent reviewer using current-limited setup | Protective behavior documented; no conductor/connector overstress | NOT RUN |
| PH-TST-004 | DC short-circuit protection | Controlled fault test in suitable protected fixture | Branch clears safely within device and conductor limits | NOT RUN |
| PH-TST-005 | DC voltage drop | Measure source and load-end voltage at defined current | Drop within approved load tolerance and design target | NOT RUN |
| PH-TST-006 | Thermal behavior | Temperature logging at declared ambient and worst-case duty | All parts remain within derated manufacturer limits | NOT RUN |
| PH-TST-007 | AC protection coordination | Professional inspection and tests | Signed test/commissioning report for exact installation | BLOCKED |
| PH-TST-008 | PE continuity and earthing | Qualified electrician using appropriate tester | Recorded results meet applicable requirements | BLOCKED |
| PH-TST-009 | UPS runtime | Test named critical-load group at measured watts | Runtime meets requirement at stated battery condition | NOT RUN |
| PH-TST-010 | Zone independence | Verify actual upstream circuit identity and protective isolation | Circuit schedule and professional verification | BLOCKED |
| PH-TST-011 | Emergency isolation | Validate approved manual isolation and restart behavior | Reviewed procedure and witnessed test | BLOCKED |
| PH-TST-012 | Energy metering | Compare meter readings against reference instrument | Error within declared meter specification | NOT RUN |
| PH-TST-013 | Audio noise compatibility | Measure noise under defined operating modes | No unacceptable noise relative to agreed baseline | NOT RUN |
| PH-TST-014 | Documentation traceability | Check all installed items against BOM, labels and as-built records | 100% traceability for installed critical parts | NOT RUN |

## 3. Test record minimum fields

- Test ID, project ID, hardware revision and date.
- Requirement and acceptance criterion.
- Test procedure revision and safety review.
- Exact equipment under test, manufacturer/model/serial or local asset ID.
- Instrument manufacturer/model, calibration status, probe and fixture.
- Environment and ambient temperature.
- Connection diagram and measurement points.
- Raw data and file hashes.
- Result: PASS / FAIL / NOT RUN / BLOCKED.
- Deviation, corrective action and retest reference.
- Operator and independent reviewer where required.

## 4. Acceptance gates

### G0 — Requirements complete
AC and DC load schedules, site topology, operating modes and UPS requirements are verified.

### G1 — Design review
Functional architecture, protection concept, conductor/connector schedules, thermal design, segregation and risk assessment are reviewed. Mains-side design is approved by a qualified electrician.

### G2 — Procurement readiness
Exact part numbers, current datasheets, availability, ratings, certifications, warranties and cost are confirmed.

### G3 — Assembly inspection
As-built wiring and labels match approved drawings; no unreviewed substitutions; mechanical, segregation and torque inspections are recorded.

### G4 — Electrical commissioning
Qualified professional completes applicable protective-device, PE, insulation, polarity and functional tests. No software-only assertion can satisfy this gate.

### G5 — DC functional verification
DC regulation, overload/fault behavior, voltage drop, thermal behavior, metering and audio compatibility are verified for the exact revision.

### G6 — Operational acceptance
Zone behavior, UPS runtime, emergency isolation, documentation, maintenance plan and user handover are complete.

No gate is currently passed. G0 is OPEN; G1–G6 are NOT RUN or BLOCKED pending prerequisite evidence.

## 5. Release rule

Do not label the system READY, SAFE, COMPLIANT or PRODUCTION-READY until the applicable acceptance gates are supported by evidence and signed professional records.