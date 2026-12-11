# RIMF AI Processing Engine Architecture

**Status:** PROPOSED engine portfolio and integration contract  
**Version:** 0.1.0

## Design objective

**Implemented deterministic slice:** `runtime/robotics_factory/robot_model.py` parses a bounded URDF subset and computes forward kinematics for fixed, revolute, continuous and prismatic joints. This is a numerical engineering engine, not a learned AI model. Its tests are authored but NOT_RUN. Other AI/ML and external numerical backend entries remain proposed or shared-service reuse candidates.

Provide domain-specialist AI processing capabilities across robotics and manufacturing while remaining model-agnostic, local-first and cloud-optional. Reuse EKTA's existing AI/runtime, plugin, agent, evidence and knowledge infrastructure. Engines are logical processing capabilities; they are not automatically separate services or autonomous agents.

## Processing engines

| Engine ID | Engine | Input | Processing/output | Initial maturity |
|---|---|---|---|---|
| RIMF-AI-001 | Model Router & Runtime Selector | Task, constraints, model catalog | Local/cloud model selection, resource estimate, policy decision | PROPOSED |
| RIMF-AI-002 | Engineering Requirement Analyzer | Natural language, standards, constraints | Structured requirements, ambiguity, traceability candidates | PROPOSED |
| RIMF-AI-003 | CAD & Geometry Intelligence | CAD metadata, meshes, drawings | Geometry features, assembly structure, semantic annotations | PROPOSED |
| RIMF-AI-004 | Kinematics & Dynamics Analyzer | Robot description, frames, joints, inertias | Forward kinematics implemented; IK/Jacobian/dynamics remain future scope | REGISTERED — bounded FK subset |
| RIMF-AI-005 | Motion & Task Planning Assistant | Start/goal states, scene, constraints | Candidate paths, task graphs, collision-check requests | PROPOSED |
| RIMF-AI-006 | Vision & Spatial Perception | Images, depth, point clouds, calibration | Detection/segmentation/pose/scene graph with confidence and provenance | PROPOSED |
| RIMF-AI-007 | Sensor Fusion & State Estimation | Time-synchronized sensor streams | State estimates, covariance, health and outlier flags | PROPOSED |
| RIMF-AI-008 | Simulation & Synthetic Data Planner | Models, scenarios, coverage goals | Experiment matrix, domain randomization and dataset plan | PROPOSED |
| RIMF-AI-009 | Manufacturing Process Planner | CAD, material, machine/process constraints | Operation sequence, tooling and process-sheet proposal | PROPOSED |
| RIMF-AI-010 | Production Scheduling Optimizer | Orders, resources, precedence, capacity | Feasible schedules and objective trade-offs | PROPOSED |
| RIMF-AI-011 | Quality Inspection Intelligence | Images, metrology, tolerances, inspection plan | Defect candidates, dimensional deviation and review queue | PROPOSED |
| RIMF-AI-012 | Predictive Maintenance Analyzer | Telemetry, maintenance history, failure labels | Anomaly/risk indicators and maintenance hypotheses | PROPOSED |
| RIMF-AI-013 | Engineering Knowledge Retrieval | Query, taxonomy, graph, evidence | Grounded retrieval, source links and unresolved knowledge gaps | REUSE/EXTEND |
| RIMF-AI-014 | Design Review & Failure Analysis | Design, FMEA, test results, deviations | Contradiction checks, failure hypotheses, review checklist | PROPOSED |
| RIMF-AI-015 | Cost, Yield & Sustainability Optimizer | BOM, routing, energy, scrap, demand | Cost/yield scenarios and material/energy trade-offs | PROPOSED |
| RIMF-AI-016 | Sim-to-Real Calibration Assistant | Simulation and measured data | Parameter discrepancy analysis and calibration proposals | PROPOSED |

## Engine execution contract

Each engine manifest must declare: stable engine ID; version; purpose; input/output schema; supported modalities; model/backend requirements; deterministic vs probabilistic behavior; hardware/resource envelope; latency/throughput limits; data classification and retention; network policy; tool dependencies; permissions; timeout/cancellation; failure taxonomy; evaluation dataset and metrics; provenance fields; abstention conditions; human review requirements; and maturity status.

## Shared processing pipeline

`Intake → Validate → Classify → Retrieve Context → Select Engine/Model → Policy Check → Plan → Approval (if needed) → Process → Validate Output → Attach Evidence → Review → Publish/Reject`

Inference must not be confused with deterministic engineering calculation. Kinematics, dynamics, geometry, optimization and safety calculations should use validated numerical libraries/solvers; an LLM may explain, orchestrate or propose inputs but is not the numeric authority.

## Model execution topology

- Local CPU: lightweight text, metadata and rule-based analysis.
- Local GPU/NPU: vision, embeddings, compact multimodal models and simulation acceleration when supported.
- Remote/cloud: optional heavy inference and training, subject to explicit data egress policy.
- Deterministic numerical workers: geometry, control, optimization, simulation and signal processing.
- Real-time controller: independent deterministic control path; never delegated to a generative model.

## Evaluation requirements

- Perception: precision/recall, mAP/IoU as appropriate, pose error, calibration and robustness.
- State estimation: RMSE, covariance consistency, drift, latency and dropout behavior.
- Planning: success rate, collision-free rate, path cost, constraint satisfaction and compute budget.
- Manufacturing: process feasibility, tolerance compliance, predicted-vs-measured yield and cost error.
- Scheduling: feasibility, makespan, tardiness, utilization and stability.
- Maintenance: false alarm rate, missed failures, lead time and calibration.
- Retrieval/reasoning: citation correctness, groundedness, contradiction detection, abstention and benchmark accuracy.

Every benchmark records dataset/version, split, environment, model/tool version, metrics, thresholds and reviewer. No engine is promoted to VERIFIED from a demo or self-reported model confidence.

## Safety and trust boundaries

AI output is advisory until independently validated. No engine may directly issue motor commands, release a robot into operation, disable a guard, alter a safety PLC, energize a machine, flash firmware or publish a production change. Such actions require a separately authorized workflow and appropriate safety controls.


The registered kinematics capability currently means the bounded URDF parser/forward-kinematics code is present. It does not mean inverse kinematics, Jacobian, dynamics, collision checking or a general robot-control engine is available.
