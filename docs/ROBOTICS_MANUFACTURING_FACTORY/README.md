# Robotics & Intelligent Manufacturing Factory (RIMF)

**Domain ID:** `robotics-intelligent-manufacturing` (proposed operational domain; registry allocation pending)  
**Version:** 0.1.0  
**Status:** PROPOSED — architecture baseline and implementation scope  
**Parent:** EKTA  
**Date:** 2026-12-11

## Purpose

RIMF defines an integrated engineering environment for researching, specifying, designing, modeling, simulating, manufacturing, assembling, programming, operating and verifying robotic systems and automated production cells. It is an EKTA domain, not a separate repository, independent taxonomy, or replacement for HES, UEIL, EKTA Studio or the shared knowledge graph.

The factory is a digital engineering and workflow system. It does not imply that EKTA currently owns physical production equipment, has validated a robot design, or can safely actuate hardware.

## Product scope

- Robot classes: industrial manipulators, collaborative robots, mobile ground robots, AMRs/AGVs, aerial robots, legged systems, inspection robots, soft robots, Cartesian/SCARA/Delta systems, educational and modular robots.
- Manufacturing systems: machining, CNC, additive manufacturing, laser/waterjet processes, sheet-metal forming, casting, molding, assembly, joining, finishing, inspection, packaging and production logistics.
- Engineering disciplines: mechanical, electrical/electronic, embedded, control, software, AI/ML, materials, systems, reliability, safety, metrology, industrial engineering and operations research.
- Digital engineering: requirements, MBSE, CAD, CAE, kinematics, dynamics, multibody simulation, FEA, CFD, thermal analysis, controls, synthetic data, digital twins and virtual commissioning.
- Production engineering: process planning, BOM, routing, work instructions, tooling, fixtures, DFM/DFA/DFT, DfAM, tolerance stack-up, cost, capacity, quality and lifecycle.
- Intelligence: perception, scene understanding, localization, mapping, manipulation, motion/task planning, anomaly detection, predictive maintenance, scheduling and evidence-based engineering assistance.

## Relationship to EKTA authorities

- HES remains authoritative for electronics, PCB, firmware, instrumentation, embedded platforms and hardware verification.
- UEIL remains the physical/digital laboratory infrastructure and experiment environment.
- EKTA taxonomy, stable identifiers, source/evidence model, typed graph, UMSF, schemas and governance remain shared authorities.
- EKTA Studio and existing plugin orchestration remain the workbench and controlled planning/integration layer.
- External CAD, CAE, robotics middleware, simulators and manufacturing systems remain replaceable tools connected through adapters.
- JARYAN remains a separate execution/control-plane project unless an explicit integration decision is recorded.

## Lifecycle

`Need → Requirements → System Architecture → CAD/EDA → Analysis → Simulation → Process Planning → Fabrication → Assembly → Firmware/Software → Commissioning → Verification → Release → Maintenance → Feedback`

Iteration is expected. Failed analyses, deviations, scrap, rework and rejected hypotheses remain traceable.

## Delivery status

This 0.1.0 baseline establishes the domain architecture, knowledge coverage model, subsystem boundaries, AI engine catalog, workflow definitions, safety gates and implementation roadmap. Engine entries marked `research_only` or `proposed` are not executable integrations. Physical validation is NOT_RUN until a named test, exact revision, environment and evidence are recorded.

## Acceptance principles

1. No duplicated taxonomy, component identity, evidence store, plugin registry or graph authority.
2. Every design and result is revision-linked and provenance-bearing.
3. Simulated, predicted, manufactured, measured and verified states remain distinct.
4. Read-only discovery precedes write/execute adapters.
5. Every physical operation is capability-gated, risk-assessed and explicitly approved.
6. No proprietary assets are redistributed without rights.
7. No PASS without reproducible evidence.

## Navigation

- [System architecture](ARCHITECTURE.md)
- [Engineering knowledge atlas](KNOWLEDGE_ATLAS.md)
- [Robot and factory component catalog](COMPONENT_CATALOG.md)
- [AI processing engine architecture](AI_PROCESSING_ENGINES.md)
- [Lifecycle workflows](WORKFLOWS.md)
- [Safety and verification](SAFETY_AND_VERIFICATION.md)
- [Implementation roadmap](ROADMAP.md)
- [Engine registry](../../orchestration/robotics_engines.yml)


## Executable baseline

The first deterministic model-processing slice is `runtime/robotics_factory/robot_model.py`: a standard-library URDF subset parser and forward-kinematics evaluator for fixed, revolute, continuous and prismatic joints. It validates link-tree structure, references, axes, finite joint positions and declared limits. Its focused tests are in `tests/test_robot_model.py`. Collision detection, inverse kinematics, dynamics, mimic joints, transmissions, mesh parsing and physical robot control are outside this slice. Execution tests have not yet been run in this environment.
