# GSA — Institutional-to-Engineering Translation

**Status:** PROPOSED

## Traceability chain
Source → Claim → Legal/Policy Requirement → Stakeholder Need → Capability → System Requirement → Architecture Element → Interface/Control → Verification Case → Evidence → Operational Measure.

Every link is typed and reviewable. No link may be inferred solely by an AI model.

## Translation matrix
| Institutional concept | Engineering representation | Caution |
|---|---|---|
| Legal duty | Normative requirement/constraint | Preserve jurisdiction, scope and interpretation |
| Public mandate | Mission and stakeholder outcome | Do not reduce public value to one KPI |
| Organization | System context/actor model | Org chart is not authority model |
| Delegated power | Decision-right/authorization model | Not equivalent to software access control |
| Public service | Service/capability model | Include users, equity, accessibility and outcomes |
| Process | Workflow/state transition | Do not automate legal discretion by default |
| Budget | Resource envelope/cost constraint | Preserve public finance rules |
| Asset | Configuration item/lifecycle asset | Identify owner, custodian, operator and condition |
| Audit | Assurance/evidence evaluation | Independence and scope matter |
| Resilience duty | Continuity/recovery requirement | Do not publish exploitable dependency details |

## Engineering coverage
Computer: processor/memory/interconnect, OS/runtime, distributed systems, databases, networks, cloud/edge, software, cybersecurity, data, AI assurance, observability and recovery.

Electrical/electronics: power interfaces, protection/control engineering, power electronics, analog/digital/mixed-signal, sensors, instrumentation, embedded systems, EMC/EMI, communications, metrology, calibration, maintainability and test.

Other disciplines: civil/structural, mechanical, chemical/process, materials, environmental, industrial, biomedical, transport, energy, manufacturing, robotics and systems engineering.

## MBSE workflow
1. Define system-of-interest, stakeholders, boundaries and external systems.
2. Capture sourced needs, obligations, constraints and assumptions.
3. Derive measurable requirements with rationale and owner.
4. Decompose functions and allocate requirements to elements.
5. Define interfaces, data exchanges and failure behavior.
6. Compare alternatives and lifecycle impacts.
7. Define verification/validation cases before implementation.
8. Baseline configuration and change impact.
9. Verify implementation; validate stakeholder outcomes.
10. Monitor performance, incidents, maintenance and drift.
11. Feed evidence and lessons into the knowledge graph.

Requirements should be singular, necessary, feasible, unambiguous, verifiable and traceable. Record units, tolerance, operating envelope, source, rationale, verification method and owner. Never invent thresholds where evidence is absent.
