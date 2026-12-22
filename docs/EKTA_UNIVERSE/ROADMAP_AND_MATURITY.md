# EKTA Universe — Roadmap, Maturity and Delivery Gates

**Document ID:** EKTA-UNIVERSE-ROADMAP-0001  
**Status:** PROPOSED — staged delivery plan  
**Date:** 2026-12-10

## 1. Delivery strategy

Deliver a dependable local-first product before expanding into a federated platform. Every phase ends with observable acceptance evidence. Parallel work is allowed only when ownership and file boundaries are explicit.

## 2. Maturity model

| State | Meaning | Minimum evidence |
|---|---|---|
| IDEA | Candidate, not yet scoped | Problem statement |
| PROPOSED | Designed, not implemented | Spec, owner, risks, dependencies |
| IMPLEMENTED | Code/docs exist | Exact revision and artifact |
| VERIFIED | Defined checks passed | Exact-head test/run evidence |
| ACCEPTED | Authorized for intended use | Human/domain approval |
| RELEASED | Published, versioned delivery | Release manifest and rollback |
| DEPRECATED | Still preserved but no longer preferred | Successor and migration path |
| SUPERSEDED | Replaced by an identified successor | Explicit lineage |
| BLOCKED | Cannot proceed due to a named blocker | Blocker owner and exit condition |
| NOT_RUN | Evidence has not been produced | Explicitly recorded gap |

Implementation, verification, acceptance, and release are separate axes. A document can be IMPLEMENTED while the capability remains NOT_RUN or unaccepted.

## 3. Phases

### Phase 0 — Baseline and preservation
- Reconcile main, open PRs, branches, issues, active work, continuity, and exact-head CI.
- Inventory canonical paths, identifiers, schemas, registries, relations, and ownership.
- Preserve all existing paths and records; classify duplicates as aliases/candidates, never auto-delete.
- Complete semantic review of known modified files and repository-wide reference coverage.
- Exit: reproducible baseline report, zero unexplained deletions, named blockers, current navigation.

### Phase 1 — Dependable local-first launch
- Clean-clone installation/startup and user onboarding.
- Lexical search and structured filters with transparent coverage.
- Canonical concept/source/evidence inspection and stable links.
- Tree, graph, map, timeline, and guided routes over existing data.
- Stage/draft/review/promotion boundaries; no direct uncontrolled canonical writes.
- Backup and independent restore drill.
- Exit: a new user completes find → understand → compare → stage → review → recover tasks on a clean environment.

### Phase 2 — Semantic integrity and comparison
- Typed edge coverage and endpoint validation.
- Claim/evidence/decision/requirement/test traceability.
- Alias and conflict-resolution workflow.
- Comparison workbench with units, assumptions, missing-value handling, and evidence.
- Search benchmarks and retrieval evaluation dataset.
- Exit: repeatable integrity and retrieval reports with known coverage and measured error rates.

### Phase 3 — Governed engineering workflows
- Durable work ledger and event model.
- Approval service, policy evaluation, idempotency, cancellation, audit, and rollback/compensation.
- Read-only adapters first; write adapters only after threat model and acceptance.
- CI, build, simulation, and test orchestration through isolated workers.
- Exit: a low-risk workflow can be planned, approved, executed, verified, audited, and recovered.

### Phase 4 — Federated platform integrations
- HES, PAPERFORGE, EID, JARYAN, EKTA Studio, HTH and other platforms connect via versioned contracts.
- Independent identity and tenant boundaries; explicit data sharing.
- Hardware/device registry and safe lab procedure integration.
- Exit: each platform can fail independently and integrations have contract tests and operational runbooks.

### Phase 5 — Intelligence and adaptive systems
- Optional semantic/hybrid retrieval with privacy and provenance.
- Agent planning with bounded tools and explicit approvals.
- Knowledge gap, contradiction, stale-source, and dependency suggestions.
- Human evaluation, abstention, model/provider replacement, and reproducibility.
- Exit: measured improvement over baseline without loss of traceability or safety.

### Phase 6 — Productization and ecosystem scale
- License and IP decisions, SBOM, signed reproducible releases.
- Installer/package strategy, supported platforms, telemetry/privacy policy.
- Support model, extension marketplace rules, version compatibility, deprecation policy.
- Production threat model, incident response, backup and recovery objectives.
- Exit: release and support obligations can be met independently of a chat session or one developer.

## 4. Workstream decomposition

| Workstream | Owner boundary | Primary outputs | Dependencies |
|---|---|---|---|
| Governance & continuity | Repository maintainers | State register, decisions, change policy | Phase 0 |
| Identity & semantics | Taxonomy/knowledge maintainers | IDs, aliases, relations, provenance | Phase 0 |
| Navigation & search | Runtime/workbench | Search, tree, graph, maps, coverage | Identity |
| Evidence & traceability | Research/quality | Claim/evidence/decision/test chain | Identity |
| Decision & comparison | Decision Lab | Criteria, units, trade-off reports | Evidence |
| Execution & orchestration | Runtime/DevOps | Job ledger, policy, worker, audit | Governance |
| Platform adapters | Each subsystem owner | Adapter manifests and contract tests | Execution contracts |
| Security & recovery | Security/operations | Threat model, restore, SBOM, runbooks | All phases |
| User experience | Product/workbench | Guided routes, onboarding, accessibility | Navigation |

## 5. Agile execution contract

Every work item must include:
- stable work ID or existing issue reference;
- problem and user outcome;
- scope and explicit non-goals;
- owning paths and paths not to touch;
- dependencies and conflict set;
- acceptance criteria;
- test/evidence plan;
- risk and rollback;
- maturity transition expected.

Parallel agents must not write the same file concurrently. Use separate branches or disjoint file ownership, then integrate through one reviewed branch. No merge is inferred from a green check alone.

## 6. Release gates

A release candidate must pass:
1. schema and identifier validation;
2. local-link and navigation integrity;
3. reference and traceability checks;
4. unit/runtime and frontend tests;
5. subsystem-specific VES/quality gates;
6. dependency/security/SBOM checks;
7. clean-clone startup;
8. backup integrity and separate restore drill;
9. documentation and migration review;
10. human product/security/domain approval.

Scientific, legal, safety, and hardware validation require qualified review beyond software CI.

## 7. KPIs

Establish baseline values before setting targets:
- task success and median time-to-find;
- search precision/recall on a curated evaluation set;
- canonical ID collisions and unresolved-reference count;
- evidence coverage and stale-source rate;
- orphan/unreachable records;
- comparison reproducibility;
- build/test success and flaky-test rate;
- workflow completion, retry, and rollback rates;
- restore success and measured recovery time;
- adapter compatibility and failure isolation;
- user onboarding completion and support burden.

## 8. Current known gates and blockers

- PR #64 is OPEN / DRAFT / NOT MERGED. Its exact PR-head CI is reported successful (204 runtime tests, 19 VES tests), but it must be reconciled against the newer mainline before merge. Plugin execution remains plan-only.
- PR #7 remains blocked by incomplete archive intake/provenance and canonical ID collision; do not merge as-is.
- PR #25 remains blocked by upstream ownership/license and supply-chain review; do not merge as-is.
- Repository license remains undecided; public visibility is not a reuse license.
- Clean-clone recovery and independent backup/restore remain unverified unless newer exact evidence supersedes the prior state.
- Semantic retrieval, full repository graph coverage, production multi-user isolation, and autonomous execution must not be claimed without new tests and evidence.

## 9. Definition of done

A task is done only when its code/documentation is on a named branch or main revision, exact tests and evidence are recorded, affected navigation and continuity are updated, risks and limitations are stated, and the next owner/action is clear. “Discussed”, “generated”, “planned”, and “CI green” are not interchangeable with “released”.
