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

1. Knowledge architecture and competency curriculum.
2. Engineering design workflow.
3. Power-conversion topology atlas.
4. Component and magnetic engineering.
5. Simulation, measurement and verification.
6. Safety, standards and compliance.
7. Fault diagnosis and repair.
8. Practical project sequence.
9. Primary source register.

## Teaching method

Every unit follows prerequisites, physical intuition, mathematical model, circuit representation, worked calculation, component/datasheet selection, simulation, build plan, measurement, deviation analysis and assessment. Learners predict, calculate, simulate, document, measure under an approved procedure, explain deviations and revise the model.

## Safety boundary

Initial practical work is restricted to isolated, current-limited, low-voltage DC experiments with verified components and reviewed procedures. Mains-connected AC/DC, high-voltage primary circuits, high-energy capacitors, lithium battery packs and high-power switching stages require separate hazard analysis, suitable instruments/protective equipment, qualified supervision and explicit stop conditions. Never probe a live mains primary with an ordinary grounded oscilloscope probe.

## Maturity

Documentation baseline: IMPLEMENTED. Source register: initial discovery only. Schema: proposed pending CI validation. EDA/simulation adapters: NOT IMPLEMENTED. Hardware build and bench tests: NOT RUN. Product certification: NOT CLAIMED.