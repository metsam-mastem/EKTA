# PESA — Power Electronics & Supply Engineering Atlas

PESA is a specialist engineering domain within EKTA HES, not a separate repository. It covers power-conversion science, requirements, topology selection, component engineering, magnetics, control, simulation, PCB/layout, thermal design, manufacturing, measurement, verification, fault diagnosis, repair, productization and technical education.

It reuses EKTA taxonomy, EID component identity, semiconductor atlas, provenance, typed graph, schemas, templates and CI. It does not create a parallel component registry or master taxonomy.

## Domain coverage

- Foundations: electricity, magnetism, semiconductor physics, circuit analysis, AC/DC, power and energy.
- Requirements: input/output envelope, load profile, transients, efficiency, isolation, environment, lifetime and cost.
- Topologies: linear, rectifier, buck, boost, buck-boost, Cuk, SEPIC, Zeta, flyback, forward, push-pull, bridges, resonant, PFC and multiphase.
- Control: PWM, current/voltage mode, feedback, compensation, stability, digital control, sensing and protection.
- Components: diodes, MOSFETs, IGBTs, GaN, SiC, controllers, drivers, magnetics, capacitors and sensors.
- Implementation: schematic, PCB, creepage/clearance, parasitics, thermal, EMI/EMC and DFM/DFT.
- Verification: simulation, corner analysis, tolerance, regulation, ripple, transient, efficiency, thermal and safety tests.
- Lifecycle: procurement, assembly, inspection, bring-up, calibration, failure analysis, repair and revision.

## Document map

- [01 — Knowledge architecture and competency curriculum](01_KNOWLEDGE_ARCHITECTURE_AND_CURRICULUM.md)
- [02 — Engineering design workflow](02_ENGINEERING_DESIGN_WORKFLOW.md)
- [03 — Power-conversion topology atlas](03_TOPOLOGY_ATLAS.md)
- [04 — Component and magnetic engineering](04_COMPONENT_AND_MAGNETIC_ENGINEERING.md)
- [05 — Simulation, measurement and verification](05_SIMULATION_MEASUREMENT_VERIFICATION.md)
- [06 — Safety, standards and compliance](06_SAFETY_STANDARDS_COMPLIANCE.md)
- [07 — Fault diagnosis and repair](07_FAULT_DIAGNOSIS_AND_REPAIR.md)
- [08 — Practical project sequence](08_PRACTICAL_PROJECTS.md)
- [09 — Primary source register](09_SOURCE_REGISTER.md)
- Machine-readable contract: [power-supply-design.schema.json](../../../schemas/power-supply-design.schema.json)
- Executable first-order buck calculations: `runtime/ekta_runtime/pesa_calculations.py`
- Calculator and design-record tests: `tests/test_pesa_calculations.py`, `tests/test_pesa_schema.py`

## Applied engineering projects

- [SHEED PowerHub — Modular AC/DC Workshop Power Distribution](PROJECTS/SHEED_POWERHUB/README.md): rack-mounted AC/DC distribution concept for workshop, studio and bedroom zones. Includes requirements and load model, functional architecture, preliminary BOM/cost model, French installation safety boundary, verification matrix and source register. Canonical project control is maintained in the [PMCS record](../../../upds/pmcs/projects/EKTA-PRJ-PESA-SHEED-POWERHUB-0001.yml). Status: DESIGN_BASELINE / PROPOSED; no physical build or commissioning claimed.

## Teaching method

Every unit follows prerequisites, physical intuition, mathematical model, circuit representation, worked calculation, component/datasheet selection, simulation, build plan, measurement, deviation analysis and assessment. Learners predict, calculate, simulate, document, measure under an approved procedure, explain deviations and revise the model.

## Safety boundary

Initial practical work is restricted to isolated, current-limited, low-voltage DC experiments with verified components and reviewed procedures. Mains-connected AC/DC, high-voltage primary circuits, high-energy capacitors, lithium battery packs and high-power switching stages require separate hazard analysis, suitable instruments/protective equipment, qualified supervision and explicit stop conditions. Never probe a live mains primary with an ordinary grounded oscilloscope probe.

## Maturity

Documentation baseline: IMPLEMENTED. Source register: initial discovery only. Schema and calculator CI validation: pending latest workflow run. Calculator scope: first-order buck estimates only. EDA/simulation adapters: NOT IMPLEMENTED. Hardware build and bench tests: NOT RUN. Product certification: NOT CLAIMED.

## Integration validation gate

The PESA schema and first-order calculation tests are included in the repository CI workflow. Their status for this integration commit is pending until the exact-head workflow completes. The calculations are educational first-order estimates only; no physical power-stage verification is implied.
