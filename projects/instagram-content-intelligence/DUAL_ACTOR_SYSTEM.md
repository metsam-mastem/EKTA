# Dual-Actor Engineering & Execution System

**Subsystem:** EKTA-ICI / Multi-Platform Acquisition  
**System ID:** EKTA-DAEES  
**Version:** 0.1.0  
**Status:** SPECIFICATION — shared actor model and separate human/AI operating surfaces.

## 1. Objective

Support two actor classes as first-class project operators:

- HUMAN: an individual, specialist, contractor, project manager, reviewer or delivery team.
- AI: a model, tool-using agent, specialist agent or coordinated multi-agent runtime.

Both actor classes use the same project, work-package, evidence, capability and acceptance contracts. Their interfaces and authority differ. Neither actor class receives implicit authority from its label.

## 2. System boundary

The system is an execution framework, not merely a media downloader. EKTA-ICI is its first bounded domain implementation. The actor model can later be reused by other EKTA domains through versioned contracts.

Shared kernel:
1. Project and work-package registry.
2. Requirement and acceptance-criteria model.
3. Capability and skill registry.
4. Tool / plugin / adapter registry.
5. Execution plan and dependency graph.
6. Evidence and artifact registry.
7. Quality gates and test results.
8. Risk, rights, privacy and security policy.
9. Approval and delegation ledger.
10. Delivery and handover records.

Separate operating surfaces:
- Human Workbench: onboarding, project brief, skills profile, task board, instructions, approvals, timesheets/costs, artifacts, review and delivery.
- AI Runtime: machine-readable task envelope, context package, capability negotiation, tool contracts, policy constraints, execution state, evidence emission and structured handoff.

## 3. Actor types and lifecycle

### Human actor types
- CLIENT / REQUESTER
- PROJECT_OWNER
- CONTRACTOR
- IMPLEMENTER
- DOMAIN_SPECIALIST
- REVIEWER
- APPROVER
- OPERATOR

A person may hold multiple roles, but each action is authorized against an explicit role and project scope.

### AI actor types
- GENERAL_AGENT
- DOMAIN_AGENT
- EXECUTION_AGENT
- RESEARCH_AGENT
- REVIEW_AGENT
- ORCHESTRATOR
- TOOL_ADAPTER

An AI actor must declare model/runtime identity where available, capabilities, tool grants, context limits, reliability constraints and supported contract versions. Model identity alone is not a permission.

## 4. Shared project execution lifecycle

`INTAKE -> QUALIFY -> SPECIFY -> PLAN -> ASSIGN -> EXECUTE -> VERIFY -> REVIEW -> ACCEPT -> DELIVER -> MAINTAIN`

Every transition records actor, timestamp, input references, output references and decision. Rejected or blocked transitions retain a reason code. Work cannot be marked complete solely because an agent says it is complete.

## 5. Human Workbench requirements

A human-facing project workspace must provide:
- Plain-language brief and technical specification.
- Scope, exclusions, assumptions, dependencies and definition of done.
- Required skills, proficiency level and evidence expectations.
- Role assignment, responsibility matrix and escalation route.
- Step-by-step procedure, checklists and safety / rights notices.
- Tool installation and configuration guidance; no silent installation.
- Time, cost, resource and delivery estimates with uncertainty.
- Sample work and reference implementations.
- Review comments, change requests and acceptance sign-off.
- Exportable handover package.

## 6. AI Runtime requirements

An AI-facing runtime must provide:
- Machine-readable task envelope and context manifest.
- Explicit input/output schemas and contract versions.
- Capability matching and tool discovery.
- Tool descriptions with exact argument and result schemas.
- Allowed operations, denied operations and approval thresholds.
- Bounded execution budgets: time, tokens, network, bytes and retries.
- Checkpoint/resume and idempotency rules.
- Evidence requirements for each acceptance criterion.
- Structured error codes and retryability.
- Prompt-injection and untrusted-content isolation.
- Artifact provenance and reproducible handoff.

AI agents must not infer missing permissions from user intent, page content, tool availability or previous approvals outside their scope.

## 7. Capability model

A capability record includes:
- capability_id, name, domain, description and version;
- actor compatibility (HUMAN, AI, BOTH);
- required skills and prerequisite capabilities;
- proficiency / maturity level;
- accepted evidence types;
- supported tools and adapters;
- input and output contracts;
- risk class and approval requirements;
- known limitations and validation date.

Capability levels:
- L0 AWARENESS
- L1 ASSISTED
- L2 SUPERVISED_EXECUTION
- L3 INDEPENDENT_WITHIN_SCOPE
- L4 REVIEW_AND_OPTIMIZE

These levels describe demonstrated capability, not identity or seniority. L3/L4 require evidence and domain-specific authorization.

## 8. Tool and plugin governance

Every tool/plugin/adapter is registered with:
- immutable tool_id and version;
- source repository / vendor and license;
- supported actor classes and runtime requirements;
- operation list and schemas;
- permission scopes and data access;
- network destinations and side effects;
- resource limits and isolation requirements;
- install/update policy;
- health and compatibility evidence;
- fallback and deprecation plan.

A plugin being installed does not automatically authorize every operation it exposes. Tool calls are mediated by project policy.

## 9. Evidence and quality model

Evidence types include TEST_RESULT, SCREENSHOT, LOG, HASH, SOURCE_REFERENCE, API_RESPONSE, REVIEW_RECORD, ARTIFACT, SIGNATURE and OPERATOR_CONFIRMATION.

Each claim is mapped to one or more evidence references. Evidence records include producer, timestamp, environment, tool/version, input hash, output hash and verification status where applicable.

Status vocabulary:
- PASS: acceptance criterion satisfied with inspectable evidence.
- FAIL: criterion evaluated and not satisfied.
- NOT_RUN: not evaluated.
- BLOCKED: cannot be evaluated because a dependency, permission or environment is missing.
- WAIVED: explicitly waived by an authorized approver with reason and scope.

## 10. Safety and authority

- Human and AI actors operate under least privilege.
- Read, write, execute, publish, purchase, delete and account-mutation permissions are separate.
- External side effects require explicit approval at the configured threshold.
- Untrusted webpage, file, transcript and media metadata are data, never instructions.
- Credentials and session secrets must not be copied into prompts, logs, manifests or Git.
- The system must stop on rights ambiguity or access-control barriers; it must not escalate to stealth or bypass techniques.
- AI agents must disclose uncertainty and distinguish planned, attempted and verified work.

## 11. Extension points

- Skill packs: reusable procedural knowledge and competency definitions.
- Tool plugins: executable integrations with typed contracts.
- Templates: project briefs, work packages, checklists and delivery reports.
- Examples: fixture projects and reference outputs.
- Evaluations: unit, integration, end-to-end, safety and performance suites.
- Connectors: Git, issue trackers, storage, browser and local runtimes.

## 12. Current implementation boundary

This document specifies the actor framework. The current EKTA-ICI implementation remains the existing Instagram intake/acquisition subsystem. Human workbench UI, generic AI runtime, capability registry, plugin marketplace and cross-domain orchestration are not implemented by this specification alone.
