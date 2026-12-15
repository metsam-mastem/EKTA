# Art Engineering and Systems Art — CAEA

**Document ID:** EKTA-DOM-CAEA-AES-0001  
**Revision:** 0.1.0  
**Status:** PROPOSED — systems architecture and engineering map  
**Parent:** CAEA / UKA-06  
**Interfaces:** Systems Engineering, Materials, Manufacturing, HES, Computational Engineering, UX and Safety

## 1. Definitions

**Art engineering** applies engineering reasoning, methods and technologies to the realization, operation, evaluation and preservation of artistic intent and experience. It includes technical production as well as the design of constraints, interactions, materials, environments and processes.

**Engineering of artistic systems** treats an artwork, performance, installation, production or cultural-technical environment as a system with purpose, boundary, components, interfaces, behavior, lifecycle, stakeholders, constraints and evidence.

**Systems art** is artistic practice in which systems, rules, feedback, networks, processes, emergence, participation or relationships are central to the work. A system can be the medium, subject, generative mechanism or organizational form.

**Art systems** are the broader socio-technical arrangements that create, present, distribute, preserve and interpret art: studios, stages, institutions, tools, audiences, platforms, supply chains, rights and cultural contexts.

These terms overlap but are not synonyms. A technically engineered artwork is not automatically systems art; a systems artwork need not be an engineered product.

## 2. Engineering domains

1. **Form and geometry engineering:** parametric form, geometric constraints, projection, topology, kinematics and spatial layout.
2. **Material and process engineering:** material selection, joining, forming, casting, printing, coating, finishing, durability and repair.
3. **Structural engineering:** loads, stability, vibration, fatigue, anchoring and installation constraints.
4. **Light and visual engineering:** optics, photometry, color management, display calibration, projection, illumination and visual comfort.
5. **Sound engineering:** acoustics, transduction, electroacoustics, spatial audio, recording, mixing, playback and noise control.
6. **Motion and kinetic engineering:** mechanisms, motors, actuators, control, motion envelopes and fail-safe states.
7. **Interaction engineering:** sensing, state models, input/output mapping, feedback, accessibility and human-machine interaction.
8. **Computational art engineering:** algorithms, procedural content, simulation, rendering, real-time graphics, data-driven and AI-assisted systems.
9. **Production engineering:** design for manufacture/assembly, process planning, tolerances, quality, maintainability and cost.
10. **Conservation engineering:** condition monitoring, environmental controls, documentation, reversible interventions and lifecycle planning.

## 3. Systems architecture model

Use the following decomposition for a complex artistic system:

- **Intent layer:** artistic question, intended experience, meaning, audience and contextual constraints.
- **Requirements layer:** observable requirements, non-functional requirements, accessibility, safety, rights and acceptance criteria.
- **Experience layer:** interaction model, sensory channels, timing, narrative, spatial and social behavior.
- **Physical layer:** structure, materials, mechanisms, lighting, acoustics, power and environmental interfaces.
- **Control layer:** sensors, actuators, control logic, state machines, feedback and fault handling.
- **Computational layer:** software, data, algorithms, media assets, network and model dependencies.
- **Production layer:** procurement, fabrication, assembly, calibration, installation and maintenance.
- **Evidence layer:** design rationale, models, test results, deviations, provenance, rights and version history.

Not every artwork requires every layer. Select the minimum sufficient architecture and record exclusions.

## 4. Lifecycle

**Explore → Frame → Specify → Model → Prototype → Test → Fabricate → Integrate → Install → Operate → Maintain → Decommission / Preserve**

At each gate:
- preserve the creative intent and its traceability to requirements;
- assess feasibility, uncertainty, cost, safety and rights;
- record interface contracts and configuration;
- test the system at component, subsystem and integrated levels;
- distinguish verification (built to specification) from validation (fit for intended use/experience);
- retain deviations and lessons as evidence.

## 5. Systems art patterns

- Rule-based and generative systems
- Feedback and cybernetic artworks
- Interactive and participatory installations
- Networked and distributed artworks
- Emergent and agent-based compositions
- Data-driven and algorithmic art
- Responsive environments
- Kinetic and robotic artworks
- Bio-art and living systems (subject to biosafety and ethics)
- Open-process and instruction-based works
- Social practice and collective systems
- Time-based and adaptive systems

For each pattern, record system boundary, state variables, inputs, outputs, rules, feedback paths, human roles, failure modes, temporal behavior and interpretive context.

## 6. Feedback and control

A feedback artwork can be modeled as:

**Environment / audience → sensing → state estimation → rule or controller → actuation / media output → audience and environment**

Questions for engineering:
- What is sensed, at what rate and with what uncertainty?
- Which state is stored and how is it reset?
- Is feedback positive, negative, delayed, nonlinear or stochastic?
- What happens on sensor failure, network loss or power interruption?
- Can participants understand, influence or opt out of the interaction?
- Does the control behavior preserve the artistic intent?

A control loop is not a metaphor only: if physical behavior depends on it, define and test it.

## 7. Design and verification artifacts

Requirements specification; context diagram; system boundary; stakeholder map; interface-control document; state machine; data-flow model; bill of materials; risk register; fabrication drawings; software/firmware version manifest; calibration record; verification matrix; installation plan; operating manual; maintenance and conservation plan.

## 8. Example: interactive light sculpture

**Narrative:** A visitor approaches a sculptural object. Distance and movement influence the light pattern. The work appears responsive, but its behavior is generated by a defined sensing and control architecture.

**System decomposition:**
- artistic intent: express proximity and collective presence;
- experience: light changes with visitor distance and dwell time;
- sensors: distance or presence sensors with defined field of view;
- controller: filtered sensor data and state machine;
- output: LED driver, power supply and thermal design;
- structure: enclosure, diffusion, mounting and service access;
- safety: electrical isolation, thermal limits, optical exposure and mechanical stability;
- validation: sensor coverage tests plus participant study.

**Acceptance evidence:** measured detection range, latency, false-trigger rate, thermal test, electrical inspection, repeatable output behavior, accessibility review and documented audience feedback. A successful technical test does not prove the artistic interpretation.

## 9. Cross-domain contracts

- Reuse canonical engineering records for materials, sensors, circuits, mechanisms, algorithms and standards.
- Keep artistic intent and interpretation in CAEA records.
- Link rather than duplicate HES, manufacturing, materials, acoustics, safety and software content.
- Use EKTA's approved identity, provenance and relation registries; do not create local competing ID systems.
- Treat external tools and models as replaceable adapters with explicit inputs, outputs, versions, rights and failure behavior.

## 10. Commercial and operational considerations

Evaluate installation and transport cost, repairability, consumables, setup time, power, reliability, accessibility, licensing, content ownership, maintenance, audience throughput, venue constraints and end-of-life recovery. Commercial feasibility and artistic merit are separate evaluation dimensions.
