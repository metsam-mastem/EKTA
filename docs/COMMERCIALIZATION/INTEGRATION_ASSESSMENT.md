# Commercial Hardening v0.3.0 — Integration Assessment

**Source package:** `EKTA_v0.3.0_Commercial_Hardening`  
**Patch baseline:** `01dcfb4`  
**Current integration target at intake:** `main` SHA `7b43ee00e4a6ee6c80e68ae9713f47caa4a02b74`  
**Assessment status:** `BLOCKED_FOR_DIRECT_PATCH_APPLICATION`

## Decision

Do not apply `ekta-v0.3.0.patch` directly to current `main`. The patch was generated against an older repository snapshot and overlaps existing Runtime modules whose responsibilities have since expanded.

## Confirmed integration conflicts

1. **Security module ownership:** current `runtime/ekta_runtime/security.py` already contains `SecretVault` and `ApprovalLedger`. The package's proposed `security.py` contains HTTP middleware. Replacing the current module would destroy existing capabilities. Integrate HTTP middleware under a distinct module and retain the current security primitives.
2. **API composition:** current `runtime/ekta_runtime/api.py` contains ICI, EID, UPDS and Embedded Workbench routes and services. The package's older API implementation must not replace the current API. Authentication must be integrated additively through the current application composition.
3. **Dependency contract:** current `pyproject.toml` defines optional `security` and `instagram-mcp` extras and multiple entry points. The package's pyproject/lockfile must be reconciled, not copied over.
4. **Tenant isolation:** the package explicitly states identity is tenant-scoped while canonical knowledge remains shared. This is not sufficient for SaaS data isolation.
5. **Authorization coverage:** the package's role model must be audited route-by-route. Authentication presence is not proof that every read/write path enforces the intended permission.
6. **Recovery scope:** identity SQLite state and EKTA knowledge/workspace data need a coordinated backup and restore contract.

## Source evidence discrepancies

The supplied materials report different test totals:
- Commercial Readiness README: 192 tests.
- Hardening README: 219 tests.
- Implementation report / gap report: 212 tests in some sections and 219 in others.

The commercial-readiness analysis reports readiness at 30–35% in its executive summary, while another section reports approximately 45%. Effort estimates also differ (5–9 months versus 4–7 months). These are unresolved source discrepancies, not values to average or choose arbitrarily.

## Current repository facts observed during integration

- Current main before this integration branch: `7b43ee00e4a6ee6c80e68ae9713f47caa4a02b74`.
- Current Runtime already has a populated FastAPI API surface, ICI media/share functionality, EID, UPDS and Embedded Workbench integrations.
- Existing `security.py` contains encrypted secret storage and one-time approval ledger behavior.
- Current `pyproject.toml` is version `0.2.0` and includes optional dependency groups and CLI entry points that must be preserved.
- PR #86 (source/claim evidence registry) was merged at `7b43ee00e4a6ee6c80e68ae9713f47caa4a02b74`.

## Required implementation sequence

1. Preserve all package source files and record their SHA-256 values.
2. Port configuration and identity storage under a non-conflicting module boundary.
3. Integrate auth routes through the current FastAPI application without replacing existing routes.
4. Add explicit permission checks to each protected API operation.
5. Add HTTP middleware in a dedicated module; preserve `security.py` vault and approval primitives.
6. Define coordinated backup/restore coverage for identity, workspace, archive and repository state.
7. Reconcile dependencies, lockfile, launch scripts and deployment configuration.
8. Add exact-head tests for auth, role enforcement, cross-tenant isolation, route preservation, backup/restore and production configuration.
9. Require CI evidence before marking any control `PASS`.

## Explicitly not claimed

- No production deployment.
- No independent penetration test.
- No tenant-isolated knowledge store.
- No billing or entitlement service.
- No completed legal/license decision.
- No claim that the source bundle's historical tests were rerun against current main.
