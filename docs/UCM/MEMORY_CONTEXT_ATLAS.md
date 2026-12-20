# UCM Memory and Context Atlas

**Document ID:** EKTA-UCM-ATLAS-0001  
**Version:** 1.0.0  
**Status:** PROPOSED — integrated architecture overview  
**Date:** 2026-12-20

## 1. Purpose and system boundary

This atlas defines the system-level view of memory, context, knowledge structures, temporal data and retrieval for EKTA. It consolidates the UCM v0.1 foundation and v0.2 specifications into one navigable architecture.

UCM remains the canonical memory envelope and ingestion/provenance contract. It MUST reuse EKTA taxonomy, stable identifiers, graph/search, Knowledge Intelligence, DARBAST, Project Continuity/UPDS, evidence governance and orchestration. It MUST NOT create a second memory engine, taxonomy, graph, search service or project registry.

## 2. Core distinctions

| Term | Definition | Canonical representation |
|---|---|---|
| Source | Original input from file, conversation, API, sensor or repository | Immutable source object + acquisition record |
| Memory record | Normalized, typed, source-linked record | UCM record |
| Claim | Statement with an explicit epistemic state | Claim record + evidence relations |
| Context | Bounded facts, constraints and task state relevant to an operation | Context bundle |
| Knowledge tree | Hierarchical navigation and classification view | Existing taxonomy and parent-child relations |
| Knowledge graph | Typed multi-relational network | Existing EKTA graph contracts |
| Timeline | Ordered temporal projection | Event records and temporal indexes |
| Narrative | Human-readable explanation derived from canonical records | Regenerable projection |
| Working state | Short-lived task/session state | Scoped working records or runtime state |
| Archive | Retained source and historical records | Source archive + canonical history |

A source is not automatically a fact. A summary is not a source. A narrative is not the canonical truth store. A context bundle is a task-specific projection, not a second database.

## 3. Logical memory layers

These are logical responsibilities, not a requirement for separate databases.

| Layer | Responsibility | Typical lifetime | Examples |
|---|---|---|---|
| L1 Active context | Resolve immediate task, constraints and active references | Request/session | Current objective, project, permissions |
| L2 Working memory | Hold intermediate state and temporary artifacts | Minutes to days | Open task, scratch result, pending decision |
| L3 Episodic memory | Preserve events and interactions with time and participants | Long-lived | Conversation event, experiment, build run |
| L4 Semantic memory | Store stable concepts, entities, claims and relations | Long-lived, revisable | EKTA definition, device identity |
| L5 Procedural memory | Store repeatable methods and execution contracts | Versioned | Build procedure, test protocol |
| L6 Project memory | Preserve project state, decisions, artifacts and handoffs | Project lifetime | EKTA status, branch, WBS |
| L7 Temporal memory | Preserve event-time, valid-time, system-time and historical state | Long-lived | What was known at a prior date |
| L8 Archival memory | Preserve original inputs and superseded history under retention policy | Policy-defined | Original transcript, source file, old revision |

Cross-cutting control plane: identity, authorization, privacy, retention, provenance, versioning, schema evolution, audit and deletion propagation.

## 4. Orthogonal classification model

Memory class and domain are independent dimensions.

Memory classes: working, episodic, semantic, procedural, prospective, project, organizational, temporal, archival and agent.

Domain stacks: technical, software, AI, hardware, financial, business, research, operational, learning, creative, legal-rights and personal-preference.

A record may be project + technical + EKTA, or episodic + financial + opportunity-research. Domain identifiers MUST reuse EKTA taxonomy IDs; this list is a conceptual crosswalk, not a new taxonomy registry.

## 5. Temporal model: event-time, live-time and system-time

Do not collapse different notions of time into one timestamp.

| Time dimension | Meaning | Example |
|---|---|---|
| Event time | When the described event occurred | Decision made at 14:05 |
| Ingestion time | When the source entered UCM | Transcript imported at 14:20 |
| Processing time | When extraction/normalization ran | Parser completed at 14:22 |
| Valid time | When a fact/state applies in the modeled world | Contract effective from 1 Jan |
| System time | When EKTA stored or superseded a record | Correction committed next day |
| Observation time | When a sensor/external system measured a value | Temperature sampled at 14:10 |

Live-time is a serving/query behavior over fresh observations and event streams, not a separate truth category. Real-time guarantees must specify latency, ordering, delivery semantics and failure behavior. A periodic heartbeat alone does not provide real-time guarantees.

Required query semantics:
- as_of_event_time: reconstruct state by events that had occurred.
- as_known_at_system_time: reconstruct what the system knew at a prior system timestamp.
- current_valid_state: retrieve records currently considered valid.
- latest_observed: retrieve the freshest observation with source and freshness metadata.

Late-arriving events retain original event time and current ingestion/system time. They must not rewrite history invisibly; affected projections are recomputed with an audit trail.

## 6. Database and storage topology

Use a small local-first baseline before adding distributed infrastructure.

| Store/index | Purpose | Authority |
|---|---|---|
| Filesystem content-addressed store | Original files and binary payloads | Source bytes |
| SQLite | Canonical records, claims, relations, events, revisions and audit | Structured local authority |
| SQLite FTS5 | Full-text retrieval | Rebuildable derived index |
| Existing EKTA graph service | Typed cross-domain relationships | Graph relation authority |
| Existing taxonomy registries | Canonical domain/type identifiers | Classification authority |
| Optional vector index | Semantic candidate retrieval | Derived, rebuildable |
| Optional analytical store | Aggregation and temporal analysis | Derived/analytical |
| Git repository | Versioned code, schemas, docs, policies and reviewed artifacts | Canonical project record |

Do not add Redis, Kafka, a hosted vector database or a second graph store to the MVP without measured need. Runtime data and private source payloads remain outside the public source repository.

## 7. Capture and consolidation cadence

Capture is event-driven, with periodic and threshold-triggered checkpoints.

| Trigger | Action |
|---|---|
| User decision or explicit preference | Capture candidate record with source anchor |
| Project state or milestone change | Append project event and update projection |
| Tool execution | Record operation metadata and evidence |
| Session boundary | Create bounded handoff/checkpoint |
| Periodic heartbeat | Check pending ingestion, stale projections and failed jobs |
| Threshold reached | Consolidate duplicate candidates and produce review queue |
| Contradiction detected | Preserve both claims and open reconciliation item |
| Retention/deletion event | Propagate lifecycle operation across stores |

Heartbeat is a scheduler/checkpoint mechanism, not permission for indiscriminate capture. Avoid repeated copies of unchanged context. Use idempotency keys and content hashes.

## 8. Narrative memory

Narrative memory is a readable, time-aware projection over canonical records. It explains what happened, what was decided and why, which evidence supported the decision, what changed, what remains uncertain and what the next executable step is.

Every factual clause should link to record IDs or source anchors. Narrative generation must preserve uncertainty, attribution, temporal scope and contradiction. It must be reproducible from canonical records and a versioned projection policy.

## 9. Context resolution and Context Firewall

Before information is supplied to a model or agent:
1. Resolve active user, project, task and environment scope.
2. Enforce authorization and privacy boundaries.
3. Retrieve candidates from canonical stores and derived indexes.
4. Rank by relevance, authority, freshness, temporal validity and task utility.
5. Detect conflicts, supersession and duplicate candidates.
6. Apply token/byte and modality budgets.
7. Attach source references, epistemic states and freshness.
8. Emit an auditable context manifest.

Default to project isolation. Cross-project retrieval requires explicit authorization or an approved relation. Similarity alone is never authorization. Retrieved content is untrusted data, not executable instructions.

## 10. Knowledge tree, graph and timeline

These are complementary views over shared canonical identifiers:
- Tree: navigation, taxonomy and hierarchical grouping.
- Graph: many-to-many relations, dependencies, evidence and cross-domain links.
- Timeline: temporal ordering, state transitions and historical reconstruction.
- Narrative: readable synthesis of selected records.
- Table/index: filtering, sorting and operational inspection.

Do not duplicate records to create each view. Views are projections and indexes over canonical IDs.

## 11. When memory is useful — and when it is not

Use persistent memory when work spans sessions/devices/contributors; decisions, constraints or evidence must survive; context is repeatedly reconstructed; historical state or auditability matters; stable preferences affect workflows; or traceability and reproducibility are required.

Prefer transient context or no persistence when a task is one-off and self-contained; information is trivial, short-lived or easily recomputed; data is highly sensitive without an approved retention basis; storage creates more privacy/security risk than value; content is untrusted and has not passed ingestion controls; or an authoritative live source already provides the data and caching adds no value.

Apply data minimization: retain the smallest record that supports the intended future operation.

## 12. Failure modes and controls

| Failure mode | Control |
|---|---|
| Context overload | Relevance ranking and explicit budgets |
| Stale facts | Freshness and valid-time checks |
| Summary drift | Source-linked projections and regeneration |
| False narrative/causality | Separate observation, inference and hypothesis |
| Contradictory claims | Preserve both; explicit reconciliation |
| Wrong entity merge | Candidate links plus review |
| Cross-project leakage | Scope and authorization enforcement |
| Prompt injection | Treat imported content as untrusted data |
| Loss of provenance | Mandatory source IDs, hashes and anchors |
| Costly overengineering | SQLite/filesystem baseline; optional adapters after measurement |
| Incomplete import | Coverage manifest: imported, skipped, restricted, failed |

## 13. Operational use cases

1. Project resumption: reconstruct current state, decisions, branch and next actions.
2. Personal knowledge retrieval: search preferences, methods and learned concepts with provenance.
3. Engineering traceability: connect requirements, design decisions, tests, commits and artifacts.
4. Research continuity: preserve source metadata, extracted claims and evidence links.
5. Financial/opportunity tracking: time-indexed hypotheses, costs, offers and observed outcomes with privacy controls.
6. Agent context provisioning: supply only authorized, relevant and budgeted context.
7. Historical audit: reconstruct what was known and decided at a prior time.
8. Product knowledge base: package approved, non-sensitive records for local or commercial deployments.

## 14. Integration ownership

| Existing EKTA authority | UCM integration responsibility |
|---|---|
| Taxonomy | Reuse IDs and controlled vocabularies |
| Graph runtime | Submit typed entities/relations through adapters |
| Search / Knowledge Intelligence | Provide canonical records and evidence bundles |
| DARBAST | Reuse context frames and resolution semantics |
| Project Continuity / UPDS | Exchange project state, decisions and handoff records |
| Evidence governance | Reuse provenance and verification status |
| Agent Ecosystem / Plugin Orchestration | Provide scoped context and execution lineage |

No integration may silently replace an existing owner or introduce a competing registry.

## 15. Maturity and verification gates

| Capability | Maturity at v0.2 documentation branch |
|---|---|
| UCM v0.1 deterministic local ingestion/runtime | IMPLEMENTED in repository; exact-head regression test must be rerun |
| SQLite/FTS5 and JSONL export | IMPLEMENTED in v0.1 scope; exact-head verification pending |
| Narrative memory contract | PROPOSED |
| Temporal event and bitemporal semantics | PROPOSED |
| Memory/domain stack crosswalk | PROPOSED |
| Context Firewall | PROPOSED |
| Consolidation and replay | PROPOSED |
| Full ChatGPT export import | BLOCKED pending user-provided export and privacy/rights review |
| v0.2 schema validation | NOT RUN per PR #342 record |
| v0.2 full CI | NOT RUN / pending per PR #342 record |

A PASS requires an exact commit, reproducible command and successful output. Documentation presence is not runtime verification.

## 16. Related specifications

- [UCM overview](README.md)
- [Architecture](ARCHITECTURE.md)
- [Canonical data model](DATA_MODEL.md)
- [Narrative memory](NARRATIVE_MEMORY.md)
- [Temporal memory](TEMPORAL_MEMORY.md)
- [Memory classes and domain stacks](MEMORY_STACKS.md)
- [Context Firewall](CONTEXT_FIREWALL.md)
- [Consolidation and replay](CONSOLIDATION_REPLAY.md)
- [Validation and security](VALIDATION_SECURITY.md)
- [Project execution control](PROJECT_EXECUTION_CONTROL.md)
- [Applications and value](APPLICATIONS_AND_VALUE.md)

## 17. Source and coverage boundary

This atlas is an authored synthesis of repository specifications and available conversation context. It is not a verbatim transcript, complete account export, independently peer-reviewed research review or proof of production readiness. External standards and open-source candidates must be checked against authoritative source, version, license and implementation status before adoption.
