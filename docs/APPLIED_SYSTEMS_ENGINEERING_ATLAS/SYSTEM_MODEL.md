# ASEA System Model and Reference Abstraction

## Purpose
This model is a common analysis frame, not a universal physical law or a substitute for domain-specific models.

Represent a system case as S = (P, B, C, E, R, A, I, O, M, L, V).

| Symbol | Field | Description |
|---|---|---|
| P | Purpose | Intended outcome and reason for existence |
| B | Boundary | Included elements and explicit exclusions |
| C | Context | Stakeholders, external systems and operating conditions |
| E | Elements | Components, subsystems, actors and resources |
| R | Relationships | Structural, behavioral and dependency relations |
| A | Activities | Functions, processes, states and transitions |
| I | Inputs | Matter, energy, force, data, events or services |
| O | Outputs | Products, services, signals, states or effects |
| M | Measures | Performance and quality attributes |
| L | Lifecycle | Stages, configuration and change history |
| V | Verification evidence | Tests, analyses, inspections and validation records |

A simplified operational view is Environment → Inputs → Transformations → Outputs → Environment. Control and feedback paths modify transformations and operating state. Not every system has a controller, and not every interaction is a feedback loop.


## 1A. Minimal I-P-O-C-E-F operational view

For quick diagnosis, a compact six-field view may be used alongside the full system model:

| Field | Meaning |
|---|---|
| I — Input | Inputs, data and resources entering the system |
| P — Process | Transformations and operations |
| O — Output | Observable results or delivered services |
| C — Control | Decision, regulation and control mechanisms, when present |
| E — Environment | Operating conditions and external context |
| F — Feedback | Observations returned to influence subsequent behavior, when present |

This compact view is a screening aid. It does not imply that every system has a controller or feedback loop, and it does not replace explicit boundaries, interfaces, states, lifecycle or evidence.

## System views
- Structural: elements, decomposition, ownership, interfaces and dependencies.
- Behavioral: functions, activities, events, states, transitions and timing.
- Parametric: variables, constraints, equations, budgets and measurable properties.
- Operational: actors, scenarios, environment, modes and support resources.
- Lifecycle: development, production, deployment, operation, maintenance and retirement.

Use SysML, UML, state machines, block diagrams, process models, circuit diagrams or domain-specific formalisms where appropriate. A diagram is a view, not the complete system specification.

## Element contract
Each element should define stable identity and type; responsibility and allocated requirements; provided and required interfaces; input/output semantics and units; operating modes and state transitions; resource budgets and constraints; failure modes and safe/degraded behavior; dependencies and versions; replacement rules; verification method and evidence.

## Interface contract
Specify provider and consumer identities, interaction purpose and direction, exchanged entities and units, encoding and semantics, protocol, timing and synchronization, capacity, latency, error behavior, authentication, authorization, compatibility, versioning, failure, timeout, retry, recovery and test vectors.

## Control and feedback
For controlled systems, record controlled process/plant, objective and setpoint, sensors and uncertainty, controller and control law, actuators and saturation limits, sampling and delay, stability and robustness analysis, interlocks, safe state, manual override and test evidence.

## Model limitations
The abstraction is technology-neutral. Physical conservation laws, real-time scheduling, distributed consistency, human factors, safety cases and domain-specific semantics require additional models selected according to the problem.
