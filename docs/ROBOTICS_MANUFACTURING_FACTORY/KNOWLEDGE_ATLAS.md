# RIMF Engineering Knowledge Atlas

**Status:** PROPOSED coverage model  
**Authority:** EKTA taxonomy and knowledge architecture

## Knowledge domains

1. Robotics foundations: coordinate systems, rigid transforms, screw theory, kinematics, dynamics, Jacobians, singularities and calibration.
2. Mechanical design: statics, strength, stiffness, fatigue, vibration, bearings, gears, transmissions, backlash, lubrication and thermal behavior.
3. Actuation: electric motors, BLDC/servo/stepper, linear actuators, pneumatic/hydraulic systems, brakes, drives and power electronics.
4. Sensing: encoders, IMUs, force/torque, tactile, proximity, LiDAR, radar, RGB/depth cameras, GNSS and industrial sensors.
5. Embedded/control: MCU/MPU, FPGA, RTOS, Linux, field buses, real-time scheduling, PID, state-space, impedance/admittance and safety control.
6. Robot software: middleware, ROS 2, lifecycle nodes, TF, URDF, SDF, MoveIt, Nav2, drivers, behavior trees and distributed systems.
7. Perception: image processing, 2D/3D vision, point clouds, segmentation, detection, tracking, pose estimation, sensor fusion and uncertainty.
8. Autonomy: localization, SLAM, path/motion/task planning, manipulation, grasping, obstacle avoidance and fleet coordination.
9. Simulation: rigid-body dynamics, contact/friction, sensors, actuator models, environments, domain randomization, synthetic data and sim-to-real.
10. CAD/CAE: parametric and direct modeling, assemblies, drawings, GD&T, FEA, CFD, thermal, modal and multibody analysis.
11. Manufacturing: machining, CNC, additive manufacturing, sheet metal, casting, molding, joining, finishing and process qualification.
12. Industrial automation: PLC, PAC, SCADA, HMI, industrial networks, OPC UA, Modbus, EtherCAT, PROFINET and cell integration.
13. Production engineering: BOM, routing, work instructions, takt/cycle time, line balancing, scheduling, capacity, maintenance and traceability.
14. Quality/reliability: metrology, calibration, SPC, MSA, FMEA, fault trees, reliability growth, NCR, CAPA and acceptance testing.
15. Safety/security: risk assessment, guarding, collaborative operation, safe speed/separation, emergency stop, cybersecurity and lifecycle management.
16. Economics/sustainability: material yield, energy, cost models, repairability, remanufacturing, recyclability and lifecycle assessment.

## Object types

Requirement, UseCase, SystemArchitecture, Robot, RobotModel, Link, Joint, CoordinateFrame, Actuator, Sensor, Controller, EndEffector, Tooling, Workcell, Component, Material, CADModel, Assembly, Drawing, BOM, Process, Machine, Fixture, Toolpath, SimulationModel, SimulationRun, ControllerBuild, Dataset, ModelArtifact, ProductionOrder, InspectionPlan, Measurement, Defect, MaintenanceEvent, DigitalTwin, TestCase, EvidenceArtifact and Release.

These are proposed domain object kinds; stable ID prefixes are not allocated here. Use existing EKTA identity rules and registry review before minting canonical IDs.

## Typed relations

`HAS_LINK`, `HAS_JOINT`, `MOUNTED_ON`, `SENSES`, `ACTUATES`, `CONTROLS`, `CALIBRATED_BY`, `TRANSFORMS_FRAME`, `MODELED_BY`, `SIMULATED_BY`, `MANUFACTURED_BY`, `ASSEMBLED_IN`, `INSPECTED_BY`, `MAINTAINED_BY`, `CONSTRAINED_BY`, `DERIVED_FROM`, `VERIFIED_BY`, `DEPLOYED_AS`.

Relations must be added to the shared predicate registry through the normal governance workflow; this list is not an implicit registry mutation.

## Engineering record minimum

- Purpose, scope and system boundary.
- Functional and non-functional requirements.
- Operating envelope, loads, environment and duty cycle.
- Interfaces, pinouts, network protocols and coordinate frames.
- Units, tolerances, calibration and uncertainty.
- Source, manufacturer, revision, license and provenance.
- Failure modes, hazards and mitigations.
- Verification method, acceptance threshold and evidence.
- Cost, availability, repairability and lifecycle state.
