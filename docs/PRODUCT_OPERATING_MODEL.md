# EKTA Product Operating Model

**Document ID:** EKTA-OPERATING-MODEL-001  
**Status:** PROPOSED — lifecycle and operating baseline  
**Version:** 1.0.0

## 1. Purpose

Define how EKTA work moves from an idea or source to a maintained, trusted and usable product asset.

## 2. End-to-end lifecycle

`Intake → Triage → Research → Model → Review → Decide → Build → Verify → Release → Maintain`

| Stage | Input | Work | Output / gate |
|---|---|---|---|
| Intake | Question, source, bug, idea or project | Capture intent and context | Traceable work item |
| Triage | Work item | Identify owner, domain, risk and duplicate | Scope and priority |
| Research | Scope and questions | Inspect primary sources, compare claims | Evidence-backed research packet |
| Model | Qualified findings | Normalize, classify, assign IDs and relations | Canonical draft |
| Review | Draft and sources | Schema, provenance, scope and technical review | Accepted / changes requested |
| Decide | Options and constraints | Compare trade-offs and record rationale | ADR / decision |
| Build | Approved design and task | Implement bounded vertical slice | Code / content / workflow |
| Verify | Implementation | Run tests against acceptance criteria | Exact-SHA evidence |
| Release | Verified change | Review, merge, package and document | Versioned release or merge |
| Maintain | Usage and defects | Monitor, update, deprecate and recover | Maintained asset |

A work item can re-enter earlier stages when evidence or tests reveal gaps.

## 3. Standard work item

Every non-trivial work item should identify:
- stable ID or issue link;
- problem and desired outcome;
- owner and collaborators;
- affected domains, subsystems and paths;
- dependencies and blockers;
- risk and approval level;
- acceptance criteria;
- evidence and source references;
- status, revision and next action.

## 4. Subsystem ownership

Each subsystem owns its local README, schemas, implementation and tests. Cross-system integration belongs to shared architecture and contracts. A new component must declare its owner and reuse existing canonical registries rather than create a competing source of truth.

## 5. Parallel execution

Parallelize independent read-only discovery, source review, design analysis and isolated implementation. Serialize:
- writes to the same file or shared registry;
- canonical ID allocation;
- schema migrations;
- merges and releases;
- credential/permission changes;
- device and hardware actions.

Use explicit dependency graphs and integration gates. Parallel work is not complete until its outputs are reconciled and validated together.

## 6. Quality gates

1. **Scope gate:** purpose, non-goals, owner and user scenario are clear.
2. **Evidence gate:** material claims have sources or explicit uncertainty.
3. **Architecture gate:** boundaries, interfaces and canonical ownership are explicit.
4. **Security gate:** data, permissions, dependencies and execution risks are assessed.
5. **Implementation gate:** change is small, inspectable and documented.
6. **Verification gate:** tests and validators run on the exact candidate revision.
7. **Release gate:** reviewer approval, rollback and status communication are complete.

## 7. Progress reporting

Do not report a single subjective completion percentage. Report separate dimensions:
- scope defined;
- documentation complete;
- implementation present;
- tests run and passed;
- integration validated;
- security reviewed;
- release approved.

Use exact status values and link to evidence. A task may be implemented but not validated.

## 8. Change and maintenance

- Prefer additive, reversible changes.
- Preserve stable IDs and history.
- Use ADRs for consequential architecture decisions.
- Deprecate before removing where compatibility matters.
- Keep generated outputs reproducible and distinguish them from canonical inputs.
- Record exact revision, environment, command and result for validation.
- Maintain recovery and backup procedures.

## 9. Operational scenarios

### Research-to-knowledge
Question → source intake → claim extraction → concept candidate → canonical record → provenance review.

### Design-to-build
Problem → constraints → alternatives → ADR → project/work item → implementation → acceptance tests → evidence.

### Repository/tool intake
Discover → inspect license/security/maintenance → isolate → assess compatibility → approve → integrate behind adapter → test → register maturity.

### AI-assisted task
Define task and boundary → retrieve canonical context → propose DAG → permission review → isolated execution → verify → human review → promote.

### Device-aware local execution
Read minimum device profile locally → check runtime/ABI/memory/storage/thermal compatibility → estimate resource budget → ask before install/download → checksum → offline smoke test → record measurements.

## 10. Acceptance criteria

- Every workflow has named inputs, outputs and gates.
- Parallel work has explicit integration ownership.
- Human approval gates are visible.
- Progress is evidence-based and multidimensional.
- Recovery and rollback are part of consequential changes.
