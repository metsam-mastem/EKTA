# H2AI Request Orchestrator Implementation Plan

> **For agentic workers:** Implement each task independently where possible. Follow EKTA AGENTS.md, test-first rules and evidence policy.

**Goal:** Add a reusable intent-routing workflow, callable Skill, private skills-only ChatGPT Plugin package, request contract and deterministic linter to EKTA without duplicating UWIA or Plugin Orchestration.

**Architecture:** H2AI is an intent and delivery-control layer. It routes into UWIA, Plugin Orchestration, workstream orchestration and specialist systems. The canonical skill is stored under .agents/skills; the private plugin package carries a synchronized copy and host-workspace helper skills.

**Tech Stack:** Markdown, JSON Schema Draft 2020-12, Python 3 standard library, Agent Plugins 1.0 package format.

**Spec:** docs/H2AI_REQUEST_ORCHESTRATION/README.md and companion architecture documents.

## Global constraints

- Additive branch-only changes; no main changes or merge.
- Reuse existing UWIA and Plugin Orchestration schemas and registries.
- Preserve existing files and PRs.
- No credentials or secrets in source or package.
- No claim of plugin installation, test PASS or runtime deployment without evidence.
- Merge, public listing, publishing and deployment require separate approval.

## Review Focus

- Simple questions must not trigger project scaffolding.
- Broad or universal requests must be decomposed into bounded increments.
- Follow-up messages must recover canonical project state before continuing.
- Write and external side effects must be separated from read-only discovery.
- Missing tools, permissions or execution evidence must remain visible as BLOCKED or NOT RUN.

## Task 1: Documentation and architecture

- [x] Add architecture, lifecycle, routing, governance, quality, operations, evaluation and conversation record.
- [ ] Verify cross-links and repository naming conventions.
- [ ] Review for duplicate ownership and contradictory policy.

## Task 2: Request envelope

- [ ] Add JSON Schema for the H2AI request envelope.
- [ ] Validate JSON parsing and positive/negative fixtures.

## Task 3: Deterministic linter

- [ ] Add dependency-free Python linter for request envelopes.
- [ ] Test missing objectives, empty deliverables, unapproved high-impact operations, and broad unbounded scope.
- [ ] Run unit tests and record exact output.

## Task 4: Canonical agent Skill

- [ ] Add .agents/skills/h2ai-request-orchestrator/SKILL.md.
- [ ] Ensure natural-language intake, routing, context recovery, approval gates, evidence and delivery behavior are explicit.
- [ ] Add portable examples and failure handling.

## Task 5: Private ChatGPT Plugin package

- [ ] Add portable plugin.json, agents/openai.yaml and three skills.
- [ ] Synchronize the canonical H2AI skill into the plugin package.
- [ ] Validate manifest, skill metadata and archive contents.
- [ ] Create a private plugin through Plugin Creator; do not publish publicly.

## Task 6: Verification and review

- [ ] Run request-linter unit tests.
- [ ] Validate JSON Schema with available validator.
- [ ] Inspect archive and package manifest.
- [ ] Run skill safety review and scenario evaluation where tools are available.
- [ ] Record all unrun or blocked checks honestly.

## Task 7: Repository handoff

- [ ] Create a draft pull request targeting main.
- [ ] Include commit, changed paths, validation evidence and limitations.
- [ ] Do not merge or publish without separate approval.
