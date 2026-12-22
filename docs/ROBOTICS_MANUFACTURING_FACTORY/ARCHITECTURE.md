# RIMF System Architecture

**Status:** PROPOSED target architecture  
**Version:** 0.1.0

## Architecture principles

Modular monolith for shared EKTA domain logic; separately deployed workers only when isolation, hardware access, scaling or independent lifecycle justify them. Event-driven integration is introduced at real boundaries, not as a default complexity tax. External tools are replaceable adapters. Git-native Markdown/YAML/JSON remains canonical.

## Logical subsystem decomposition

| ID | Subsystem | Responsibility | Primary outputs |
|---|---|---|---|
| RIMF-REQ | Requirements & Systems Engineering | ConOps, requirements, architecture, interfaces, constraints, V&V traceability | Requirement baseline, architecture model |
| RIMF-KNOW | Robotics Knowledge & Component Intelligence | Parts, actuators, sensors, controllers, materials, standards, sources | Evidence-linked component records |
| RIMF-CAD | Geometry & CAD Model Manager | Parametric geometry, assemblies, joints, frames, tolerances, drawing/BOM links | Native CAD refs, neutral exports |
| RIMF-CAE | Engineering Analysis | Kinematics, dynamics, FEA, CFD, thermal, vibration, fatigue, tolerance analysis | Reproducible analysis runs |
| RIMF-SIM | Robotics Simulation | Rigid bodies, contacts, sensors, actuators, environments, synthetic data, co-simulation | Simulation scenes and results |
| RIMF-CTRL | Control & Motion | State estimation, control laws, trajectory generation, motion planning, safety envelopes | Controller and trajectory artifacts |
| RIMF-PER | Perception & Spatial Intelligence | Vision, depth, point clouds, sensor fusion, localization, mapping, scene graphs | Perception outputs and datasets |
| RIMF-EMB | Embedded & Robotics Software | MCU/SoC, RTOS/Linux, drivers, middleware, ROS 2 nodes, communications | Firmware/software builds |
| RIMF-MFG | Manufacturing Process Engineering | DFM/DFA/DfAM, routing, tooling, fixtures, CNC/additive/assembly instructions | Process plans and manufacturing package |
| RIMF-PROD | Production Operations | Workcells, line balancing, scheduling, MES/SCADA/PLC interfaces, OEE definitions | Production plans and telemetry contracts |
| RIMF-QA | Quality & Metrology | Inspection plans, calibration, dimensional/functional tests, SPC, NCR/CAPA | Inspection and quality evidence |
| RIMF-DT | Digital Twin & Lifecycle | Versioned structure, behavior, state, telemetry, simulation/measurement deltas | Digital-twin projection |
| RIMF-AI | AI Processing Engines | Model routing, perception, reasoning, optimization, anomaly analysis, evaluation | Typed predictions and proposals |
| RIMF-ORCH | Workflow Coordination | Dependency planning, tool selection, permissions, approvals, audit and artifact handoff | Deterministic execution plans |

These are logical ownership boundaries, not a requirement for 14 microservices or databases.

## Data flow

`Requirements → System model → Components/interfaces → CAD/EDA → CAE/simulation → Process plan → Build artifacts → Commissioning → Test/evidence → Release`

AI services may assist at each stage but cannot silently change canonical records or authorize physical actions.

## Shared contracts

Every domain object must carry or reference: stable identity; schema version; project and revision; lifecycle state; source/provenance; units and coordinate frame where applicable; assumptions/constraints; linked artifacts and content hashes; relations to requirements and tests; responsible tool/model version; and review status.

## External integration boundary

Adapters declare tool/version/edition, OS/architecture, supported file formats, capabilities, permissions, execution mode, resource limits, health, cancellation, errors, outputs, provenance and license constraints. Candidate tools include ROS 2, Gazebo, Webots, MuJoCo, Isaac Sim, FreeCAD, Open CASCADE, Blender, OpenSCAD, KiCad, OpenModelica, CalculiX, OpenFOAM, MoveIt 2, Nav2, Open3D, OpenCV, PyBullet, CNC controllers and PLC/industrial protocols. Listing is a research shortlist, not a compatibility or integration claim.

## Deployment profiles

- Local workstation: authoring, CAD, small simulation, local inference and version control.
- Lab node: sensors, robot hardware, real-time control, HIL and isolated device access.
- Compute worker: GPU/CPU simulation, model training/inference and batch optimization.
- Cloud optional: collaboration, large batch jobs and remote model APIs, behind policy and data controls.
- Edge robot: deterministic local control and safety functions; network/model availability must not be required for safe stopping.

## Runtime boundary

AI planning, perception and optimization are not hard real-time safety controllers. Emergency stop, protective stop, interlocks and safety-rated control remain in appropriate certified or independently validated hardware/software systems. EKTA must not claim functional-safety certification.
