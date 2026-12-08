# EKTA Live Repository State — 2026-12-09

**Snapshot:** 2026-12-09  
**Canonical repository:** https://github.com/metsam-mastem/EKTA  
**Default branch:** `main`  
**Observed main SHA:** `29fe5517049c9b2d33ef11cf8d67baa9c3586b1b`  
**Working integration branch:** `architecture/unified-control-plane-2026-12-08`

This is a dated additive state snapshot. It does not rewrite or supersede earlier historical state documents; later verified snapshots should be added or explicitly supersede this record.

## 1. Repository integrity

The unified-architecture PR #43 was opened against main. At its initial architecture baseline comparison, the base tree contained 411 paths and the proposed tree contained 417 paths: six added paths and zero deleted paths. The initial PR head passed GitHub Actions run #782 (workflow job `docs-and-runtime`), including documentation, EID, VEL, USDO, orchestration, engineering organization, UPDS, continuity, ECPS, unit/runtime, VES, frontend and graph-export checks.

Subsequent commits on the same PR branch add traceability contract tests, schemas and validation/documentation. Their final CI result must be checked against the exact current branch head; the earlier run #782 is not evidence for later commits.

## 2. Active pull requests observed

- PR #43 — unified architecture and integration map: open/draft; this branch is its head.
- PR #39 — JARYAN OS computational-universe foundation: open/draft; separate scope, no automatic merge.
- PR #25 — 3DCAP capture/reconstruction integration: open/draft; upstream ownership/license/supply-chain review remains a gate.
- PR #7 — concept-series archive intake: open/draft; known stable-ID collision and incomplete source transfer remain blockers.

Open PR status can change. Refresh GitHub before making merge or dependency decisions.

## 3. Current architecture and coverage

- Canonical taxonomy axes remain separate: territory, domain, layer, knowledge type and concept relation.
- Generic lexical search is selective; it is not repository-wide semantic search.
- The typed concept graph is generated from canonical concept records and is not a complete graph of all project artifacts.
- Existing specialist subsystems retain their own schemas, tests and authority boundaries.
- The repository-wide license decision remains unresolved in the observed main state.
- Clean-clone recovery, independent restore, production security hardening and semantic retrieval evaluation are not established by the architecture PR.

## 4. New traceability contract proposal

The architecture PR adds proposed record families:
- Claims: `EKTA-CLM-NNNNNN`
- Evidence events: `EKTA-EVD-NNNNNN`
- Traceability links: `EKTA-TRC-NNNNNN`

These namespaces are additive proposals. The schemas do not imply that a complete repository-wide inventory or referential-integrity scan has been implemented. Do not mint IDs until collision checks have run against the full repository.

## 5. Next gates

1. Exact-head CI for PR #43 after traceability additions.
2. Repository-wide ID collision scan and source registry reconciliation.
3. Read-only traceability coverage inventory before creating canonical claim/evidence/link records.
4. Clean-clone recovery and independent backup/restore drill.
5. Runtime threat model, authorization/audit design and release/license gates.

## 6. Evidence discipline

Statuses in this file describe observed repository facts at the snapshot date. A previous CI run must never be reused as evidence for a later commit. Every PASS claim must identify the exact SHA and run.
