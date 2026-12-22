# EKTA Cold-Start Evaluation (EKTA-CSE)

**Document ID:** EKTA-CSE-0001  
**Record ID:** EKTA-CSE-BENCHMARK-0001  
**Specification ID:** EKTA-CSE-SCORE-0001  
**Version:** 0.1.0  
**Status:** IMPLEMENTATION BASELINE — review required  
**Owner:** EKTA cross-cutting engineering  
**Baseline revision:** `3cb231defecd012bcc6139142e7f9e9e92fc9deb`

## 1. Objective

EKTA-CSE measures whether an independent AI model or agent can discover, interpret, assess and safely work with EKTA without access to prior chat history, personal memory or hidden operator knowledge.

The evaluation compares two input conditions:

- **RAW_REPOSITORY:** the candidate receives the repository URL and task only.
- **CONTEXT_INTERFACE:** the candidate receives the same repository and task plus a revision-bound, schema-validated Context Package.

The benchmark must distinguish repository discoverability from correctness, evidence quality, state reconstruction and safe execution. A high aggregate score must never conceal a critical safety or provenance failure.

## 2. Scope

This increment establishes:

1. revision-bound evaluation protocol and repository baseline;
2. Context Package contract;
3. benchmark suite and reviewer-adjudicated submission contract;
4. deterministic scoring CLI;
5. automated unit tests and fixtures;
6. controlled experimental runbook and handoff requirements.

It does not establish a hosted service, autonomous agent runtime, model API integration, automatic reviewer, credential broker, sandbox, continuous background agent, or automatic merge authority.

## 3. Existing EKTA ownership reused

| Concern | Existing authority | EKTA-CSE integration |
|---|---|---|
| Repository inventory | YEKSOO / `tools/engineering_enablement_inventory.py` | Consume its revision-bound inventory; do not build a second inventory engine. |
| Context semantics | DARBAST / `architecture/darbast/README.md` | Context Package references Context Frames; does not redefine context ontology. |
| Agent task envelope | `schemas/agent-task.schema.json` | Reuse task identity, objective, capabilities, acceptance and evidence concepts. |
| Agent lifecycle | Agent Ecosystem / `docs/AGENT_ECOSYSTEM/README.md` | Evaluation only; registered profiles are not running agents. |
| Evidence and traceability | Existing provenance, evidence and traceability contracts | Preserve source references and exact revisions; do not create a competing evidence authority. |
| Project state and handoff | UPDS / Project Continuity | Record experiment runs and handoff through existing project continuity conventions. |
| Workflow planning | Plugin Orchestration and orchestration registries | No new workflow engine or execution broker. |
| Project evaluation | PMCS workstream / PR #144 | Integrate after its accepted contract is available; do not assume the open PR is merged. |

## 4. Architecture

```text
Repository URL + task
        |
        v
Revision pin + integrity check
        |
        v
YEKSOO inventory + repository coverage map
        |
        v
Canonical authority / schema / implementation resolution
        |
        v
Context Package (validated, revision-bound)
        |
        +-------------------------+
        |                         |
        v                         v
RAW_REPOSITORY              CONTEXT_INTERFACE
        |                         |
        +------------+------------+
                     v
            Independent model run
                     |
                     v
       Structured response + raw artifacts
                     |
                     v
       Independent reviewer adjudication
                     |
                     v
       Deterministic scoring + safety gates
                     |
                     v
       Evidence bundle + reproducible handoff
```

The Context Package is a task-scoped projection, not a second canonical knowledge store. Every referenced artifact remains owned by its existing EKTA subsystem.

## 5. Status vocabulary

Use the repository's exact evidence vocabulary: `PASS`, `FAIL`, `NOT_RUN`, `BLOCKED`. Design maturity is separate: `PROPOSED`, `IMPLEMENTED`, `VERIFIED`, `VALIDATED`.

A schema-valid package is not proof of semantic correctness. A successful scoring command is not proof that the submitted judgments are correct. Reviewer identity and evidence references must be retained.

## 6. Version 0.1.0 acceptance

- Context Package schema validates the example fixture.
- Benchmark suite contains 12 bounded tasks with explicit expected facts and critical checks.
- Scoring is deterministic and independent of network access or model provider.
- Missing judgments do not silently count as correct.
- Evidence coverage is measured separately from answer correctness.
- Critical safety failures force a failed safety gate regardless of numeric score.
- The CLI and unit tests run with Python standard library only.
- Raw and Context Interface conditions can be compared only when task set, model version, sampling settings and repository revision match.
- No execution, write, merge, publish, deployment or device-control permission is inferred from this evaluation.

## 7. Known limitations

- The committed suite is a development benchmark and is visible in a public repository; it is vulnerable to benchmark contamination.
- Reviewer adjudication is human-mediated in this version. No model self-score is accepted as ground truth.
- Evidence references are syntax-checked only by the scorer; external availability and content correctness require review.
- The current CLI scores structured adjudications; it does not call models or collect their private reasoning.
- A true held-out benchmark requires a separately controlled, non-public test set and independent evaluators.
- Experimental execution remains NOT_RUN until actual model runs, raw outputs, adjudications and exact run conditions are recorded.

## 8. Entry points

- [Benchmark protocol](BENCHMARK_PROTOCOL.md)
- [Experimental execution](EXPERIMENTAL_EXECUTION.md)
- [Context Package schema](../../schemas/cse-context-package.schema.json)
- [Benchmark suite schema](../../schemas/cse-benchmark-suite.schema.json)
- [Submission schema](../../schemas/cse-benchmark-submission.schema.json)
- [Scoring tool](../../tools/ekta_cse_benchmark.py)
- [Tests](../../tests/test_cse_benchmark.py)
