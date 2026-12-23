# UCM Project Execution Control

**Document ID:** EKTA-UCM-PM-0001  
**Version:** 0.1.0  
**Baseline:** 2026-12-20  
**Status:** ACTIVE PLAN — implementation and verification are tracked independently  
**Repository:** https://github.com/metsam-mastem/EKTA  
**Workstream:** UCM v0.2 and subsequent runtime integration

## 1. Project objective

Deliver an offline-first, portable, source-grounded memory capability for EKTA that preserves project and conversation continuity across sessions, models, agents and devices. The system must reduce repeated context reconstruction without allowing stale, unrelated, private or unverified information to contaminate active work.

The deliverable is not a single database. It is a governed memory capability composed of canonical records, source preservation, context resolution, retrieval, temporal history, narrative projections, validation, lifecycle controls and integration adapters.

## 2. Scope

### Included
- Universal memory record model and versioned interchange.
- Deterministic local ingestion and source preservation.
- Conversation import from user-provided exports with coverage reporting.
- Session, episodic, semantic, procedural, prospective, project, organizational, temporal and archival memory classes.
- Orthogonal technical, financial, business, research, operational, learning, creative and rights domain stacks.
- Event-time and system-time tracking, checkpoints and consolidation cadence.
- Context Firewall for scope, authorization, relevance, freshness, conflict handling and context budgets.
- Narrative projection, decision history and historical replay.
- Integration with EKTA taxonomy, graph, search, Knowledge Intelligence, Project Continuity and agent orchestration.
- Local API/CLI, test harness, backup/restore and export/import.
- Privacy, retention, deletion, provenance and security controls.

### Excluded from initial release
- Automatic access to all ChatGPT account history or private attachments.
- Unrestricted cross-project retrieval.
- Automatic truth adjudication or irreversible semantic merges.
- Mandatory cloud database, hosted inference or paid API.
- Unreviewed third-party code vendoring.
- Public publication, production deployment or account-wide sync without separate approval.

## 3. Existing baseline (repository evidence)

| Capability | Repository evidence | Current status |
|---|---|---|
| UCM specification and schema | `docs/UCM/`, `schemas/ucm/`; PR #302 merged | EXISTS |
| Deterministic local runtime | `runtime/ekta_runtime/ucm.py`; PR #304 merged | IMPLEMENTED; current exact-head test rerun NOT RUN in this task |
| Runtime tests | `tests/test_ucm_runtime.py` | EXISTS; current execution NOT RUN |
| SQLite + FTS5 | Runtime module and reference schema | IMPLEMENTED in v0.1 scope |
| Narrative memory | `docs/UCM/NARRATIVE_MEMORY.md` on v0.2 branch | PROPOSED |
| Temporal capture | `docs/UCM/TEMPORAL_MEMORY.md` on v0.2 branch | PROPOSED |
| Memory/domain stacks | `docs/UCM/MEMORY_STACKS.md` on v0.2 branch | PROPOSED |
| Context Firewall | `docs/UCM/CONTEXT_FIREWALL.md` on v0.2 branch | PROPOSED |
| Consolidation and replay | `docs/UCM/CONSOLIDATION_REPLAY.md` on v0.2 branch | PROPOSED |
| Conversation archive synthesis | `docs/UCM/CONVERSATION_ARCHIVE/` | PARTIAL; not account-wide export |
| v0.2 specification increment | PR #342 | MERGED — specification/schema; runtime scope remains separate |

This table is a repository inspection snapshot, not a claim that the complete product is ready.

## 4. Work breakdown structure

| ID | Work package | Priority | Dependencies | Acceptance evidence |
|---|---|---:|---|---|
| UCM-PM-001 | Baseline reconciliation and ownership map | P0 | none | all existing UCM/DARBAST/Knowledge Intelligence/Continuity owners mapped |
| UCM-PM-002 | Freeze v0.2 record and temporal contracts | P0 | 001 | schema validation, examples, compatibility policy |
| UCM-PM-003 | Runtime v0.1 regression verification | P0 | 001 | focused tests and exact-head CI result |
| UCM-PM-004 | Temporal event storage and bitemporal queries | P0 | 002, 003 | migration tests, late-event and historical-state tests |
| UCM-PM-005 | Conversation import adapters | P1 | 002 | JSON/HTML fixtures, stable anchors, coverage ledger |
| UCM-PM-006 | Context Firewall retrieval service | P1 | 002, 004 | project isolation, relevance and authorization tests |
| UCM-PM-007 | Narrative generation/projection | P1 | 002, 004, 005 | every factual clause linked to canonical record IDs |
| UCM-PM-008 | Consolidation, conflict queue and replay | P1 | 004, 006, 007 | deterministic replay, idempotency, conflict preservation |
| UCM-PM-009 | EKTA adapters | P1 | 006, 008 | taxonomy/graph/search/RAG integration conformance |
| UCM-PM-010 | Privacy, retention, deletion and backup | P0 | 003, 005 | threat model, deletion propagation, restore evidence |
| UCM-PM-011 | Retrieval/effectiveness benchmark | P1 | 006, 007 | labelled test set and comparative metrics |
| UCM-PM-012 | Local workbench and cross-device export | P2 | 005–010 | offline test, portable export/import, Android/desktop QA |
| UCM-PM-013 | Release and interoperability package | P2 | 001–012 | conformance fixtures, migration docs, independent implementation test |

## 5. Milestones and exit gates

- **M0 — Baseline reconciled:** repository owners and existing code verified; duplicate subsystem risk removed.
- **M1 — Contract stable:** schemas, IDs, temporal semantics, privacy classes and migration policy reviewed.
- **M2 — Local core verified:** deterministic ingestion, raw preservation, idempotency, FTS and export pass on exact commit.
- **M3 — Temporal memory verified:** event ordering, bitemporal queries, late-arriving data and replay tests pass.
- **M4 — Context retrieval verified:** scoped retrieval, access control, source attribution and budget tests pass.
- **M5 — Conversation continuity verified:** user-supplied export imported with coverage accounting and private-data separation.
- **M6 — Integrated vertical slice verified:** one end-to-end project can ingest a conversation, recover context, cite evidence, record a decision and resume a task on a clean environment.
- **M7 — Release candidate:** backup/restore, security, performance, portability and documentation gates pass.

A milestone is not complete because a document exists. Each requires exact revision, test command, result and evidence link.

## 6. Dependency and integration map

- **UCM:** canonical memory envelope, ingestion, temporal records, provenance, versioning and interchange.
- **DARBAST:** context frames, meta-context, hypercontext, context resolution and freshness semantics.
- **Knowledge Intelligence:** retrieval orchestration, RAG evidence bundles and MCP boundary.
- **Project Continuity / UPDS:** project state, decisions, handoff, recovery and canonical repository navigation.
- **EKTA taxonomy and graph:** domain IDs, concept IDs and approved typed relations.
- **Plugin Orchestration / Agent Ecosystem:** bounded tool access, task execution and actor lineage.
- **Evidence governance:** source authority, verification state, test results and provenance.

No owner is replaced. Integration is performed through versioned adapters and stable IDs.

## 7. Execution and change-control protocol

1. Inspect current main, feature branch, PR, CI and changed paths before each implementation batch.
2. Preserve all existing work; changes are additive unless an approved migration explicitly says otherwise.
3. Use TDD for behavioral changes: write a failing test, implement the minimum, refactor, run focused tests and full suite.
4. Keep runtime data, personal chat payloads, credentials and private attachments outside public Git.
5. Pin external source revisions and review licenses before adoption.
6. Do not install dependencies, incur costs, publish externally or merge without the required explicit approval.
7. Record each operation as PASS, FAIL, NOT RUN or BLOCKED with evidence; no inferred PASS.
8. Update project state, decisions, evidence and session handoff after each delivery increment.

## 8. Required metrics

- Ingestion success and quarantine rates.
- Duplicate detection precision and false merge rate.
- Retrieval precision@k, recall@k and nDCG.
- Stale-memory retrieval rate.
- Unsupported-claim rate and citation coverage.
- Cross-project leakage rate (target: zero).
- Context tokens/bytes per accepted task.
- Time to recover project state after a cold start.
- Repeated-question and repeated-research reduction.
- Backup restore success and data-integrity verification.
- Cost per accepted task and local resource consumption.
- User correction rate and memory supersession latency.

Targets must be established from a baseline dataset; do not invent performance guarantees.

## 9. Definition of done

UCM is operationally complete for a declared release scope only when:
- contracts and migrations are versioned and validated;
- runtime paths are implemented and covered by tests;
- source and privacy boundaries are enforced;
- context retrieval is isolated, evidence-linked and benchmarked;
- temporal replay and narrative generation preserve historical distinctions;
- export/import and backup/restore are verified;
- clean-machine offline recovery is demonstrated;
- documentation matches exact implementation maturity;
- exact-head CI and security checks pass;
- open gaps and deferred features are published.

## 10. Current execution status

- Repository baseline inspection: PASS (GitHub file fetch and PR/branch inspection performed).
- UCM v0.1 code presence: PASS (runtime module and test file fetched).
- UCM v0.1 test execution in this task: NOT RUN.
- UCM v0.2 specification and schema increment: MERGED via PR #342; runtime implementation is tracked separately.
- UCM v0.2 schema validation: NOT RUN.
- UCM v0.2 runtime implementation: NOT IMPLEMENTED by the documentation/schema increment.
- UCM v0.2 specification merge: CONFIRMED; no claim that all v0.2 runtime capabilities are implemented.
- Full ChatGPT export/import: BLOCKED pending user-provided export and attachment scope.
- Merge/publication: NOT AUTHORIZED in this execution.

## 11. Next executable sequence

1. Implement migration-safe temporal event persistence and bitemporal queries.
2. Run the existing `tests/test_ucm_runtime.py` and repository CI against the exact PR head.
3. Add conformance tests for narrative and temporal schemas.
4. Implement the temporal event vertical slice with migration-safe SQLite changes.
5. Implement a bounded Context Firewall over existing UCM records and existing search services.
6. Add ChatGPT export ingestion with source coverage manifest.
7. Benchmark retrieval and cold-start recovery before claiming quality gains.


## 12. Execution update — 2026-12-23

This section supersedes earlier baseline statements where they conflict with the current repository state.

| Work item | Current repository evidence | Status |
|---|---|---|
| UCM v0.1 deterministic runtime | `runtime/ekta_runtime/ucm.py`, PR #304 | MERGED |
| UCM v0.2 narrative/temporal/context specifications | PR #342 and `docs/UCM/MEMORY_CONTEXT_ATLAS.md` | MERGED — specification only |
| Scoped ingestion metadata | `ingest_bytes(..., scope=...)` on UCM v0.3 branch | IMPLEMENTED; PR #441 merged |
| Project/tenant context isolation | `runtime/ekta_runtime/ucm_context.py` | IMPLEMENTED; PR #441 merged; exact-head CI PASS |
| Context package contract | `schemas/ucm/context-package.schema.json` | IMPLEMENTED IN PR #439 |
| Context CLI | `ekta-ucm context` | IMPLEMENTED IN PR #439 |
| Context regression tests | `tests/test_ucm_context_runtime.py` | PASS — 16 tests and 3 subtests on exact PR head |
| Dedicated UCM runtime workflow | `.github/workflows/ucm-runtime.yml` | ADDED; first execution requires workflow to exist on default branch |
| Temporal event persistence and bitemporal queries | No verified runtime implementation in this increment | NOT IMPLEMENTED |
| Narrative projection generator | Schema/specification exists; no verified runtime generator | NOT IMPLEMENTED |
| Conversation export importer and coverage ledger | User export not supplied; no verified importer in this increment | BLOCKED / NOT IMPLEMENTED |
| Vector/hybrid retrieval and benchmark corpus | Not implemented in this increment | NOT IMPLEMENTED |
| Authenticated user/role authorization | Caller-level authentication integration not implemented here | NOT IMPLEMENTED |
| UI, sync, backup/restore and commercial packaging | Not implemented in this increment | NOT IMPLEMENTED |


| First-push CI impact baseline | `.github/workflows/validate.yml` | FIXED and merged via PR #442; first-push impact step PASS |

Exact verification evidence:
- UCM Runtime Verification: PASS, 16 tests + 3 subtests — [workflow run 51205092873](https://github.com/metsam-mastem/EKTA/actions/runs/51205092873).
- Full repository validation: PASS — [workflow run 51205093137](https://github.com/metsam-mastem/EKTA/actions/runs/51205093137).
- Repository Intelligence Assessment: PASS — [workflow run 51205092951](https://github.com/metsam-mastem/EKTA/actions/runs/51205092951).
- First-push engineering impact baseline step after PR #442: PASS on push workflow run 51205473689; full push workflow completion is tracked separately.

PR #441 is merged. Focused UCM verification and full repository validation passed on exact PR head `1791bd05293cee5123f678a78a988faa00078ae6`; the merge commit is `e3864cd9c85e6473349b9785dd39b36ed072c710`. PR #442 separately fixed first-push impact-baseline handling. The v0.3 runtime is a scoped lexical context assembler, not yet a complete production memory platform or commercial release.

