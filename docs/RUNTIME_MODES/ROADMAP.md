# EKTA Runtime Modes — Implementation Roadmap

## Prioritization principles

Deliver reliable local knowledge operations before adding distributed execution. Reuse existing EKTA Runtime, JBR, Plugin Orchestration and Android Forge contracts. Avoid parallel registries and avoid buying hardware before measuring bottlenecks.

## Phase 0 — Baseline and contracts

**Deliverables**
- Runtime modes architecture and capability matrix.
- Explicit existing-vs-proposed implementation inventory.
- Provider adapter contract and data classification.
- Security and acceptance-test baseline.

**Exit criteria:** architecture reviewed; no duplicate control plane introduced; test environment recorded.

## Phase 1 — Offline Core

**Deliverables**
- Persistent local operational state.
- SQLite schema and migration strategy.
- FTS5 index builder and deterministic rebuild.
- Offline data behavior for key UI routes.
- Git-native backup and verified restore procedure.

**Exit criteria:** OFF-01 through OFF-06 and REC-01 pass on supported desktop platform.

## Phase 2 — Local Intelligence

**Deliverables**
- Local model provider adapter (Ollama or llama.cpp).
- Model inventory, health and resource reporting.
- Local embedding and vector retrieval.
- Source-grounded RAG with revision-aware citations.

**Exit criteria:** AI-01 and AI-02 pass with outbound network disabled; no cloud dependency.

## Phase 3 — Online Connectivity

**Deliverables**
- Approved web research adapters.
- GitHub and external API integrations with least-privilege scopes.
- Cloud AI provider registry.
- Cost, quota, data-egress and audit controls.

**Exit criteria:** online provider tests pass; restricted data egress is denied.

## Phase 4 — Remote Execution

**Deliverables**
- Persistent job ledger and event journal.
- Authenticated worker registration and lease.
- Execution broker with sandboxing, quotas and cancellation.
- Artifact/evidence collection.

**Exit criteria:** WORK-01 and negative security tests pass. No physical device control in this phase.

## Phase 5 — Hybrid Synchronization

**Deliverables**
- Append-only changeset journal.
- API-based sync and reconciliation.
- Conflict detection and review workflow.
- Idempotency, retry and recovery.

**Exit criteria:** SYNC-01 through SYNC-03 and REC-01 pass with conflict evidence preserved.

## Phase 6 — Mobile and packaging

**Deliverables**
- Termux compatibility assessment.
- Android launcher or native package only after runtime stability.
- Offline dependency bundle per supported OS/architecture.
- Installation, upgrade, rollback and uninstall procedures.

**Exit criteria:** device-specific mobile tests pass; packaging reproducible and signed where applicable.

## Phase 7 — Production deployment

**Deliverables**
- Authentication/authorization.
- TLS, reverse proxy and network policy.
- Rate limits, CSRF, quotas and audit.
- Backup encryption, retention and incident response.
- SBOM, dependency review and threat model.

**Exit criteria:** security review and deployment acceptance complete.

## Work ordering

Do not start remote worker execution before policy and sandbox foundations. Do not implement multi-node database replication by syncing SQLite files. Do not make a cloud AI provider mandatory. Do not expose Runtime publicly before authentication and authorization.
