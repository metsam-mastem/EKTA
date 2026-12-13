# Knowledge Intelligence Roadmap and Acceptance Criteria

**Document ID:** EKTA-KI-ROADMAP-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## Phase 0 — Architecture and repository alignment

Deliverables: RAG architecture, MCP client/server/gateway boundaries, RAG–MCP contract, security model, capability crosswalk and acceptance definitions.

Exit criteria: links valid; no duplicate canonical taxonomy, graph or plugin registry; existing subsystem statuses accurately represented.

## Phase 1 — Local lexical RAG MVP

Deliverables: source manifest and digest; safe Markdown/PDF/text extraction; extraction diagnostics; structure-aware chunks; SQLite FTS5 index; offline CLI/API; citation-ready evidence bundle.

Acceptance:
- 100% of indexed chunks trace to a source ID, revision/digest and locator.
- Index is rebuildable from pinned inputs and a versioned pipeline manifest.
- Access filtering is enforced before results enter model context.
- Golden-set retrieval metrics are reported with denominator and dataset revision.
- Citation locators resolve to the original source revision.
- Parser limits and malformed-input tests pass.

## Phase 2 — Embedding and hybrid retrieval

Deliverables: embedding adapter contract; local vector backend pilot; lexical/vector fusion; optional reranker; benchmark comparison.

Acceptance: improvement is demonstrated against Phase 1 on a frozen benchmark without access leakage; model/backend versions and resource costs are recorded; no vector backend becomes canonical storage.

## Phase 3 — Graph-aware retrieval

Deliverables: typed graph query adapter; bounded relation expansion; graph+lexical+vector retrieval; conflict and unresolved-edge reporting.

Acceptance: every graph-derived answer path carries edge provenance; traversal depth and result size are bounded; unresolved edges remain visible.

## Phase 4 — General MCP server

Deliverables: read-only tools/resources/prompts for search, evidence, concepts, graph and capability inspection; stdio first, then Streamable HTTP where justified.

Acceptance: protocol compatibility matrix; schema and conformance tests; deterministic discovery; authn/authz; per-tool grants; audit; timeout/cancellation/output limits; denial tests.

## Phase 5 — MCP client and gateway

Deliverables: server registry; client transport adapters; server identity/trust review; gateway routing, policy and observability; external integration adapters.

Acceptance: malicious server/tool fixtures are denied; no token passthrough; least-privilege scopes; origin and egress tests; reconnect and failure behavior; user-visible consent for data sharing.

## Phase 6 — Governed operations

Deliverables: approved mutating tools integrated with Plugin Orchestration, execution broker, evidence ledger and approval UI.

Acceptance: no mutation occurs without exact target, revision, capability grant and required approval; replay, cancellation, rollback or compensating-action behavior is tested; audit record is complete.

## Cross-phase quality gates

- Schema and identifier validation.
- Source/license/provenance validation.
- Security and privacy review.
- Unit, integration, contract and adversarial tests.
- Exact-head CI evidence.
- Retrieval and protocol benchmark evidence.
- Android/Termux compatibility tests before claiming mobile support.
- Operational resource and recovery tests.

No phase is PASS based on documentation alone. Until executable evidence exists, implementation and runtime acceptance remain NOT RUN or NOT IMPLEMENTED.
