# EKTA Repository Remediation Plan — Computing and Software Knowledge

**Baseline commit:** `ece19b7f9223f3291590800353d3a87016b6a628`  
**Audit scope:** repository navigation, knowledge ownership, software/CS atlas alignment, capability traceability and documentation hygiene.  
**Limit:** this is a source-level review of selected files and metadata, not a complete recursive audit or local test run.

## Observed conditions

| ID | Observation | Risk | Required correction |
|---|---|---|---|
| REM-001 | EKTA already has ESIA, AI Systems Atlas, RAG, Runtime Modes, Knowledge Intelligence, taxonomy and execution capability catalog | High duplication risk if another independent catalog/runtime is added | Treat this atlas as a crosswalk and gap-analysis layer; reuse canonical owners |
| REM-002 | ESIA explicitly describes a 26-record curated seed, not exhaustive coverage | Software ecosystem completeness is not established | Add source-backed coverage targets, update cadence and evidence states |
| REM-003 | Execution capability catalog contains entries marked IMPLEMENTED while verification status is NOT RUN | Implementation presence can be confused with verified behavior | Display implementation and verification as separate fields everywhere |
| REM-004 | Repository map contains literal escaped newline sequences in several section headings/blocks | Documentation rendering and parsing defects | Normalize only confirmed literal escape artifacts; preserve intended content and verify links |
| REM-005 | Root README includes an AI atlas heading with visible escaped newline sequences in the fetched text | Navigation/rendering defect | Correct in a dedicated minimal diff after reviewing exact bytes and links |
| REM-006 | Root README and documentation map are long, additive navigation documents | Maintenance and discoverability burden | Keep root README as an index; move detailed status inventories to specialist pages |
| REM-007 | Several open PRs form stacked dependencies and have mergeability conflicts | Integration and stale-base risk | Reconcile dependency graph, refresh branch bases, inspect diffs and exact-head CI before merge |
| REM-008 | Existing audit sweep records security, licensing, restore, offline and governance gaps | Production-readiness overclaim risk | Keep these as explicit release gates; do not downgrade without evidence |

## Preservation constraints

- No tracked file, stable ID, branch, tag, submodule or historical PR is deleted by this plan.
- No mass rename, formatting rewrite or automatic deduplication is permitted.
- Canonical records remain canonical; indexes and generated projections are not promoted to source-of-truth.
- Third-party code, models, datasets and binaries require independent provenance and license review.
- No PR is merged solely because it is mergeable or its documentation says tests were added.

## Remediation sequence

### R0 — integrity and baseline
- [ ] Capture current main SHA and recursive tree inventory.
- [ ] Record all open PRs, base/head refs, changed paths, dependencies and CI state.
- [ ] Run existing repository validation workflows on exact heads.
- [ ] Verify root README and documentation index links.
- [ ] Record the current test commands from CI and project manifests.

### R1 — knowledge and taxonomy
- [ ] Map 17 CS2023 areas to EKTA canonical territories/domains and existing concept records.
- [ ] Identify gaps without minting duplicate taxonomy IDs.
- [ ] Check canonical concept IDs, source records and typed relations.
- [ ] Separate theoretical knowledge, applied practice, tool records and implementation evidence.
- [ ] Add measurable coverage reports with explicit denominator and exclusions.

### R2 — capability and runtime
- [ ] Reconcile execution capability catalog against actual modules, CLI commands, API routes and tests.
- [ ] Correct status mismatches without upgrading maturity.
- [ ] Add capability contracts only to existing canonical schema/registry owners.
- [ ] Implement one vertical slice from concept to executable feature to evidence.
- [ ] Verify offline, local, hybrid and hosted profiles separately.

### R3 — software ecosystem and supply chain
- [ ] Revalidate catalog identity, maintenance, version, license and platform support.
- [ ] Compare alternatives before adding dependencies.
- [ ] Capture SBOM, dependency provenance, vulnerability and license evidence.
- [ ] Record exact upstream versions and redistribution restrictions.
- [ ] Add automated freshness checks only after rate limits and data provenance are specified.

### R4 — repository hygiene
- [ ] Correct confirmed malformed escape sequences in README and repository map.
- [ ] Validate Markdown links, anchors, JSON, YAML and schemas.
- [ ] Consolidate navigation links without moving canonical content.
- [ ] Mark historical and superseded material rather than deleting it.
- [ ] Verify generated outputs can be rebuilt from canonical inputs.

### R5 — release and governance
- [ ] Require exact-head CI and review evidence.
- [ ] Verify effective branch protection and required checks in GitHub settings.
- [ ] Perform clean-clone install and offline restore drills.
- [ ] Complete security, privacy, licensing and recovery reviews.
- [ ] Publish a dated audit report with residual risks.

## Current disposition

- Knowledge architecture baseline: DOCUMENTED.
- Full 17-area repository mapping: NOT RUN.
- Full recursive duplicate/link/schema audit: NOT RUN.
- Local full test suite: NOT RUN.
- Repository-wide cleanup: BLOCKED pending inventory and per-path review.
- Destructive cleanup: NOT AUTHORIZED by this plan.

This plan deliberately does not claim that all EKTA documentation, code or tools have been audited.
