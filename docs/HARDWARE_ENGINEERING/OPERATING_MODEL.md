# HES Operating Model — Roles, Work Products and Control Flow

**Version:** 0.1.0  
**Status:** PROPOSED / reviewable baseline  
**Scope:** EKTA HES  
**Authority:** `AGENTS.md`, HES Charter, HES Architecture, Agent Ecosystem and Plugin Orchestration

## 1. Purpose

Define the operational model that turns HES knowledge into controlled engineering work. This document adds role and workflow contracts; it does not claim that a hardware execution runtime or autonomous agent is deployed.

## 2. Functional roles

| Role | Primary responsibility | Required output | Prohibited self-authorization |
|---|---|---|---|
| Senior Hardware Architect | System decomposition, architecture decisions, constraints and trade studies | Architecture package, interface map, risk register, decision record | Approving own safety-critical design or physical release |
| Hardware Engineering Agent | Research, analysis, design proposals and task routing | Evidence-linked task result and proposed artifacts | Granting permissions or claiming physical verification |
| Hardware Worker | Execute one bounded, authorized job through an approved adapter | Run manifest, logs, artifacts, hashes and status | Expanding scope, changing grants, energizing/flashing without approval |
| Domain Specialist | Perform bounded analysis in power, analog, digital, PCB, firmware, RF, FPGA or mechanical-electrical interface | Specialist report and reviewed outputs | Overriding system-level constraints |
| Independent Reviewer | Challenge assumptions, inspect interfaces and review safety/evidence | Findings, severity, disposition and review record | Editing and approving the same change |
| Verification Engineer | Map requirements to tests and assess results | Test plan, test report, deviations and evidence | Converting simulation into physical PASS |

## 3. Work item state model

`INTAKE → TRIAGE → REQUIREMENTS → ARCHITECTURE → DESIGN → ANALYSIS → REVIEW → AUTHORIZATION → EXECUTION → VERIFICATION → RELEASE_REVIEW → HANDOFF`

A work item may return to any earlier state when evidence contradicts an assumption. Terminal outcomes are `PASS`, `FAIL`, `NOT RUN`, `BLOCKED`, or `CANCELLED`. A status is attached to a specific artifact revision and test environment.

## 4. Standard work package

Every non-trivial task contains:
- Unique task identifier allocated by the existing EKTA task/ID policy.
- Problem statement, intended outcome and exclusions.
- Requirements with measurable acceptance criteria.
- Hardware/software context, revision and operating conditions.
- Constraints: voltage/current/power, thermal, mechanical, timing, EMC/EMI, cost, availability and licensing as applicable.
- Assumptions, unknowns and confidence.
- Source and claim references.
- Hazards, risk controls and required approvals.
- Planned methods, tools, inputs and outputs.
- Verification method and evidence location.
- Owner, reviewer, dependencies and handoff conditions.

## 5. Worker execution contract

Workers accept only a typed job envelope and a separately issued permission grant. They must validate the envelope, check adapter capability and version, verify workspace bounds, create a run manifest, execute the smallest permitted action, capture stdout/stderr and tool exit status, hash outputs, and return a structured result. The worker must stop on scope drift, missing approval, unsafe preconditions, stale inputs, unexpected device identity or failed integrity checks.

## 6. Design maturity and evidence

| Maturity | Meaning | Evidence minimum |
|---|---|---|
| CONCEPT | Problem framing or candidate approach | Assumptions and rationale |
| PRELIMINARY | Architecture and feasibility considered | Requirements mapping and trade study |
| DESIGNED | Detailed design artifacts exist | Revisioned schematic/layout/BOM/interface package |
| ANALYZED | Analytical checks performed | Equations, inputs, margins and tool versions |
| SIMULATED | Model executed | Model provenance, configuration and raw results |
| BUILT | Physical or virtual assembly produced | Build record, BOM substitutions and revision |
| TESTED | Defined tests executed | Procedure, calibrated setup where relevant, raw data |
| VERIFIED | Requirements met within stated conditions | Traceability matrix and independent evidence review |
| RELEASED | Controlled release approved | Signed review and configuration baseline |

No stage implies the next stage. A simulated design is not a built design; a built design is not verified.

## 7. Engineering review gates

- **G0 Intake:** scope, intended use and prohibited use understood.
- **G1 Requirements:** measurable, testable and traceable requirements.
- **G2 Architecture:** interfaces, operating envelope, failure behavior and trade-offs reviewed.
- **G3 Detailed design:** component ratings, derating, tolerances, layout and manufacturability reviewed.
- **G4 Analysis:** calculations and simulation assumptions independently checked.
- **G5 Build readiness:** BOM availability, substitutions, fabrication data and assembly controls reviewed.
- **G6 Test readiness:** safe procedure, instrumentation, calibration, limits and stop conditions approved.
- **G7 Verification:** results meet acceptance criteria; deviations dispositioned.
- **G8 Release:** configuration, documentation, compliance and residual risks approved.

## 8. Safety and authorization

Default is read-only and plan-only. Writing project files, launching resource-intensive tools, network access, firmware flashing, programmer access, GPIO actuation, energizing circuits, thermal testing, mains/high-voltage work, RF transmission, destructive testing and release publication require explicit grants and task-specific approval. A grant must be scoped by action, target, time, resource and operator. Emergency stop and de-energization procedures precede experimentation.

This operating model is not a substitute for applicable electrical codes, laboratory procedures, competent supervision, product safety engineering or regulatory compliance.

## 9. Required handoff

The handoff records: task ID; exact repository commit and design revision; status; changed paths; source references; tool/adapter versions; commands and parameters; environment; artifacts and SHA-256; tests and raw evidence; deviations; approvals; remaining unknowns; and next bounded action.

## 10. Acceptance

- Every task has measurable acceptance criteria.
- Every execution is tied to an exact input revision and permission grant.
- No worker can self-authorize.
- Physical actions are disabled unless an independent authorization path is present.
- Every claim of PASS has inspectable evidence.
- Unknown and unexecuted states remain explicit.
