# AIPEA — Implementation Roadmap and Acceptance Gates

**Document ID:** EKTA-AIPEA-ROADMAP-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — no runtime implementation claimed

## 1. Delivery sequence

| Phase | Deliverable | Acceptance evidence | State |
|---|---|---|---|
| P0 | Atlas, crosswalk, capability registry, source register | Links, JSON/schema validation, review | PROPOSED |
| P1 | Normalized component manifests and source/license metadata | Registry validation, unique-ID scan, provenance checks | NOT RUN |
| P2 | Read-only model adapter, local MCP adapter and tool registry | Contract tests, local integration tests, trace/audit fixtures | NOT RUN |
| P3 | Existing lexical search plus optional local vector and graph adapters | Retrieval benchmark and citation checks | NOT RUN |
| P4 | Principal/scopes, approval gate, sandbox and audit event | Deny-by-default, isolation and threat tests | NOT RUN |
| P5 | Correlated traces, golden dataset and regression evaluator | Reproducible evaluation report and CI artifact | NOT RUN |
| P6 | Responsive chat/workspace, file intake, project context and CLI | UI, accessibility, RTL/LTR and offline tests | NOT RUN |
| P7 | Usage ledger, tenant/entitlement model, packaging and billing adapter | Idempotency, reconciliation and isolation tests | NOT RUN |

## 2. Recommended first vertical slice
Build a local-only, read-only AI knowledge assistant over a pinned EKTA source snapshot:
1. Load approved Markdown/YAML/JSON through existing repository runtime interfaces.
2. Preserve source path, Git revision, content hash and access classification.
3. Query existing deterministic lexical search.
4. Optionally add one local vector backend behind an adapter only if evaluation demonstrates a measurable gap.
5. Retrieve typed graph neighbors when relationship context is needed.
6. Assemble a bounded context bundle with source locators and token budget.
7. Invoke a configured local model adapter; no remote egress in offline mode.
8. Return answer, citations, retrieval trace and abstention when evidence is insufficient.
9. Expose read-only search/explain tools through a local MCP server.
10. Record trace metadata without raw sensitive prompt logging by default.

## 3. Test matrix
- Registry: JSON parse, schema validation, unique IDs, valid owner links.
- Sources: URL, revision, license and integrity metadata.
- API/SDK: compatibility, error mapping, timeouts and idempotency.
- MCP: discovery, schema validation, denied tool, cancellation and protocol compatibility.
- Retrieval: Recall@k, Precision@k, MRR/nDCG, freshness and ACL filtering.
- Generation: citation correctness, groundedness, abstention and contradiction handling.
- Security: direct/indirect prompt injection, secret leakage, tool poisoning and scope escalation.
- Sandbox: filesystem/network boundaries, resource limits and process termination.
- Observability: trace correlation, cardinality, redaction and audit completeness.
- Evaluation: pinned dataset, model, prompt, parameters, evaluator and report.
- UX: keyboard navigation, Persian RTL, English LTR, responsive/mobile and offline.
- Operations: reproducible build, rollback, backup/restore and migration.
- Commercial: metering idempotency, quota enforcement, invoice reconciliation and tenant isolation.

## 4. Cost-aware implementation order
Reuse EKTA capabilities and local tools first. Use SQLite/FTS5 and existing lexical search as baseline. Add a vector database only when retrieval evaluation shows a measurable gap. Avoid Kubernetes, message brokers, multiple databases or hosted observability for the first slice unless measured requirements demand them.

Use a model gateway only when multiple providers, credential centralization, fallback, quotas or cost attribution justify it.

## 5. Definition of done
A phase is complete only when code or artifacts exist at a recorded commit; schemas and links validate; tests run on the identified revision; results and environment are recorded; failures and limitations are visible; and no status is promoted from documentation alone.

No merge, deployment, publication, purchase or external account mutation occurs without approval.

## 6. Current execution record
- Repository discovery: completed; metsam-mastem/EKTA, default branch main.
- Existing AI Systems, RAG, Knowledge Intelligence, UCM, graph/vector, Engineering Fabric and Studio documents: inspected.
- Integration branch: docs/ai-platform-engineering-atlas-2026-12-20.
- Runtime implementation: NOT RUN.
- Test execution: NOT RUN.
- Merge, pull request and deployment: NOT performed.
