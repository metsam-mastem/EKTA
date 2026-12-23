# EKTA Product Constitution

**Document ID:** EKTA-PRODUCT-CONSTITUTION-001  
**Status:** PROPOSED — product definition baseline  
**Version:** 1.0.0  
**Relationship:** Interprets the approved Project Charter; does not silently amend governance, license or scope approvals.

## 1. Definition

EKTA (Engineering Knowledge & Techniques Atlas) is a **local-first, evidence-backed engineering knowledge and workbench ecosystem**. It organizes engineering knowledge as identifiable, versioned and connected records, and provides workflows that turn questions and source material into reviewed decisions, repeatable execution and verification evidence.

The product is the ecosystem of canonical knowledge, architecture, interfaces, runtime capabilities, tools, workflows and governance—not any single repository directory or UI.

## 2. Problem

Engineering knowledge is fragmented across disciplines, documents, standards, research, source repositories, tools, devices and human memory. The same term may mean different things in different contexts; evidence and provenance are often lost; research is repeated; and the path from explanation to implementation is unclear.

EKTA reduces these costs by providing:
- stable identity and explicit definitions;
- orthogonal classification and typed relationships;
- source and claim provenance;
- architecture, implementation and tool cross-links;
- comparison and decision records;
- repeatable execution and verification;
- continuity across people, agents, devices and sessions.

## 3. Product outcomes

A successful EKTA journey should help a user:
1. Find a subject from a question, task, artifact or domain.
2. Understand its meaning, scope, role and context.
3. Navigate related concepts, dependencies and alternatives.
4. Inspect sources, implementations, licenses and maturity.
5. Compare options against explicit constraints.
6. choose or propose a design with recorded rationale.
7. Execute a documented and appropriately authorized procedure.
8. Verify outcomes and preserve evidence.
9. Feed lessons back into canonical knowledge.

## 4. Product principles

- **Repository-first:** Git is the canonical source for versioned project knowledge and code.
- **Local-first:** local and offline paths are first-class design goals, not blanket claims about current capability.
- **Evidence-aware:** claims, interpretations, hypotheses and test results remain distinguishable.
- **Connected, not duplicated:** registries and subsystem owners are reused; navigation links across them.
- **Modular, not fragmented:** subsystem autonomy is allowed behind explicit contracts and shared identity.
- **Human-governed:** consequential writes, publication, device actions and irreversible operations require authorization.
- **AI-assisted, not AI-authoritative:** agents may retrieve, analyze and propose; canonical promotion follows review policy.
- **Progressive capability:** deliver small vertical slices with observable acceptance criteria.
- **Portable:** open formats, reproducible exports and replaceable adapters.
- **Honest maturity:** never equate planned, present, implemented, tested and validated.

## 5. Product model

EKTA consists of six cooperating planes:

| Plane | Responsibility | Main assets |
|---|---|---|
| Knowledge | Meaning and classification | Taxonomy, encyclopedia, ontology and maps |
| Evidence | Trust and provenance | Sources, claims, references, experiments and test records |
| Experience | Human and agent journeys | Discovery, Encyclopedia, Decision Lab, Execution Lab |
| Engineering | Design and production | Architectures, projects, tools, workflows and playbooks |
| Platform | Access and computation | Runtime, web UI, API, CLI, local indexes and adapters |
| Governance | Authority and lifecycle | Policies, schemas, approvals, ADRs, CI and audit trail |

These planes are logical boundaries, not instructions to create six new services or duplicate directories.

## 6. Canonical and derived assets

Canonical assets are versioned in Git and governed by their owning registry, schema or subsystem. Derived assets include search indexes, graph projections, rendered pages, caches, embeddings, UI state, downloaded snapshots and agent context packs.

Derived assets must be reproducible from identified canonical revisions where practical. They must not silently overwrite canonical records.

## 7. Domain and knowledge boundaries

EKTA covers the engineering portfolio defined by its approved charter and current canonical taxonomies. The taxonomy distinguishes:
- territory: broad navigation and portfolio grouping;
- domain: engineering discipline or operational subject;
- layer: abstraction or system layer;
- knowledge type: semantic kind of record.

A domain atlas may include concepts, systems, tools, standards, methods, implementation references, learning material and evidence. Domain-specific projects remain separately scoped and connect through IDs, links and contracts.

## 8. Product workspaces and lifecycle

**DISCOVERY → ENCYCLOPEDIA → DECISION LAB → EXECUTION LAB → VERIFICATION → LEARNING**

- Discovery captures questions, sources, claims and candidates.
- Encyclopedia establishes canonical meaning and relationships.
- Decision Lab records options, criteria, constraints and rationale.
- Execution Lab applies authorized procedures and captures outputs.
- Verification evaluates outcomes against acceptance criteria.
- Learning updates the knowledge base through reviewed changes.

A user may enter at any stage; the lifecycle is connected rather than a rigid wizard.

## 9. Access and authority

Humans, AI agents, local tools and external plugins are different actors with different permissions. Read, propose, stage, execute, approve, publish and administer are distinct capabilities. No actor receives write or execution authority merely because it can read repository content.

See [Human and Agent Access Model](HUMAN_AGENT_ACCESS_MODEL.md).

## 10. Explicit non-goals and limits

EKTA does not promise:
- exhaustive coverage of every engineering discipline;
- automatic correctness of AI-generated content;
- automatic installation or execution of discovered repositories;
- unrestricted agent access to files, accounts, credentials or hardware;
- production multi-user security unless separately implemented and tested;
- full offline functionality for components that depend on remote services;
- commercial redistribution rights for third-party material.

## 11. Success measures

Measure product quality using:
- findability: task success, time-to-find and search coverage;
- semantic integrity: stable IDs, valid taxonomy and resolved relationships;
- evidence quality: source completeness, freshness and traceability;
- workflow completion: discovery-to-decision and decision-to-verified-execution rates;
- usability: first-use success, navigation clarity and accessibility;
- operational quality: reproducible builds, test coverage, recovery and release evidence;
- autonomy: proportion of core tasks that work locally without network;
- governance: review latency, auditability and unauthorized-write prevention.

Metrics require defined denominators and baselines before reporting scores.

## 12. Change control

This constitution is a product-level baseline. Changes affecting approved charter scope, licensing, security authority, canonical taxonomies or repository-wide architecture require the approval and RFC/ADR controls already defined in repository governance. It does not supersede the Project Charter or subsystem-owned specifications.
