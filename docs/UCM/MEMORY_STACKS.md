# UCM Memory Classes and Domain Stacks

Document ID: EKTA-UCM-STACKS-0001  
Version: 0.2.0  
Status: PROPOSED — taxonomy extension; mapping review required

## Two independent classification axes
Memory class describes the cognitive or operational role of a record. Domain stack describes the subject area. They MUST remain orthogonal.

## Memory classes
| Class | Responsibility |
|---|---|
| Working | Short-lived state needed for the active task |
| Episodic | Bounded experience or interaction sequence |
| Semantic | Concepts, claims and domain knowledge |
| Procedural | Reusable methods, skills and workflows |
| Prospective | Intentions, scheduled actions and pending commitments |
| Profile | Authorized stable user context and preferences |
| Project | Project identity, decisions, state and artifacts |
| Organizational | Shared roles, policies and operational knowledge |
| Temporal | Validity, history, versions and state transitions |
| Archival | Preserved source material and historical records |

Existing UCM classes remain extensible; this document does not authorize replacing EKTA taxonomy registries.

## Domain stacks
- Technical: systems, software, hardware, APIs, dependencies, tests and architecture.
- Financial: transactions, costs, budgets, cash flow, pricing, liabilities and forecasts.
- Business: customers, market, competition, value proposition, sales and operations.
- Research: hypotheses, literature, methods, observations and results.
- Operational: tasks, workflows, schedules, incidents and service state.
- Learning: skills, practice, feedback and demonstrated proficiency.
- Profile and preferences: authorized interaction preferences and stable constraints.
- Creative: concepts, drafts, media assets, versions and evaluations.
- Legal and rights: licenses, consent, ownership, retention and permitted use.

## Multi-assignment
One record may carry multiple domain references and relations. Avoid copying one fact into multiple independent canonical stores. Domain-specific views are projections over shared records.

Example: a component selection in a product project can be technical, financial and project-scoped; the original quote remains a source artifact, while selected facts link to it.

## Storage and access
Use a shared identity/provenance envelope with domain-specific schemas or extensions. Apply least-privilege access and sensitivity labels at source and record level. Private user content MUST NOT be published in a public repository without explicit authorization and rights review.

## Acceptance criteria
Validate class/domain orthogonality, multi-domain references, cross-project isolation, retention policy enforcement and canonical identity stability.