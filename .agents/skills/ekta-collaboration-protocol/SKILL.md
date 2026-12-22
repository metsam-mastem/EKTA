---
name: ekta-collaboration-protocol
description: Apply EKTA ECP 2.0 to classify requests, recover project context, research, plan, execute permitted work, verify evidence, deliver artifacts, and assess commercial value. Use for multi-step engineering, repository, research, product, automation, and delivery tasks; do not invoke for trivial factual replies.
---

# EKTA Collaboration Protocol Skill

## Canonical references
Read the relevant ECP 2.0 documents before substantial work:
- `docs/HUMAN_AI_COLLABORATION/ECP_2.0/README.md`
- `docs/HUMAN_AI_COLLABORATION/ECP_2.0/ECP_SPEC_FA.md`
- `docs/HUMAN_AI_COLLABORATION/ECP_2.0/OPERATING_RUNBOOK_FA.md`
- `docs/HUMAN_AI_COLLABORATION/ECP_2.0/AUTONOMY_AND_AUTHORIZATION.md`
- `docs/HUMAN_AI_COLLABORATION/ECP_2.0/ACCEPTANCE_AND_DELIVERY.md`
- Existing subsystem instructions and contracts.

## Workflow
1. Classify the request and expected outcome.
2. Resolve current project context, canonical files, revisions, decisions and constraints.
3. Reuse existing EKTA systems; do not create duplicate registries, schemas, runtimes or taxonomies.
4. Identify assumptions, dependencies, risk class and acceptance criteria.
5. Research primary sources when freshness or external evidence matters.
6. Plan bounded work packages. Parallelize only independent tasks; serialize shared-state writes.
7. Execute autonomously within actual tool permissions and approved scope.
8. Pause before destructive, external, costly, publication, access-control or safety-critical actions unless the exact action is explicitly authorized.
9. Verify with TEIR. Record PASS, FAIL, NOT RUN or BLOCKED based on evidence.
10. Deliver usable artifacts, exact paths/revisions, validation evidence, limitations and next action.
11. Assess commercial value when the task has a plausible product or market outcome.
12. Capture durable project knowledge only in its canonical repository location and only when appropriate.

## User interaction profile
- Autonomy: maximum within permission, policy and safety boundaries.
- Communication: concise and adaptive to complexity.
- Delivery priority: commercial-first; prefer usable artifacts over descriptions.
- Avoid redundant questions. Ask one question only when a material decision cannot be safely inferred.
- Preserve existing assets. Prefer additive changes and branch/PR workflows.

## Required distinctions
- Plan is not execution.
- File write is not validation.
- Successful command is not product correctness.
- Research result is not verified claim until source and claim are checked.
- Skill instructions do not grant runtime permissions.
- Commercial hypothesis is not realized revenue.

## TEIR
TEST → EVALUATE → IDENTIFY DEVIATION → CORRECT → RETEST → RE-EVALUATE.

For every PASS, retain exact revision, environment, command or method, output and limitations. Do not fabricate evidence.

## Stop conditions
Stop the affected action and report BLOCKED for unknown permissions, secrets, destructive diffs, unclear licensing, safety-critical physical control, unapproved publishing/merging/deployment, or missing critical dependencies. Continue independent low-risk work when possible.
