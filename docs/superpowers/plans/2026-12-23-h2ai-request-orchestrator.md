# H2AI Request Orchestrator Implementation Plan

> **For agentic workers:** Follow EKTA AGENTS.md, test-first rules and evidence policy.

**Goal:** Add a reusable intent-routing workflow, callable Skill, private skills-only ChatGPT Plugin package, request contract and deterministic linter to EKTA without duplicating UWIA or Plugin Orchestration.

**Architecture:** H2AI is an intent and delivery-control layer. It routes into UWIA, Plugin Orchestration, workstream orchestration and specialist systems. The canonical skill is stored under .agents/skills; the private plugin package carries a synchronized host-oriented copy and workspace/Python helper skills.

**Tech Stack:** Markdown, JSON Schema Draft 2020-12, Python 3 standard library, Agent Plugins 1.0 package format.

**Spec:** docs/H2AI_REQUEST_ORCHESTRATION/README.md and companion architecture documents.

## Global constraints

- Additive branch-only changes; no main changes or merge.
- Reuse existing UWIA and Plugin Orchestration schemas and registries.
- Preserve existing files and PRs.
- No credentials or secrets in source or package.
- No claim of plugin installation, test PASS or runtime deployment without evidence.
- Merge, public listing, publishing and deployment require separate approval.

## Review focus

- Simple questions must not trigger project scaffolding.
- Broad or universal requests must be decomposed into bounded increments.
- Follow-up messages must recover canonical project state before continuing.
- Write and external side effects must be separated from read-only discovery.
- Missing tools, permissions or execution evidence must remain visible as BLOCKED or NOT RUN.

## Task 1: Documentation and architecture

- [x] Add architecture, lifecycle, routing, governance, quality, operations, evaluation and conversation record.
- [x] Verify cross-links and repository naming conventions by static inspection.
- [x] Review ownership against UWIA and Plugin Orchestration; no duplicate registry or scheduler introduced.

## Task 2: Request envelope

- [x] Add JSON Schema for the H2AI request envelope.
- [x] Validate Draft 2020-12 schema and representative positive/negative policy metadata fixtures.

## Task 3: Deterministic linter

- [x] Add dependency-free Python linter for request envelopes.
- [x] Test missing objectives, empty deliverables, high-impact actions, target-bound approval metadata and broad unbounded scope.
- [x] Run unit tests: 7 passed, 0 failed.
- [x] Apply TDD correction: a matching approval reference does not bypass external policy verification.

## Task 4: Canonical agent Skill

- [x] Add .agents/skills/h2ai-request-orchestrator/SKILL.md.
- [x] Define natural-language intake, routing, context recovery, approval gates, evidence and delivery behavior.
- [x] Include examples, failure handling and user-specific operating defaults.

## Task 5: Private ChatGPT Plugin package

- [x] Add portable plugin.json, agents/openai.yaml and three skills.
- [x] Create a private Plugin Creator release, version 0.1.0.
- [x] Verify Plugin Creator file inventory; missing_paths is empty.
- [x] Record plugin and release IDs, archive hash and private discoverability.
- [ ] Verify implicit discovery and invocation in a fresh ChatGPT conversation.

## Task 6: Verification and review

- [x] Run request-linter unit tests against source copies with Git blob hashes matching branch files.
- [x] Validate JSON Schema with jsonschema 4.26.0.
- [x] Inspect archive and package manifest.
- [ ] Run SkillGuard CLI scan; command/runtime unavailable in this environment.
- [ ] Run exact-branch GitHub Actions CI.
- [ ] Run fresh-context scenario suite and host-client compatibility tests.
- [ ] Verify live UWIA / Plugin Orchestration integration.

## Task 7: Repository handoff

- [x] Create draft pull request #427 targeting main.
- [ ] Include commit, changed paths, validation evidence and remaining blockers.
- [ ] Do not merge or publish without separate approval.

## Current evidence

- Draft PR: https://github.com/metsam-mastem/EKTA/pull/427
- PR head SHA: 5db39f15fab04e56608d5f44d6f88acdd3ede086
- PR diff: 22 files changed, 2,248 additions, 0 deletions.

- Linter Git blob SHA: ebd041a87b97dec6307e59cb4ca5724a12e4adf6.
- Test Git blob SHA: 000213b9ef475d553889e0db1fe4356538f19016.
- Schema Git blob SHA: 8b949f14ded09cbff32371d5366e68986d05c062.
- Unit tests: 7 passed, 0 failed.
- Plugin ID: plugins_6b2afe9392a881918eb5c480d7d46fbe.
- Release ID: splugrel_6b2afe94e9f88191961ccf854b54f531.
- Plugin visibility: PRIVATE.
- Exact-branch CI and fresh-session invocation: NOT RUN.
