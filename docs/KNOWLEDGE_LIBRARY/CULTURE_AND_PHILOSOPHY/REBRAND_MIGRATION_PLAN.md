# PARSEH / EKTA Repository Rebrand and Migration Plan

**Status:** PROPOSED — no repository rename executed  
**Current repository:** `metsam-mastem/EKTA`  
**Proposed repository identity:** `metsam-mastem/PARSEH` (subject to availability and owner confirmation)

## 1. Naming layers

Do not treat these as one rename:
1. **Product/brand:** PARSEH / پارسه.
2. **Repository name:** GitHub slug; changes canonical URL and redirects.
3. **Project identity:** README, metadata, badges, package names, documentation and architecture references.
4. **Subsystem names:** existing specialist atlases and workstreams.
5. **Canonical IDs:** immutable; do not rewrite historical identifiers.
6. **Historical attribution:** EKTA remains the prior project/repository identity in provenance and changelog records.

## 2. Required migration sequence

1. Inventory all incoming/outgoing repository links, submodules, GitHub Actions, badges, package metadata, deployment URLs, connector references and external documentation.
2. Decide whether PARSEH is the umbrella identity, a product within EKTA, or a full successor brand. This decision must be recorded before rename.
3. Check GitHub repository-name availability and all org/user namespace constraints.
4. Create a migration ADR with old/new identity, rationale, scope, rollback and compatibility period.
5. Rename the GitHub repository only after explicit owner approval.
6. Update clone URLs, badges, README links, submodule URLs, CI, deployment configuration and external integrations.
7. Keep stable IDs, release tags, source provenance and historical commits unchanged.
8. Validate redirects, clone, fetch, CI, Pages/deployments, submodules and external integrations.
9. Publish a migration notice and maintain redirects/compatibility for a defined period.
10. Re-evaluate the full repository map and all project references.

## 3. Non-goals

- No bulk rewriting of every occurrence of EKTA in historical records.
- No deletion or renumbering of existing canonical IDs.
- No automatic merging of unrelated projects into PARSEH.
- No assumption that the name is available or that every integration follows redirects.
- No merge of this plan into the default branch without review.

## 5. Preliminary impact inventory (2026-12-16)

A read-only GitHub repository search for the current canonical URL found references in, among other locations:
- repository identity and state records (`docs/PROJECT_STATE.md`, `docs/MASTER_HANDOFF.md`, `docs/SESSION_HANDOFF.md`, `docs/CONTEXT_CONTINUITY.md`);
- license and evidence records (`LICENSES.md`, `docs/EVIDENCE_INDEX.md`);
- clone and recovery instructions (`docs/RUNTIME_MODES/DEPLOYMENT_GUIDE.md`, `docs/PROJECT_CONTINUITY/RECOVERY_RUNBOOK.md`, `docs/INDEPENDENCE_AND_RECOVERY.md`);
- workstream and integration records (`projects/vel/`, `projects/ecps/`, `docs/UNIFIED_ARCHITECTURE.md`, `docs/ORCHESTRATION/`);
- executable UI references (`runtime/web/workbench.html`).

This is a search-index sample, not a complete repository-wide count. It establishes that the current URL is embedded in documentation, operating instructions, integration records and runtime UI. A full recursive-tree scan and content search are required before changing the canonical URL.

A repository lookup for `metsam-mastem/PARSEH` returned HTTP 404 at inspection time. This means no accessible repository was found at that path; it is not a formal guarantee of future name availability or a completed reservation.

**Impact assessment:** HIGH. Do not execute a repository rename as part of the current documentation PR. First decide whether PARSEH is the umbrella identity or a new product/repository, then produce a complete path-by-path migration manifest and compatibility test plan.

## 6. Approval gate

This change set only records the migration plan. The actual repository rename, default-branch changes, mass link updates and external publication are separate actions requiring explicit approval after impact inventory.
