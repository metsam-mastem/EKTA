# EKTA Commercial Adjudication Report

Document ID: EKTA-COMM-ADJ-2026-12-11
- Assessment date: 2026-12-11
- Repository: https://github.com/metsam-mastem/EKTA
- Assessment branch: `audit/commercial-adjudication-2026-12-11`
- Base: `main` (PR #93 records base SHA `e60de6ac69fba5d70cd4d0752e6d2dd4e0806deb`; verify exact base again at PR review)
- Assessment type: repository-evidence review; not a penetration test, legal opinion, financial audit, production certification, or market validation.
- Status: `RESEARCHED`; conclusions below are evidence-scoped and must not be promoted to `VERIFIED` without the listed tests.

## 1. Executive determination

**Commercial release decision: NO-GO for general availability; GO for controlled internal engineering and a bounded, non-production design-partner discovery phase.**

The repository contains substantial engineering knowledge architecture and runtime foundations. The inspected commercialization records explicitly state that their source baseline is stale (`01dcfb4`) and that historical test totals and readiness percentages are not current metrics. The current repository evidence does not establish a production-ready commercial service.

This is not a rejection of EKTA's architecture or long-term product direction. It is a rejection of an unsupported claim of general-availability readiness.

### Determinations

| Area | Determination | Evidence state |
|---|---|---|
| Product identity | A coherent engineering knowledge-to-execution proposition exists in README and architecture docs; initial paid use case is not yet validated | RESEARCHED |
| Core architecture | Modular Monolith and subsystem-owned authority are documented; architecture fitness at production load is not established | RESEARCHED |
| Knowledge integrity | Schemas, taxonomy, evidence and provenance concepts exist; end-to-end coverage and editorial quality are not established | NOT RUN |
| Security | PR #94 proposes CI hardening; CI results, branch protection, code scanning and independent security review are not evidenced here | BLOCKED / NOT RUN |
| Identity and authorization | Commercial checklist records OAuth/session and API authorization as TODO | BLOCKED |
| Tenant isolation | Commercial checklist records data isolation as TODO; no cross-tenant negative test evidence inspected | BLOCKED |
| Legal and licensing | Root README states repository license has not been selected; content/IP rights and customer legal terms remain open | BLOCKED |
| Deployment and recovery | Commercial checklist records deployment, migrations, backup and restore as TODO | BLOCKED |
| Billing and entitlements | Commercial checklist records plans, API entitlements and payment/invoicing as TODO | BLOCKED |
| AI and agent execution | Architecture describes capabilities and controls; governed production execution is not proven by this assessment | NOT RUN |
| Customer support and SLA | Commercial checklist records these as TODO | BLOCKED |
| Market demand and unit economics | No paid-pilot, retention, CAC, gross-margin or willingness-to-pay evidence inspected | NOT RUN |

## 2. Scope and method

Reviewed repository evidence through the connected GitHub integration:
- `AGENTS.md` and root `README.md`;
- `docs/COMMERCIALIZATION/README.md`;
- `EKTA_Checklist.csv`, `EKTA_Gap_Matrix.csv`, `EKTA_Risk_Register.csv`;
- `INTEGRATION_ASSESSMENT.md`;
- open PR metadata for #7, #93 and #94.

This was a bounded document and repository-state review. It did not execute repository tests, inspect every source file, run a dependency scan, access GitHub security settings, test a deployed environment, or verify customer operations. See the evidence register for exact scope and limitations.

Repository operating rules in `AGENTS.md` govern this work: additive changes, feature branch and PR, preservation of canonical IDs and open work, and no completion claims without exact evidence.

## 3. Material corrections to historical commercialization claims

The commercial README explicitly identifies source baseline `01dcfb4` (2026-12-09) as stale relative to current `main`. It further says historical test counts, validator results, API observations and maturity estimates must not be reused as current facts without rerunning the corresponding checks at an exact commit SHA.

The integration assessment records inconsistent historical totals (192, 212 and 219 tests), inconsistent readiness estimates (30–35% and approximately 45%), and inconsistent effort estimates (4–7 and 5–9 months). These are unresolved source discrepancies. They are not averaged, selected, or represented as current metrics in this adjudication.

The gap matrix's 0–3 maturity values and checklist TODO values are treated as source-register entries, not as a fresh code audit. They require reconciliation against current implementation and test evidence.

## 4. Findings

### F-01 — Legal and licensing readiness is blocked
Severity: CRITICAL for commercial distribution.
Evidence: root README says repository license is not selected; commercialization checklist records code/content license separation, contributor terms, third-party rights, ToS, Privacy Policy, EULA, DPA, SLA and ownership registration as TODO.
Required closure: approved code license; content licensing policy and provenance; third-party/submodule inventory; contributor agreement policy; reviewed customer terms and privacy documents. Obtain qualified legal review for target jurisdictions.
Status: BLOCKED.

### F-02 — Authentication and authorization are not demonstrated
Severity: CRITICAL for hosted multi-user service.
Evidence: commercialization checklist records OAuth/session security and API-level role/permission enforcement as TODO.
Required closure: threat model, identity/session implementation, route-by-route authorization matrix, negative tests for every protected operation, secure defaults, session revocation and audit events.
Status: BLOCKED.

### F-03 — Tenant isolation is not demonstrated
Severity: CRITICAL for SaaS.
Evidence: commercialization checklist records tenant data separation as TODO. Integration assessment explicitly warns that tenant-scoped identity with shared canonical knowledge is not sufficient proof of SaaS data isolation.
Required closure: define tenant-owned versus shared canonical data; enforce tenant context at storage and service boundaries; add cross-tenant read/write denial tests, object-level authorization tests and isolation tests for caches, search indexes, exports, logs and backups.
Status: BLOCKED.

### F-04 — Deployment and disaster recovery are not demonstrated
Severity: HIGH.
Evidence: checklist records container/health checks, TLS proxy, versioned migrations, automated backup and successful restore, observability, SBOM, and signed release artifact as TODO.
Required closure: reproducible install, migration/rollback strategy, backup scope, restore drill with checksums, recovery objectives, monitoring and release provenance.
Status: BLOCKED.

### F-05 — Commercial monetization controls are not demonstrated
Severity: HIGH.
Evidence: checklist records plan/entitlement API, payment/invoicing and offline on-prem license as TODO.
Required closure: entitlement model, usage metering, billing reconciliation, subscription lifecycle, cancellation/refund handling, invoice records, quota enforcement and offline license threat model.
Status: BLOCKED.

### F-06 — Canonical knowledge publishing requires an evidenced governance path
Severity: HIGH.
Evidence: checklist records reviewed/versioned knowledge write path as TODO; repository governance requires preserving canonical IDs, source provenance and review status.
Required closure: draft → validate → review → approve → publish workflow; immutable revision history; provenance and license checks; rollback/supersession semantics; role enforcement and audit log.
Status: BLOCKED pending implementation evidence.

### F-07 — Security CI hardening is proposed but not yet verified
Severity: HIGH.
Evidence: PR #94 reports least-privilege Actions permissions, checkout credential persistence disabled, job timeouts and Python dependency audit. Its description says CI execution is pending and branch protection/security alerts were not administered or read through the connection.
Required closure: inspect PR checks at exact head; remediate dependency findings; verify Actions permissions and pinned third-party actions; configure required branch protections and security alerts; independent application security review.
Status: NOT RUN / BLOCKED. Do not mark the PR or controls PASS based on the PR description alone.

### F-08 — EEF is an architecture proposal, not an implemented integration runtime
Severity: MEDIUM.
Evidence: PR #93 states the architecture and participant schema are a foundation; runtime adapters and participant registrations are not implemented; full schema validation and repository tests were not run in the authoring session. PR remains Draft.
Required closure: owner architecture decision; schema validation in CI; representative participant descriptors; adapter contract tests; authorization and provenance tests before execution.
Status: PROPOSED / NOT RUN.

### F-09 — Archive intake remains incomplete and conflicted
Severity: MEDIUM for knowledge completeness and provenance.
Evidence: PR #7 states 1 of 15 records staged, 14 remain untransferred, an ID collision for `EKTA-CON-000008` remains unresolved, and the branch is behind main/non-mergeable. It is Draft and must remain isolated until reconciliation.
Required closure: preserve source archive and hashes; reconcile canonical ID ownership; transfer all records with provenance/license review; validate schemas and relationships; only then propose promotion.
Status: BLOCKED.

### F-10 — Product-market fit and unit economics are unproven
Severity: HIGH for investment and commercialization decisions.
Evidence: no paid-pilot, customer retention, willingness-to-pay, cost-to-serve, gross-margin or support-load evidence was included in the inspected repository artifacts.
Required closure: one narrow customer workflow; 3–5 paid design partners; baseline and post-deployment measurements; cost ledger for hosting/model usage/support; renewal intent and measured value.
Status: NOT RUN.

## 5. Product boundary recommendation

Do not market EKTA as an all-purpose AI operating system or as a complete enterprise engineering platform until the relevant controls exist.

Recommended first commercial wedge:
**Engineering Knowledge and Evidence Workspace** for a bounded technical team.

Minimum workflow:
1. Import an approved set of engineering sources.
2. Record source identity, revision, license and provenance.
3. Search and retrieve relevant knowledge with traceable references.
4. Create a technical decision or work instruction.
5. Review and approve the output.
6. Attach test/measurement evidence and publish a versioned result.
7. Export the complete record in a portable format.

Do not include autonomous execution, cross-tenant shared authoring, regulated decision automation or broad connector access in the first paid pilot unless separately threat-modeled and tested.

## 6. Commercial release gates

General availability is prohibited until all mandatory gates are PASS with exact-revision evidence:
1. Legal: code/content rights and customer terms approved.
2. Security: threat model, authorization coverage, secure configuration, dependency and secret scanning, independent review.
3. Tenant isolation: cross-tenant negative tests for all data planes.
4. Data integrity: governed publishing, provenance, immutable revision history and recovery.
5. Operations: reproducible deployment, migration, backup/restore drill, monitoring and incident response.
6. Commercial: entitlements, metering, billing or a documented non-billing license model.
7. Product: one complete customer workflow with acceptance tests and usability evidence.
8. Support: customer documentation, support process and SLA appropriate to the offer.
9. Market: paid-pilot evidence and measured unit economics.

A pilot may proceed only with a documented scope, explicit data classification, no unsupported security claims, and no production-sensitive customer data until the corresponding gates are closed.

## 7. Decision and limitations

**Decision:** NO-GO for public SaaS/general availability. GO for internal engineering, evidence-driven hardening, and carefully bounded customer discovery that does not imply production readiness.

No code, branch, PR or release outside this assessment branch was modified. Existing PRs #7, #93 and #94 remain untouched. This report does not approve their merge.

## 8. Required reassessment

Reassess at a named commit SHA after:
- current-head test and CI evidence is available;
- the TODO registers are reconciled against implementation;
- security and tenant-isolation tests exist;
- legal and operational evidence is attached;
- at least one measured pilot workflow is completed.

Use `PASS`, `FAIL`, `NOT RUN`, or `BLOCKED` per control. No aggregate readiness percentage should be published until the gate set, weighting and evidence freshness rules are approved.


## 8. Mainline reconciliation addendum — 2026-12-11

This addendum supersedes only the time-sensitive PR and CI status statements above; it does not erase the historical assessment snapshot or upgrade any security/commercial maturity claim.

- Current mainline at reconciliation: `5d81505216996f6a2f2e46d3d20f1f0e44850c1f`.
- PR #93 (Engineering Fabric foundation) is merged. Its architecture and participant schema remain a foundation; runtime adapters and operational participant registrations are not thereby proven implemented.
- PR #94 (CI security hardening) is merged. Its exact final PR head `d41e05812e5a314b86e381d5698c3c1d8f10023a` had successful `EKTA validation` and `CESA Rust geometry validation` workflow runs before merge.
- PR #94's merge does not prove branch protection, code scanning, secret scanning, dependency alert coverage, or independent application security review. Those remain NOT VERIFIED / BLOCKED where the original assessment says so.
- PR #108 (EDPA) is merged into mainline. The workflow run associated with its final head was still IN PROGRESS at the time of this addendum; post-merge validation is therefore NOT RUN / NOT CONFIRMED here.
- PR #105 (CAEA) is integrated in mainline and recorded as merged through the stacked integration history.
- PR #111 (Engineering Guide team operating model) is merged; duplicate PR #110 was closed as superseded, with its role specification included and extended by #111.
- PR #7 remains BLOCKED: archive intake is incomplete and `EKTA-CON-000008` collides with an existing canonical concept. No promotion or merge is approved by this addendum.
- PR #95 has since been merged into mainline; its original report and remediation artifacts are present. This addendum and EV-016 are carried by current-mainline PR #115. PR #107 remains stale/diverged; its corrected crosswalk and repository map are carried by current-mainline PR #113.

**Updated determination:** NO-GO for public SaaS/general availability remains unchanged. PR #94 closes a CI-hardening work package, not the broader identity, tenant isolation, legal, deployment, recovery, billing, support, market-validation or independent security gates. The status of each gate must be established with exact-release evidence.
