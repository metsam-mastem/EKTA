# 13 — Roadmap and Acceptance Criteria
**Baseline:** 2026-12-15 · **Atlas:** 0.1.0

| Stage | Deliverable | Acceptance evidence | Status |
|---|---|---|---|
| A0 | Reference atlas and diagrams | Cross-linked docs, sources, SVGs, schema | PROPOSED pending CI |
| A1 | Provider-neutral model contract | JSON Schema, adapter interface/tests | NOT IMPLEMENTED |
| A2 | Local/remote model adapter | Mocked and live conformance | NOT IMPLEMENTED |
| A3 | Session/context service | Persistence, isolation, retention tests | NOT IMPLEMENTED |
| A4 | Tool broker and policy gate | Schema, authorization, audit, sandbox tests | NOT IMPLEMENTED |
| A5 | Knowledge retrieval integration | FTS/RAG evidence and citation tests | NOT IMPLEMENTED |
| A6 | Evaluation and telemetry | Golden set, metrics, regression report | NOT IMPLEMENTED |
| A7 | Multimodal workflows | Media pipelines and QA | NOT IMPLEMENTED |
| A8 | Hybrid model routing | Data-egress and provider tests | NOT IMPLEMENTED |
| A9 | Distributed scale-out | Load, failure, cost and recovery evidence | NOT IMPLEMENTED |

## Atlas definition of done
- [ ] Scope, status, definitions and links in every chapter.
- [ ] Vendor claims grounded in official documentation.
- [ ] Diagrams editable and accessible.
- [ ] Catalog validates against schema.
- [ ] No duplicate canonical taxonomy or subsystem authority.
- [ ] External assets have rights/provenance metadata.
- [ ] Links and schemas checked.
- [ ] CI run against exact PR head.
- [ ] Proposed architecture remains distinct from implemented runtime.

## Next priorities
1. Define provider-neutral model request/response schema and adapter conformance tests.
2. Implement one local-first model gateway only after inspecting current EKTA runtime contracts.
3. Reuse session, orchestration, RAG and plugin foundations.
4. Add a read-only tool broker with explicit grants.
5. Establish quality/cost baseline before adding providers.
6. Build a static atlas view only after docs/navigation stabilize.

## Limitations
This first package is documentation and visual reference. No model is deployed, no agent runtime enabled, no media pipeline executed and no benchmark claimed.
