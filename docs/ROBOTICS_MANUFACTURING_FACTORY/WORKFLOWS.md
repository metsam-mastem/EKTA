# RIMF Engineering Workflows

## A. Robot product development

`Use case → ConOps → Requirements → Risk assessment → System architecture → Mechanical/electrical/software design → CAD/EDA → Analysis → Simulation → Prototype → Integration → Verification → Validation → Release`

Gate outputs: requirements baseline; interface/control documents; CAD/EDA revision; analysis and simulation manifest; BOM; build package; test procedures; deviations; acceptance evidence.

## B. Robot model and simulation

1. Define coordinate frames, units, gravity, joint types, limits and naming.
2. Build link geometry and inertial properties from traceable sources.
3. Define actuator, transmission, sensor, friction and contact models.
4. Generate/validate robot description (e.g. URDF/SDF) and check frame/joint consistency.
5. Configure physics engine, solver, timestep, collision geometry and environment.
6. Run static, kinematic, dynamic, contact and controller scenarios.
7. Record seeds, versions, assumptions, warnings, convergence and output hashes.
8. Compare simulation against analytical cases or measured hardware.
9. Record discrepancy and model calibration separately.

## C. Manufacturing engineering

`CAD revision → DFM/DFA/DfAM review → Material/process selection → Process routing → Tool/fixture design → CAM/toolpath → Post-processing review → Machine setup → First article → Inspection → Process release`

Machine execution is a separately authorized activity. Toolpath generation is not machine-safe proof.

## D. Production cell commissioning

`Cell layout → Equipment interfaces → Safety risk assessment → PLC/robot I/O map → Offline programming → Virtual commissioning → Guard/interlock validation → Controlled commissioning → Acceptance`

No live commissioning based solely on simulation.

## E. AI-assisted engineering analysis

`Question → Scope resolution → Evidence retrieval → Typed inputs → Engine selection → Policy/approval → Calculation or inference → Independent checks → Review → Evidence record`

AI suggestions remain drafts until a reviewer accepts them and all required checks pass.

## F. Failure and maintenance analysis

Capture event/time, asset revision, operating state, raw telemetry, environment, alarm sequence, inspection, failure mode, cause hypotheses, confidence, corrective action and post-repair verification. Preserve raw measurements and rejected hypotheses.

## G. Workflow artifact set

A project should link requirement baseline, architecture, CAD/EDA revisions, BOM, software/firmware build, simulation manifests/results, manufacturing route, work instructions, calibration, risk assessment, test cases, inspection records, deviations, approvals and release notes.
