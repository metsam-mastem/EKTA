# EKTA Commercial Remediation Plan

Document ID: EKTA-COMM-REMEDIATION-2026-12-11
- Status: PROPOSED
- Applies to: Commercial productization workstream
- Governing rules: `AGENTS.md`, `GOVERNANCE.md`, TEIR, evidence-state vocabulary.
- Release target: no date committed until scope, staffing and test evidence are established.

## Priority and sequencing

| Priority | Work package | Required outputs | Exit criteria | State |
|---|---|---|---|---|
| P0 | Legal and product boundary | Code/content licensing decision, third-party inventory, first customer workflow definition | Rights and intended product scope reviewed | BLOCKED |
| P0 | Identity and authorization | Identity/session model, permission matrix, route-level enforcement, audit events | Positive and negative tests pass on exact SHA | BLOCKED |
| P0 | Tenant/data boundary | Tenant-owned/shared data classification, storage and search isolation | Cross-tenant read/write denial suite passes | BLOCKED |
| P0 | Knowledge publishing | Draft/validate/review/approve/publish state machine | Unauthorized and invalid publication tests fail closed | BLOCKED |
| P1 | Deployment and recovery | Installer, migrations, health checks, backup/restore, runbooks | Clean install and restore drill pass | NOT RUN |
| P1 | Security CI | Required checks, dependency/secret scanning, action pinning, branch protection | Required CI and policy evidence available | NOT RUN |
| P1 | Commercial controls | Entitlements, metering, plan limits, invoice/license model | Usage and entitlement tests pass | BLOCKED |
| P1 | Support readiness | Customer docs, incident workflow, support policy and SLA | Operational rehearsal complete | NOT RUN |
| P2 | Pilot product | One vertical workflow, import/search/decision/evidence/export | Acceptance tests and customer sign-off | NOT RUN |
| P2 | Market validation | 3–5 paid pilots, usage and cost measurements | Willingness-to-pay and unit economics reviewed | NOT RUN |

## Work package details

### WP-01 — Legal and source rights
- Select and approve the software license.
- Separate code licensing from knowledge/content licensing.
- Inventory third-party packages, submodules, datasets, images and documentation.
- Record source URL, author/owner, version, license, permitted use and attribution obligations.
- Review contributor ownership and contribution policy.
- Draft and review ToS, Privacy Policy, EULA, DPA and customer SLA for target jurisdictions.
- Do not redistribute content with unknown or incompatible rights.

### WP-02 — Identity and authorization
- Define user, organization, tenant, service identity and agent identity.
- Define roles and permissions as explicit capabilities.
- Build a route-to-permission inventory for all read/write/admin endpoints.
- Enforce authorization server-side and deny by default.
- Test object-level access, tenant context, privilege escalation, session expiry/revocation and CSRF where applicable.
- Audit security-sensitive actions without logging secrets or sensitive payloads.

### WP-03 — Tenant and data isolation
- Classify each data class: tenant-owned, user-owned, shared canonical, public, derived, secret or audit.
- Define the authority and write policy for shared canonical knowledge.
- Enforce tenant scope in repositories, query builders, search, graph projections, caches, exports, background jobs and backups.
- Add adversarial tests using two or more tenants and distinct identities.
- Verify that errors, metrics and logs do not disclose cross-tenant data.

### WP-04 — Governed knowledge lifecycle
- Define candidate, validated, reviewed, approved, published, superseded and withdrawn states.
- Require provenance and rights metadata before publication.
- Validate schemas, stable IDs, relationships and source revisions.
- Preserve immutable revision history and explicit supersession mappings.
- Require permission and approval for canonical writes.
- Provide export and rollback semantics.

### WP-05 — Operations and recovery
- Produce reproducible installation and configuration.
- Version migrations and define rollback/forward-recovery rules.
- Define RPO/RTO from actual customer requirements.
- Back up all required data classes and encryption keys with documented custody.
- Run restore drills in isolated environments and verify checksums and application-level integrity.
- Add structured logs, metrics, tracing, health/readiness endpoints and incident runbooks.
- Produce SBOM and signed release artifacts.

### WP-06 — Commercial controls
- Define plan, entitlement, quota and metering schemas.
- Track model/provider cost per operation and tenant.
- Enforce quotas at server-side boundaries.
- Define billing lifecycle, invoices, refunds, cancellation and delinquency behavior.
- For on-prem/offline licensing, define signature verification, expiry, clock rollback and revocation constraints.
- Do not make payment processing a prerequisite for an initial manually invoiced pilot if a controlled contract process is sufficient.

### WP-07 — Pilot and unit economics
- Select one engineering team and one high-frequency workflow.
- Capture baseline time, error/rework rate and information retrieval effort.
- Deliver a bounded pilot with synthetic or approved low-risk data until security gates permit more.
- Record active users, successful workflows, support time, infrastructure cost and model cost.
- Obtain paid commitment or explicit willingness-to-pay evidence.
- Calculate gross margin and cost-to-serve before scaling.

## Release gate protocol

For each control record:
- control ID and requirement;
- exact commit SHA and artifact version;
- test command and environment;
- raw output or immutable evidence link;
- reviewer and timestamp;
- status: PASS, FAIL, NOT RUN or BLOCKED;
- linked finding and remediation commit.

A gate passes only when the evidence is reproducible and applies to the exact candidate release. Documentation presence alone is not a pass.

## Explicit non-goals for the first commercial wedge

- Autonomous write access to canonical knowledge.
- Unrestricted external connector execution.
- Cross-customer shared authoring.
- Regulated or safety-critical automated decisions.
- Broad marketplace or plugin execution.
- Multi-service decomposition without measured need.

## TEIR loop

1. Test the current exact revision.
2. Evaluate outputs against acceptance criteria.
3. Identify deviations and classify severity.
4. Correct the smallest responsible boundary.
5. Retest the corrected revision.
6. Re-evaluate and attach evidence.

No task is closed solely because code or documentation was added.


## 7. Mainline reconciliation — 2026-12-11

- PR #94 CI hardening is merged; exact PR-head EKTA validation and CESA Rust validation both completed successfully. This closes the repository CI-hardening implementation item, but not branch protection, code scanning, secret scanning, action SHA pinning, independent application security review or runtime authorization tests.
- PR #93 Engineering Fabric and PR #108 EDPA are merged; architecture/documentation presence does not imply runtime capability.
- PR #111 Engineering Guide operating model is merged; the agent ecosystem remains NOT ENABLED until registry/runtime evidence proves otherwise.
- PR #7 remains blocked on incomplete archive transfer, provenance/license review and canonical ID collision.
- PR #95's original branch is stale relative to current main; this reconciliation PR carries the commercial artifacts onto a current-main branch.

The original priorities remain valid. Re-evaluate only after collecting exact-commit evidence for the corresponding gate.
