# H2AI Request Orchestration — Architecture

**Document ID:** EKTA-H2AI-ARCH-0001  
**Version:** 0.1.0  
**Status:** Proposed integration architecture

## 1. Architecture position

H2AI is an intent-routing and delivery-control layer. It does not own the underlying domain runtimes, tool registry, project registry, permission service or artifact store. It interprets user intent, resolves context and destination, compiles a bounded workflow, then delegates to the canonical EKTA subsystem that owns the relevant capability.

## 2. Logical architecture

```mermaid
flowchart TB
  U[User input: text / file / URL / media / project]
  IN[Intake normalizer]
  IR[Intent resolver]
  CR[Context resolver]
  DR[Destination resolver]
  SC[Scope and acceptance controller]
  PC[Plan compiler]
  CAP[Capability resolver]
  PG[Policy and approval gate]
  EX[Existing EKTA execution systems]
  V[Verification controller]
  D[Delivery controller]
  E[Evidence and provenance record]
  L[Learning and metrics loop]
  U --> IN --> IR
  IR --> CR --> DR --> SC --> PC --> CAP --> PG
  PG --> EX --> V --> D --> E --> L
  L -. feedback .-> IR
  CAP -. uses .-> UWIA[UWIA toolbox / adapters]
  CAP -. uses .-> PO[Plugin Orchestration registry / DAG]
  EX -. delegates to .-> DOMAIN[Specialist domain systems]
```

## 3. Component contracts

### 3.1 Intake normalizer
Accepts the original user message and available attachments or references. Preserves original wording and source identity. Produces a normalized request envelope without inventing missing facts.

### 3.2 Intent resolver
Classifies the user's job, not merely the syntax. A question may require research; an idea may require only exploration; a command may be a request to execute; a follow-up may refer to a previous task. Multi-intent requests are decomposed into linked subrequests.

### 3.3 Context resolver
Retrieves only context that materially affects correctness. It checks current conversation, relevant prior decisions, user-approved memory, repository state, relevant files and connected services. It records source references and freshness. It must not claim access to unavailable history or external systems.

### 3.4 Destination resolver
Determines the actual outcome: answer, research brief, decision, knowledge record, design, code, package, repository change, deployed operation, commercial deliverable or learning artifact. It distinguishes content output from executable output and from externally visible side effects.

### 3.5 Scope and acceptance controller
Defines required work, optional extensions, exclusions, constraints and acceptance criteria. Universal or broad requests are decomposed into domain profiles and delivery increments; they are not interpreted as permission to build every possible feature.

### 3.6 Plan compiler
Builds a dependency graph with task IDs, inputs, outputs, owners, capability requirements, estimates, risk, resource budgets and verification steps. Independent tasks may run in parallel. Shared-state writes and dependent tasks remain ordered.

### 3.7 Capability resolver
Maps each task to an existing EKTA tool, plugin, skill, adapter, connected app or manual procedure. It checks whether the capability is truly executable in the current host. A skill name is guidance, not an API endpoint.

### 3.8 Policy gate
Evaluates actor, action, resource, target, scope, data classification, environment, budget and approval. It fails closed when permission or capability evidence is missing.

### 3.9 Execution coordinator
Delegates execution to UWIA, Plugin Orchestration, EKTA Studio, ULOS, specialist runtimes or connected tools. H2AI does not execute a task merely because it can describe a plan.

### 3.10 Verification and delivery
Checks the declared acceptance criteria, exact artifact revision, test results, hashes, source lineage, usability and limitations. Delivers the actual file, repository link, report or operational result.

### 3.11 Evidence recorder
Stores request ID, workflow revision, source references, tool versions, approvals, changed paths, test outputs, artifact hashes, status and remaining blockers. Sensitive data and secrets are excluded.

## 4. Integration boundaries

| Boundary | H2AI may | H2AI must not |
|---|---|---|
| UWIA | Compose workspaces, profiles and adapters through existing contracts | Create a competing workbench runtime |
| Plugin Orchestration | Submit validated DAG plans to its existing planner and policy contracts | Create a second plugin registry or permission vocabulary |
| Workstream orchestration | Reference project, backlog, PR and acceptance state | Replace project-level lifecycle governance |
| Evidence registry | Add request and delivery evidence through canonical contracts | Create an incompatible evidence ledger |
| Model Gateway | Request a model capability under locality and cost policy | Claim an unavailable model/provider route |
| Specialist systems | Delegate domain-native operations | Reimplement their authoritative formats without a documented gap |

## 5. Data flow

1. Preserve raw input and provenance.
2. Produce a normalized request envelope.
3. Retrieve relevant context with source references.
4. Resolve one primary destination and any secondary destinations.
5. Define scope, constraints, assumptions and acceptance.
6. Compile the dependency graph.
7. Resolve tools and compatibility.
8. Evaluate policy and approvals.
9. Execute bounded tasks.
10. Verify the result against the acceptance contract.
11. Deliver and record evidence.
12. Capture measurable deviations for future improvement.

## 6. Failure handling

- Missing essential intent: ask one targeted question.
- Missing nonessential detail: choose a conservative default and record it.
- Missing tool: use a semantically equivalent available tool only when safe; otherwise BLOCKED.
- Missing permission: stop before the side effect and request authorization.
- Invalid plan: revise the graph before execution.
- Test failure: report FAIL, diagnose and retest after correction.
- Unavailable test environment: report NOT RUN or BLOCKED.
- Partial delivery: enumerate completed and incomplete items; never report the whole request as complete.
- Scope growth: register a change request and re-estimate the affected plan.

## 7. Deployment topology

H2AI is host-neutral at the workflow level. It can operate through ChatGPT skills/plugins, Codex skills, EKTA Studio, local scripts or a compatible agent runtime. Each host adapter must declare its actual read, search, write, shell, Python, network and connector capabilities. No host is assumed to have every capability.

## 8. Non-functional requirements

- Persian-first and RTL-aware user-facing output, with exact technical identifiers.
- Local-first and offline-capable where the underlying capability permits it.
- Provider-independent routing and replaceable adapters.
- Deterministic planning and schema validation.
- Least privilege and explicit side-effect boundaries.
- Evidence-backed completion and reproducible artifacts.
- Low-cost defaults and transparent resource estimates.
- Additive repository changes and stable identifiers.
- Accessible, concise interaction with one essential question at a time.
