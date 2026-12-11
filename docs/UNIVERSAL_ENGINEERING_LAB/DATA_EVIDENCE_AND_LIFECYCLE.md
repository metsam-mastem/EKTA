# UEIL Data, Evidence and Engineering Lifecycle

## Project record

A project binds requirements, architecture, design files, component selections, toolchains, simulation runs, build outputs, device configurations, procedures, measurements, deviations, reviews and release packages.

## Artifact classes

Source: code, CAD/EDA, scripts, notebooks and configuration.  
Model: CAD, simulation, mesh, material and component models.  
Build: binaries, firmware, packages, toolpaths and manufacturing files.  
Runtime: logs, telemetry, traces and device snapshots.  
Measurement: raw samples, instrument settings, calibration and environment.  
Review: design reviews, hazard analyses, test reports and approvals.  
Release: BOM, assembly, operation, maintenance and user documentation.

## Provenance envelope

Record artifact ID and media type; digest and size; project and revision; source inputs and digests; producing tool, version, adapter and environment; parameters and execution manifest; actor, time and target node/device; license and data classification; validation status and reviewer; storage location and retention policy.

## End-to-end lifecycle

1. Need statement and stakeholder context.
2. Requirements with measurable acceptance criteria.
3. System decomposition and interface definition.
4. Risk, safety, privacy and regulatory screening.
5. Concept selection and ADR.
6. Design and component/source review.
7. Simulation and model verification.
8. Prototype and fabrication preparation.
9. Controlled build, assembly and configuration.
10. Integration and physical testing.
11. Verification against requirements; validation for intended use.
12. Deviation correction and retest.
13. Release, maintenance and lifecycle monitoring.
14. Lessons learned and canonical knowledge promotion.

## Verification semantics

Verification is objective evidence that specified requirements are met. Validation is evidence that the system meets intended use and stakeholder need. Calibration relates measurement to reference standards with uncertainty and traceability. Simulation verification checks numerical/model implementation. Model validation compares with relevant physical/empirical observations. Physical test is a result under documented setup, instrument and environment. Do not conflate these terms.

## Test record

Include test ID, procedure revision, requirement links, setup diagram, device/instrument identity, calibration, software/firmware revision, environment, input conditions, raw and processed results, uncertainty, acceptance limits, PASS/FAIL/NOT RUN/BLOCKED, deviations, operator and reviewer.

## TEIR loop

Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate. PASS requires exact acceptance criteria and evidence. Missing evidence is NOT RUN or BLOCKED, never assumed success.
