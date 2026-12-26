# H2AI Request Orchestration

**Document ID:** EKTA-H2AI-ORCH-0001  
**Version:** 0.1.0  
**Status:** IMPLEMENTATION PACKAGE / branch-isolated  
**Canonical repository:** metsam-mastem/EKTA  
**Language:** Persian-first documentation; technical identifiers remain English  
**Architecture position:** Intent and request-routing layer integrated with UWIA and EKTA Plugin Orchestration

## Purpose

H2AI Request Orchestration converts any user-originated input into the most appropriate verified outcome. It accepts questions, ideas, instructions, files, URLs, images, code, prior project references and incomplete requests. It determines whether the correct destination is a direct answer, research result, decision record, design specification, executable artifact, operational change, audit report, learning path or commercial deliverable.

The system is not a prompt template collection and is not a replacement for EKTA's existing workbench or orchestration engines. It is the intent-resolution and lifecycle-control layer above existing EKTA capabilities.

## Reuse-first integration

| Existing EKTA subsystem | H2AI responsibility |
|---|---|
| Universal Workbench Integration Architecture (UWIA) | Workspace, context, profile, toolbox and adapter composition |
| Plugin Orchestration | Capability registry, workflow DAG, policy and execution lifecycle |
| Workstream orchestration | Project-level backlog, dependency and delivery tracking |
| EKTA evidence/provenance contracts | Source lineage, artifact digests, test results and audit |
| AI Platform Runtime / Model Gateway | Model routing where an actual compatible runtime is available |
| EKTA Studio / ULOS | User-facing workspace and local-first execution surfaces |
| Specialist domain systems | Domain-specific tools and authoritative engineering formats |

No parallel plugin registry, permission system, project registry, taxonomy or execution broker is introduced.

## Core operating principle

Any origin → intent resolution → destination selection → bounded plan → authorized execution → evidence verification → delivery → durable record.

The system should preserve the user's natural language. The user is not required to fill a long form. The orchestrator extracts known fields, records assumptions, and asks one concise question only when a missing fact changes the implementation or risk materially.

## Supported input origins

- Natural-language questions, ideas, commands and follow-up messages.
- Conversation context, prior decisions and project state.
- Repository, branch, issue, pull request, source file and documentation.
- Uploaded files, archives, datasets, images, audio and video.
- Public URLs, APIs and external documentation.
- Connected applications and plugins, only when actually available and authorized.
- Device and local-runtime context, only through a supported adapter.
- Business goals, market observations, service requests and operational events.

## Supported destination classes

1. Direct answer or explanation.
2. Source-grounded research brief.
3. Decision analysis and decision record.
4. Knowledge entry, atlas, taxonomy or reusable reference.
5. Requirements specification, architecture or design package.
6. Source code, script, application or other executable artifact.
7. Validated file package, installer, archive or release candidate.
8. Repository change, branch or pull request.
9. Operational procedure, automation or monitored service.
10. Commercial MVP, offer, service package or market-validation result.
11. Learning plan, exercise or competency assessment.
12. Creative artifact, publication or multimodal deliverable.

## System components

- Intent Resolver: identifies the user job and request class.
- Context Resolver: retrieves relevant conversation, file, project and repository state.
- Destination Resolver: selects the required end state and output contract.
- Scope Controller: separates required scope, optional scope and exclusions.
- Plan Compiler: decomposes work into dependency-aware tasks.
- Capability Resolver: maps tasks to existing tools, plugins, engines and skills.
- Policy Gate: checks permissions, risk, target, resource budget and approvals.
- Execution Coordinator: runs only authorized tasks through existing runtimes.
- Verification Controller: tests acceptance criteria and checks artifact integrity.
- Delivery Controller: packages and presents the actual result.
- Evidence Recorder: records sources, revisions, hashes, statuses and limitations.
- Learning Loop: captures successful patterns and measured failure causes without turning estimates into facts.

## Lifecycle

INTAKE → CLASSIFY → RESOLVE_CONTEXT → DEFINE_DESTINATION → BOUND_SCOPE → PLAN → RESOLVE_CAPABILITIES → AUTHORIZE → EXECUTE → VERIFY → DELIVER → RECORD → IMPROVE

A request can exit early after any stage when the requested outcome is already satisfied. Simple questions do not become projects. A plan is not execution evidence. A successful tool exit is not proof of artifact correctness.

## Governance

- Read-only discovery is the default.
- Writes occur only within the authorized target and scope.
- Repository work uses additive feature branches and preserves existing content.
- Merge, publish, deploy, payment, account changes, destructive actions and device control require separate explicit authorization at the point of action.
- Status vocabulary is PASS, FAIL, NOT RUN and BLOCKED.
- No PASS or completion claim without exact evidence.
- The canonical repository is the source of truth; chat memory and generated summaries are not canonical records.

## Deliverables in this package

- Architecture and component boundaries.
- End-to-end lifecycle and routing matrix.
- Scope, permission and approval model.
- Evidence, acceptance and status rules.
- Operating metrics and adoption plan.
- Portable agent Skill.
- Private skills-only ChatGPT Plugin package.
- Request-envelope JSON Schema.
- Deterministic request linter and unit tests.
- Current chat session record and implementation plan.
- Plugin release record and validation report.

## Current maturity boundary

This branch establishes the request-routing operating model, skill, private plugin package and deterministic request-envelope validation utility. It does not claim that a universal autonomous runtime, all domain adapters, a persistent job queue, a policy service or cross-platform execution broker has been deployed. Those remain owned by existing EKTA subsystems and must be integrated incrementally with evidence.

## Navigation

- Architecture: ARCHITECTURE.md
- Lifecycle: REQUEST_LIFECYCLE.md
- Routing: ROUTING_MATRIX.md
- Governance: GOVERNANCE_AND_AUTHORITY.md
- Quality and evidence: QUALITY_AND_EVIDENCE.md
- Operations and metrics: OPERATIONS_AND_METRICS.md
- Discovery evaluation: DISCOVERY_AND_EVALUATION.md
- Plugin release record: PLUGIN_RELEASE_RECORD.md
- Validation report: VALIDATION_REPORT.md
- Current conversation record: CHAT_SESSION_RECORD.md
- Implementation plan: ../superpowers/plans/2026-12-23-h2ai-request-orchestrator.md
