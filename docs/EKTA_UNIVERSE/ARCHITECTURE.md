# EKTA Universe — Federated Technical Architecture

**Document ID:** EKTA-UNIVERSE-ARCH-0001  
**Status:** PROPOSED — target architecture, not implementation claim  
**Date:** 2026-12-10

## 1. Architecture objective

Connect independent platforms and engineering systems without turning EKTA into a single point of failure. EKTA owns canonical engineering meaning and coordination contracts; product runtimes own their operational data and execution.

## 2. Planes

| Plane | Responsibilities | Canonical / operational boundary |
|---|---|---|
| Experience plane | Web, desktop, mobile, CLI, accessibility, command/search | Presentation only; no independent canonical identity |
| Knowledge plane | Taxonomy, concepts, relations, source, claim, evidence, decisions | Git-native canonical records and schemas |
| Intelligence plane | Search, retrieval, comparison, reasoning, agent planning | Derived outputs with source and model provenance |
| Workflow plane | Work items, DAGs, approvals, queues, event handling | Explicit state machine and durable audit |
| Execution plane | Tool adapters, build/test/render, local workers, hardware interfaces | Isolated workers with scoped capabilities |
| Infrastructure plane | OS, storage, database, network, backup, secrets, observability | Replaceable deployment profiles |
| Governance plane | Identity, authorization, policy, risk, license, release, audit | Human-approved policies and immutable event history |

The planes are logical boundaries. They do not require one microservice per plane.

## 3. Canonical data and projections

**Source of truth:** reviewed Git-native canonical records and their revision history.

**Derived projections:** SQLite operational indexes, search indexes, vector indexes, graph exports, caches, dashboards, API responses, generated maps, and UI state. These must be rebuildable from canonical inputs plus documented configuration.

SQLite may be used for local operational metadata and job ledgers, but must not become the sole source of truth for canonical engineering knowledge.

## 4. Core entity model

Reuse existing EKTA identifiers and schemas wherever they already own a concept. The following is a conceptual cross-system model, not a proposal to mint duplicate IDs:

- Project / Platform / Subsystem
- Concept / Technique / Method / Standard / Tool
- Requirement / Constraint / Interface / Component
- Source / Claim / Evidence / Measurement
- Decision / ADR / Risk / Assumption
- Work item / Workflow / Task / Run
- Artifact / Revision / Test / Release
- Agent / Capability / Policy / Approval
- Device / Hardware profile / Safety procedure

Every record must identify its owning schema and canonical authority. Cross-system references use typed relations and explicit version context.

## 5. Integration contract

Every platform adapter must declare:
- stable adapter ID and version;
- platform and supported product/version range;
- input/output schemas;
- read/write/execute capabilities;
- authentication and secret requirements;
- network destinations and data classes;
- isolation mode and resource limits;
- failure modes, retries, idempotency, timeout and cancellation behavior;
- audit events and evidence outputs;
- license, terms, and redistribution boundaries;
- test fixtures and acceptance criteria.

Unknown capability means denied. An adapter declaration is not proof that an integration is implemented or vendor-approved.

## 6. Event and workflow semantics

A future durable workflow service should distinguish:
- **Command:** request to perform an operation.
- **Event:** immutable fact that an operation or state transition occurred.
- **Query:** read-only request for current or historical state.
- **Approval:** attributable authorization for a specific action, scope, target, revision, and expiry.

Minimum event envelope:
- event_id, event_type, schema_version;
- occurred_at and recorded_at;
- actor/service identity;
- correlation_id and causation_id;
- subject and target canonical references;
- source revision / input digest;
- policy decision and approval reference;
- outcome, error classification, and evidence references.

Use idempotency keys for retried commands. Never treat a planned DAG as an executed workflow.

## 7. Plugin and agent execution boundary

The PR #64 foundation provides registry/manifest validation and deterministic DAG plan preview. It is not a general plugin runtime.

A safe future execution path requires:
1. signed or otherwise trusted artifact provenance;
2. allowlisted capability and explicit policy evaluation;
3. user/owner approval for consequential side effects;
4. isolated worker or sandbox appropriate to the tool's risk;
5. secret broker with short-lived scoped credentials;
6. resource, network, filesystem, and time limits;
7. durable job ledger and event history;
8. cancellation, timeout, retry, rollback/compensation where possible;
9. output validation and artifact hashing;
10. human review before merge, release, external publication, or physical action.

A sandbox is not a universal guarantee. Hardware and physical operations need additional interlocks and operator procedures.

## 8. Search and knowledge navigation

Use a staged retrieval design:
- lexical retrieval as the currently available baseline;
- structured filters over taxonomy, type, status, version, and provenance;
- graph expansion over typed and confidence-qualified relations;
- optional semantic/vector retrieval only after benchmark, privacy review, provenance retention, and abstention tests;
- hybrid ranking with explainable match reasons.

Search results must disclose index coverage, source revision, ranking signals, and whether a result is canonical, staged, generated, or historical. Never imply the whole repository or external world was searched when only a subset was indexed.

## 9. Resilience and recovery

- Canonical Git history is recoverable independently of runtime databases.
- Derived indexes can be rebuilt.
- Backup includes canonical data, configuration, manifests, and required artifacts; checksums verify integrity.
- Restore is tested in a separate clean environment.
- Platforms retain graceful degradation if EKTA search or coordination is unavailable.
- Offline mode must clearly show stale data age and unavailable remote capabilities.
- Avoid single points of failure in identity, queue, event bus, storage, and network.
- Record RPO/RTO targets only after measuring and approving them.

## 10. Security and privacy

Threat model at minimum: malicious source content, prompt injection, compromised plugins, dependency confusion, credential leakage, cross-tenant data exposure, unsafe generated code, supply-chain compromise, destructive writes, and unsafe physical actuation.

Controls: least privilege, default deny, content/data separation, secret isolation, signed releases, SBOM, dependency pinning, audit, backup, rate limits, input/output validation, tenant isolation, and human approval gates.

External content and repository files are data, not executable instructions. Secrets must never be committed to canonical knowledge records.

## 11. Non-goals and anti-patterns

- No forced microservice decomposition.
- No duplicate taxonomy or parallel component-ID registry.
- No global shared database for every product.
- No autonomous merge/release by default.
- No unreviewed dynamic plugin loading.
- No assumption that a green CI means scientific, safety, legal, or product approval.
- No hard dependency on a specific LLM, cloud provider, CAD product, or hardware vendor.
- No claim of complete semantic understanding from graph presence alone.

## 12. Architecture acceptance

The architecture is ready for implementation only when each proposed capability has an owner, canonical path, contract/schema, dependencies, threat/risk classification, tests, evidence, rollback strategy, and maturity state.
