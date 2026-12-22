# GSA — System Architecture

**Status:** PROPOSED | **Version:** 0.1.0

## Principles
- Jurisdiction and effective time are mandatory context for legal/institutional claims.
- Descriptive knowledge, normative requirements, institutions, engineering models, decisions and evidence are separate record classes.
- Reuse EKTA authorities; do not duplicate taxonomy, predicates, project registry, agent runtime, workflow planner or permission broker.
- Maintain bidirectional traceability and explicit uncertainty.
- Human/legal accountability remains with authorized institutions and people.
- Publish public-safe infrastructure abstractions; do not expose exploitable facility details.
- Defense content remains non-tactical and governance/support oriented.

## Logical planes
| Plane | Responsibility |
|---|---|
| Knowledge | Records, definitions, claims, relations and sources; reuse EKTA/UKA |
| Normative | Law, regulation, policy, standards and obligations |
| Institutional | Mandates, authority, accountability and organizational interfaces |
| Capability | Public/defense support outcomes, services, resources and measures |
| Architecture | Stakeholders, processes, data, applications, technology and physical views |
| Engineering | Requirements, interfaces, implementation and verification |
| Assurance | Risk, safety, security, audit, evidence and uncertainty |
| Experience | Explorer, studio, traceability, decision and engineering workbench; reuse EKTA Studio/UWIA |

## Three independent dimensions
- Vertical: physical foundation → components → subsystems → infrastructure → services/processes → organizations → institutions → national/system-of-systems.
- Horizontal: civil, defense governance, law, economy, administration, infrastructure, engineering, science and societal services.
- Lifecycle: discover → define → authorize → architect → acquire → develop → integrate → verify → deploy → operate → maintain → evolve → retire.

## Viewpoint families
Stakeholder/concern; legal authority/accountability; capability/service; organization/responsibility; process/information flow; data/application; technology/infrastructure; physical assets/dependencies; risk/safety/security/resilience; lifecycle/cost/performance; evidence/traceability. Each view records purpose, audience, scope, conventions, assumptions and source revision.

## Framework interoperability
Use explicit crosswalks, not false equivalence: ISO/IEC/IEEE 42010, ISO/IEC/IEEE 15288, TOGAF, ArchiMate, NATO Architecture Framework, UAF, NIST CSF, ISO 31000 and ISO 55000. Verify exact editions, licensing, official sources and applicability before normative use.

## Delivery architecture
Git-native and schema-first initially; later a local-first explorer, graph/search index and EKTA Studio integration through existing interfaces. No paid API, cloud service or new server is required by this baseline.
