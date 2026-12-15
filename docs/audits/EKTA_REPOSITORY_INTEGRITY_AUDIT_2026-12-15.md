# EKTA Repository Integrity Audit — 2026-12-15

**Audit baseline:** `c20673fef35e1ba5e38547124c2732620b2e73fc`  
**Default branch:** `main`  
**Audit type:** Read-only repository and GitHub metadata inspection  
**Status:** Findings recorded; remediation not yet represented as completed.

## Executive assessment

EKTA has a substantial local-first knowledge/runtime foundation and an active CI workflow. The inspected CI run `49559517070` completed successfully at commit `0cc04b2b8653cfcb8e4b6945d653b163a154dbfb`. This is evidence for that workflow execution and SHA only; it is not proof of production readiness, complete repository coverage, security assurance, or commercial readiness.

The repository is **not evidenced as ready for unrestricted public/commercial distribution or multi-tenant SaaS deployment**.

## Findings

| ID | Severity | Finding | Evidence / limitation | Required closure evidence |
|---|---|---|---|---|
| EKTA-AUD-001 | Critical / release gate | Repository license and content licensing are unresolved. | `LICENSE-STATUS.md` and commercialization checklist indicate no selected root license; code, knowledge content, submodules, model/data assets may have distinct terms. No legal opinion performed. | Approved license strategy; license and NOTICE inventory; provenance and redistribution review. |
| EKTA-AUD-002 | Critical for network/SaaS deployment | Authentication, route-level authorization and tenant isolation are not evidenced as complete. | Commercial checklist marks OAuth/session, API role enforcement and tenant isolation TODO. Local loopback restrictions and local secret/approval primitives do not establish SaaS authorization. | Route-by-route authorization matrix; negative tests; cross-tenant storage/search/cache/export tests; independent security review. |
| EKTA-AUD-003 | High | Search coverage is selective, not repository-wide. | `docs/REPOSITORY_COVERAGE.md` explicitly lists indexed roots and excluded/uncovered project/runtime/integration/orchestration/tests/scripts/examples content. | Generated coverage inventory, explicit exclusions, acceptance tests and UI terminology aligned to actual coverage. |
| EKTA-AUD-004 | High | Knowledge graph is a selective concept graph, not the complete EKTA ontology. | Same coverage contract states graph builder uses canonical concept records and does not automatically ingest specialist atlas documents or arbitrary project artifacts. | Typed node/edge coverage model, source provenance, duplicate/dangling/self-loop audits and measured completeness boundaries. |
| EKTA-AUD-005 | High | External artifact intake requires license, integrity and security gates before acquisition or execution. | Open PR #199 proposes SOURCE registry and artifact pipeline. It remains a draft; proposal content is not implementation or test evidence. | Review complete diff; schema/validator tests; immutable revision and checksum verification; archive safety tests; license/security approval. |
| EKTA-AUD-006 | High | Backup/restore and disaster recovery are not proven by a successful preview or code presence. | Commercial checklist marks automated backup and restore drill TODO; no independent restore evidence inspected. | Isolated restore drill, integrity checks, measured RPO/RTO and recovery report. |
| EKTA-AUD-007 | High | Governed knowledge publication lifecycle is not evidenced end-to-end. | Commercial checklist marks versioned review/write path TODO. | Draft → validate → review → approve → publish → version → supersede acceptance tests and audit trail. |
| EKTA-AUD-008 | Medium | Commercialization records contain stale baselines and inconsistent historical metrics. | Integration assessment records differing historical test totals/readiness estimates; evidence register calls for re-audit at exact current SHA. | Recompute metrics at a pinned SHA; document methodology; remove stale estimates or label them historical. |
| EKTA-AUD-009 | Medium | Project state documents can drift from repository state. | Inspected `docs/PROJECT_STATE.md` snapshot predates this audit baseline. | CI-generated state snapshot or a dated, SHA-bound manual status update. |

## Pull request disposition

### PR #199 — SOURCE registry foundation

- State: open; draft.
- Branch: `feat/source-registry-foundation`.
- Diff inspected: introduces artifact acquisition/offline policy, SOURCE registry, and pipeline architecture.
- Decision: **do not merge solely on the basis of the architecture proposal**. Review all changed files and commits, verify schemas and validators, ensure it reuses existing plugin/agent/engine registries, and require CI on the exact head SHA.
- Important: metadata registration must not imply artifact execution, license approval, offline readiness, or physical-device authorization.

### PR #7 — archived concept intake

- State: open; draft.
- Branch: `archive-intake/ekta-concepts-2026-11-23`.
- Diff inspected: contains a proposed concept record plus intake manifest and staging note. The manifest lists 15 intended records, but the inspected diff does not contain all 15 concept Markdown records.
- Decision: **keep blocked from canonical promotion** until all original records are supplied, SHA-256 verified, taxonomy/schema/provenance/license checked, and duplicate IDs/relationships resolved.
- Do not infer missing archive contents from the manifest.

## Additional repository governance finding

| EKTA-AUD-010 | High | Default branch protection is not enabled. | GitHub branch metadata for `main` reported `protected: false`; ruleset configuration was not independently inspected. | Enable branch protection/rulesets requiring PR review, exact-head CI checks, stale approval dismissal and restricted force-push/deletion; verify effective rules after configuration. |

## Verified CI evidence

Workflow run `49559517070` reports `completed / success` at head SHA `0cc04b2b8653cfcb8e4b6945d653b163a154dbfb`. The job includes dependency audit, documentation validation, schema/registry validators, runtime tests, integration/adapter tests, explorer checks, graph export and analytics generation.

This audit did not independently rerun the workflow or tests locally. The current default branch inspected for this audit is `c20673fef35e1ba5e38547124c2732620b2e73fc`; therefore the successful run above must not be presented as a test of this audit branch or any later commit.

## Remediation sequence

1. Resolve licensing/provenance policy before distributing code, content, models or datasets.
2. Establish deployment profiles: local-only, trusted LAN, single-tenant server, multi-tenant SaaS. Do not treat them as equivalent.
3. Close authentication/authorization and tenant-isolation gaps before network/SaaS exposure.
4. Turn repository coverage and graph scope into generated, SHA-bound metrics with explicit exclusions.
5. Review and test SOURCE PR #199; preserve existing registries and prohibit implicit execution.
6. Implement and prove backup/restore and governed knowledge publication.
7. Reconcile stale commercialization metrics and project-state snapshots.
8. Require exact-head CI and security evidence for each remediation PR.

## Audit limitations

- No production deployment or runtime environment was accessed.
- No penetration test was performed.
- No legal opinion or license grant was established.
- No local full test suite was executed in this audit session.
- The full contents of every repository file and every historical PR were not exhaustively reviewed.
- This document records observed evidence and bounded conclusions; it does not claim all repository defects have been discovered.

## Status vocabulary

- **CONFIRMED:** directly supported by inspected repository/GitHub evidence.
- **NOT RUN:** required test or operation was not executed.
- **BLOCKED:** closure depends on missing evidence, decision, source artifact or prerequisite.
- **PROPOSED:** recommended remediation, not implemented.
