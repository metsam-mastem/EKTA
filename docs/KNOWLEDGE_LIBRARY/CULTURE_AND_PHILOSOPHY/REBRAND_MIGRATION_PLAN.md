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

## 4. Approval gate

This change set only records the migration plan. The actual repository rename, default-branch changes, mass link updates and external publication are separate actions requiring explicit approval after impact inventory.
