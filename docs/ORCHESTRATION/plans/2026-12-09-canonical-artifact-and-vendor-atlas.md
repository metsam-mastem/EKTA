# EKTA Canonical Artifact Governance and Vendor Atlas Implementation Plan

> **For agentic workers:** Execute workstream tasks on isolated branches, keep shared registry writes serialized, and require a reviewer before integration.

**Goal:** Make EKTA the canonical repository for every retained artifact and orchestrate source-backed vendor engineering dossiers without deleting or destabilizing existing knowledge.

**Architecture:** Keep GTCSA as the vendor-neutral company/system map and NCEA as the NVIDIA-specific deep dive. Add Apple, Intel, Microsoft and Google dossiers as focused workstream documents, then expand into structured claims, evidence, traceability and tests using the repository's existing contracts. Use the existing orchestration registry as the single queue.

**Tech Stack:** Markdown, YAML, JSON Schema, Python validators, pytest, GitHub Actions.

**Spec:** `docs/CANONICAL_ARTIFACT_POLICY.md`, `docs/ORCHESTRATION/EKTA_EXECUTION_ORCHESTRATION.md`, `docs/ROADMAP_VENDOR_ECOSYSTEM_ATLAS.md`.

## Global Constraints

- Canonical repository: `metsam-mastem/EKTA`; chat is not canonical.
- Add before replacing; do not delete, rename, bulk-move or silently rewrite.
- Existing canonical IDs and controlled taxonomy values remain immutable without a reviewed migration.
- Workstream-local IDs must not impersonate canonical EKTA IDs.
- ACNF, Hybrid Fabric Lab and other independent projects retain their identities.
- No merge to `main` without owner authorization and required review.
- Distinguish vendor claims, standards, academic evidence and independent measurements.
- No VERIFIED/PASS claim without exact evidence.

## Review Focus

- Existing orchestration registry may contain historical PR references; preserve them and append new entries without rewriting history.
- A draft dossier may not imply exhaustive SKU coverage or proprietary architecture disclosure.
- Public standards versions and product roadmaps change; cite exact revision and access date.
- PR #44 is an independent open traceability-contract workstream; do not overwrite or assume its branch is merged.
- The previous GTCSA/NCEA material already exists on main; extend rather than duplicate it.

---

### Task 1: Canonical artifact governance

**Files:**
- Create: `docs/CANONICAL_ARTIFACT_POLICY.md`
- Create: `docs/ORCHESTRATION/WORKSTREAM_RUN_TEMPLATE.md`
- Create: `docs/ORCHESTRATION/WORKSTREAM_HANDOFF_TEMPLATE.md`

**Acceptance:** policy covers artifact classes, draft lifecycle, provenance, agent-run evidence, preservation, and exception handling.

### Task 2: Execution orchestration

**Files:**
- Create: `docs/ORCHESTRATION/EKTA_EXECUTION_ORCHESTRATION.md`
- Create: `docs/ROADMAP_VENDOR_ECOSYSTEM_ATLAS.md`
- Modify: `orchestration/WORKSTREAMS.yml`
- Modify: `docs/ORCHESTRATION/ACTIVE_WORKSTREAMS.md`

**Acceptance:** add distinct workstreams for governance, GTCSA, NCEA, Apple, Intel, Microsoft and Google; preserve existing entries and record dependencies/status accurately.

### Task 3: Vendor dossiers

**Files:**
- Create: `encyclopedia/technology-systems/APPLE_PLATFORM_ATLAS.md`
- Create: `encyclopedia/technology-systems/INTEL_PLATFORM_ATLAS.md`
- Create: `encyclopedia/technology-systems/MICROSOFT_PLATFORM_ATLAS.md`
- Create: `encyclopedia/technology-systems/GOOGLE_PLATFORM_ATLAS.md`
- Create: `encyclopedia/technology-systems/VENDOR_ATLAS_SOURCE_REGISTER.md`

**Acceptance:** each dossier separates system boundaries, architecture layers, source-backed facts, generation/version-specific unknowns and research gaps.

### Task 4: Verification and handoff

- Validate YAML syntax and registry contract.
- Run documentation validation and full configured CI.
- Review changed paths and ensure zero deletions/renames.
- Record exact branch head, CI run, changed paths and unresolved issues.
- Request independent review; do not merge.

## Current run status

- Tasks 1–3: artifacts authored in feature branch.
- Task 4: NOT RUN pending PR-triggered CI and review.
- No implementation or production-readiness claim is made.
