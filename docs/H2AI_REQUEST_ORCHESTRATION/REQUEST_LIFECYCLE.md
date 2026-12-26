# H2AI Request Orchestration — Request Lifecycle

**Document ID:** EKTA-H2AI-LIFE-0001  
**Version:** 0.1.0

## 1. Lifecycle stages

| Stage | Input | Required operation | Output | Exit condition |
|---|---|---|---|---|
| INTAKE | Any user-originated input | Preserve original content, identify attachments and source | Raw request reference | Input captured |
| CLASSIFY | Raw request | Determine user job, domain, risk and modality | Request classification | Route identified |
| RESOLVE_CONTEXT | Classification | Retrieve relevant conversation, files, project and source state | Context package | Material context available or limitation recorded |
| DEFINE_DESTINATION | Context + intent | Select target outcome and artifact contract | Destination contract | One primary outcome is explicit |
| BOUND_SCOPE | Destination | Set required scope, optional scope, exclusions and constraints | Scope baseline | Scope is bounded |
| PLAN | Scope baseline | Decompose into tasks and dependencies | Workflow DAG | Plan is valid and testable |
| RESOLVE_CAPABILITIES | Workflow DAG | Map tasks to actual tools and adapters | Capability map | Every task has an available route or blocker |
| AUTHORIZE | Capability map | Check permissions, approvals, target and budget | Policy decision | All required grants exist |
| EXECUTE | Authorized plan | Run tasks with bounded resources | Outputs and execution logs | Tasks reach terminal states |
| VERIFY | Outputs | Run acceptance tests and integrity checks | Verification report | Criteria pass or deviation is recorded |
| DELIVER | Verified outputs | Present answer, files, links or operational handoff | Delivery package | User can access the result |
| RECORD | Delivery + evidence | Record provenance, revision, hashes, tests and status | Durable evidence record | Record is queryable |
| IMPROVE | Evidence and feedback | Analyze recurring deviations and successful patterns | Updated metrics and patterns | Improvement is evidence-based |

## 2. Request classes

- QUESTION: answer directly; research only when current or source-backed evidence is required.
- EXPLORATION: map the problem space and options; do not silently create a project.
- IDEATION: develop alternatives and identify a practical next experiment.
- RESEARCH: collect sources, extract claims and distinguish facts from inference.
- DECISION: compare options using explicit criteria and trade-offs.
- DESIGN: produce requirements, architecture, interface and acceptance contracts.
- BUILD: implement an artifact using test-first development where behavior changes.
- INTEGRATION: connect existing systems through explicit adapter contracts.
- OPERATIONS: deploy, monitor, recover or maintain only with actual tools and approvals.
- AUDIT: inspect evidence, identify deviations and propose or apply authorized corrections.
- CREATIVE: create requested text, image, audio, video, motion or publication outputs with the appropriate modality tool.
- COMMERCIAL: validate customer problem, market, offer, cost, MVP and revenue path.
- LEARNING: explain, teach, practice and assess without converting every lesson into a project.

A request may contain multiple classes. Select one primary route and create linked subroutes only where the outputs are independently useful.

## 3. Destination levels

- D0 — Direct response: answer, explanation, calculation or concise recommendation.
- D1 — Evidence package: cited research, comparison, audit or decision memo.
- D2 — Design package: requirements, architecture, schemas, plan and test contract.
- D3 — Local artifact: code, document, model, image, archive or application package.
- D4 — Integrated artifact: repository change, connected workflow or tested local deployment.
- D5 — External operation: published release, deployed service, external account action or physical-device action.
- D6 — Commercial outcome: validated offer, customer delivery, sale or measurable cost reduction.

The requested destination, not the breadth of the prompt, determines how far the lifecycle proceeds.

## 4. Context recovery for follow-up messages

When the user says continue, resume, finish, compare with earlier work or refers to a previous project:

1. Resolve the exact project and workstream from conversation and repository context.
2. Read the current canonical branch, relevant files, open PRs and latest evidence.
3. Identify completed, pending, failed, blocked and unverified tasks.
4. Preserve prior decisions and accepted artifacts.
5. Detect conflicts between chat history and canonical repository state.
6. Report only the material delta before continuing.
7. Never restart a completed task without a reason.

If the relevant prior state is unavailable, state the gap rather than reconstructing it from guesswork.

## 5. Scope control

Each request is divided into:
- MUST: necessary to satisfy the stated outcome.
- SHOULD: materially improves quality or usability.
- COULD: optional extension.
- OUT OF SCOPE: explicitly excluded or deferred.

For broad requests, deliver one coherent vertical slice first. Keep future capabilities in a backlog. A universal domain claim is a routing target, not a requirement to implement every domain in one release.

## 6. Change control

A change request is required when the user changes:
- intended outcome;
- target platform or runtime;
- data locality or privacy boundary;
- budget or deadline;
- required artifact type;
- permission or side-effect level;
- acceptance criteria;
- scope in a way that changes dependencies or estimates.

Record the delta, reason, impact, affected tasks and new approval requirements. Preserve the previous baseline.

## 7. Parallel execution

Parallelize only tasks that have:
- independent inputs;
- non-overlapping write targets;
- no unresolved dependency;
- bounded resource usage;
- separately verifiable outputs.

Serialize shared registry edits, shared file modifications, dependency upgrades, migrations, releases, hardware operations and other non-idempotent side effects. Use the existing Plugin Orchestration DAG planner rather than inventing a second scheduler.
