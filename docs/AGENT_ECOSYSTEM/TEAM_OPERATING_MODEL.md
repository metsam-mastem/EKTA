# EKTA Engineering Guide Team — Operating Model

**Document ID:** EKTA-AGENT-TEAM-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — role allocation and supervision protocol  
**Registry authority:** `orchestration/agents.yml`  
**Agent lifecycle and security authority:** `docs/AGENT_ECOSYSTEM/README.md`, `docs/AGENT_ECOSYSTEM/SECURITY_MODEL.md`

## 1. Purpose and boundary

Define how the existing EKTA specialist roster is coordinated for repository guidance, engineering analysis, implementation planning, review and validation.

This document does not register duplicate agents, create user accounts, hire external contractors, start processes or enable autonomous execution. It allocates work to the eleven existing registered profiles. The current agent ecosystem remains **NOT ENABLED**; the registry reports profiles as `registered`, not `available`. Until runtime evidence changes that state, all specialist lanes are advisory work packages coordinated by an explicitly invoked host.

## 2. Supervisory structure

| Layer | Role | Authority |
|---|---|---|
| Session supervision | ChatGPT acting as the explicitly invoked orchestration host for this session | Decompose, coordinate, challenge, synthesize, inspect evidence and report; no self-granted repository permissions |
| Canonical orchestration profile | `ekta.orchestrator` | Task routing and DAG planning under its registered profile; no execution authority |
| Specialist lanes | Ten existing domain profiles | Produce scoped analysis, proposals, review findings and evidence references |
| Repository owner / maintainer | Repository authority | Approve privileged changes and canonical decisions under repository policy |

The session host is not represented as a persistent EKTA runtime agent. The canonical profile registry remains the source of agent identities.

## 3. Existing specialist roster and work allocation

| Agent ID | Assigned lane | Required output | Independent acceptance check |
|---|---|---|---|
| `ekta.orchestrator` | Intake, decomposition and dependency routing | Task envelopes, bounded work packages, dependency DAG and handoff | No cycles, explicit dependencies and acceptance criteria |
| `ekta.research` | Source and authority research | Source register, version/date, claim-to-source mapping and unknowns | Primary-source preference; provenance complete |
| `ekta.knowledge` | Taxonomy and knowledge integration | Concept/relation proposals and crosswalks to existing canonical IDs | No duplicate IDs or competing taxonomy |
| `ekta.engineering` | Engineering and architecture analysis | Constraints, alternatives, calculations and verification plan | Assumptions explicit; claims evidence-linked |
| `ekta.developer` | Implementation planning and isolated code changes | Minimal patch, tests and migration notes | Scope-bounded diff; no unapproved canonical write |
| `ekta.reviewer` | Independent technical review | Findings by severity, path and evidence | Review independent of authoring lane |
| `ekta.validation` | Test and quality verification | Exact commands, outputs and acceptance mapping | Status applies only to exact commit and test run |
| `ekta.documentation` | Technical documentation | Updated navigation, API, architecture and continuity docs | Links, terminology and status align with implementation |
| `ekta.data` | Data and registry quality | Duplicate, missingness, freshness, schema and provenance findings | Grain and source quality explicitly assessed |
| `ekta.operations` | Repository and workflow operations | Branch/PR/CI inventory, collision map and integration handoff | Current SHA and live PR state confirmed |
| `ekta.security` | Security, policy and supply-chain review | Threats, permissions, secrets, dependency and licensing findings | Deny-by-default and approval boundaries preserved |

The roster is not expanded by this operating model. Domain specialists are selected per task; not every lane must participate in every change.

## 4. Standard work package

Every assignment MUST include:
- unique task identifier;
- objective and explicit non-goals;
- repository and exact base commit;
- allowed paths and requested capabilities;
- required input references and provenance;
- acceptance criteria;
- dependencies and conflict/lock requirements;
- approval gates;
- expected evidence and output location;
- timeout/step/resource limits where an execution runtime exists.

Task envelopes MUST conform to `schemas/agent-task.schema.json`. Agent profile references MUST conform to `schemas/agent-profile.schema.json`.

## 5. Supervision cycle

1. **Intake:** normalize the request and verify repository scope.
2. **Preflight:** inspect live main SHA, open PRs, branch heads, changed paths and CI state.
3. **Allocation:** select only relevant registered roles and create non-overlapping work packages.
4. **Plan review:** validate dependencies, path ownership, risk tier and approval gates before writes.
5. **Specialist assessment:** collect source-backed proposals; mark unavailable runtime work as `NOT RUN`.
6. **Synthesis:** resolve contradictions using repository authority order; retain unresolved issues for maintainer decision.
7. **Implementation:** one integration owner writes through an isolated branch; other lanes remain read-only.
8. **Independent review:** reviewer and security lanes inspect the proposed diff.
9. **Validation:** run authorized validators and tests; bind each result to exact commit SHA.
10. **Handoff:** publish status, evidence, deviations, blockers and next action.

Use TEIR: Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate.

## 6. Concurrency controls

- Parallelize read-only research and independent analysis.
- Do not parallelize writes to the same canonical file, registry, schema or taxonomy.
- Assign explicit path ownership before any multi-file change.
- Use one writer per shared resource and a serialized integration sequence.
- Recheck the target SHA immediately before writing.
- Never overwrite, close, merge or retarget another contributor's branch/PR as a side effect.
- If the live state or ownership is uncertain, stop and mark `BLOCKED`.

## 7. Permission and execution controls

The agent profile is not a permission grant. Effective authorization remains the intersection of profile, plugin manifest, external operator grant, task approval, target policy and environment policy.

Default mode remains `plan_only`; deny by default. File writes, builds, process execution, test actions with side effects, PR creation, merge, publish, deployment, secrets access and device control remain subject to the existing approval gates. No role may approve its own request or promote its own lifecycle status.

## 8. Evidence and reporting

Allowed execution states: `PASS`, `FAIL`, `NOT_RUN`, `BLOCKED`.

Each lane reports:
- task ID and profile ID/version;
- source references and exact repository commit;
- findings separated into confirmed, suspected and unknown;
- changed paths (if any);
- commands and results (or reason not run);
- risks, conflicts and approval requirements.

The supervisor must not convert an advisory analysis into an implementation claim, or a successful documentation CI run into proof of agent runtime readiness.

## 9. Initial activation assignment

For the Engineering Guide workstream, the initial role allocation is:

| Work package | Primary lane | Supporting lanes | Acceptance |
|---|---|---|---|
| AGT-01 — Registry and lifecycle audit | Operations | Orchestrator, Data | Eleven profiles reconciled with registry and schemas; runtime status reported accurately |
| AGT-02 — Authority and source review | Research | Knowledge, Security | No authority conflict or unsupported external claim |
| AGT-03 — Guide/team operating model | Documentation | Engineering, Orchestrator | Role mapping reuses existing roster; no duplicate agent registry |
| AGT-04 — Independent technical review | Reviewer | Security | Scope, permissions, concurrency and activation boundary reviewed |
| AGT-05 — Validation and handoff | Validation | Operations, Data | Exact-head CI and repository checks reported with evidence |

**Current execution status:** These are supervision assignments for this workstream, not dispatched runtime jobs. No independent worker process was started by this document.

## 10. Activation prerequisites

A future transition from registered profiles to available workers requires, at minimum:
- runtime registry loader and profile/schema validation;
- deterministic routing integrated with the existing workflow planner;
- task ledger and append-only audit events;
- external authorization and approval service;
- isolated execution broker and sandbox;
- cancellation, timeout, resource and cost limits;
- output trust boundaries and secret redaction;
- independent evaluation, observability and recovery tests;
- explicit maintainer approval for each enabled capability.

Until those controls are implemented and tested, the team remains a governed coordination model, not an autonomous multi-agent workforce.
