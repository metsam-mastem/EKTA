# Learning to Collaborate Effectively with AI

**Document ID:** EKTA-HAIC-EDU-0001 · **Status:** PROPOSED

## 1. Learning outcome

A learner should be able to define work, choose a collaboration mode, provide scoped context, evaluate output, authorize actions safely, preserve their expertise and produce reproducible deliverables. The target is system-level AI literacy, not memorizing prompt tricks.

## 2. Competency framework

| Competency | Observable outcome |
|---|---|
| AI literacy | Distinguish model, application, agent, tool, retrieval, memory and runtime. |
| Task framing | Produce objective, scope, constraints and acceptance criteria. |
| Context engineering | Provide relevant, versioned and scoped context. |
| Prompt design | Specify task, authority, constraints, output and validation. |
| Critical evaluation | Separate facts, assumptions, inference and unsupported claims. |
| Tool literacy | Inspect schemas, permissions, side effects and failure modes. |
| Workflow design | Decompose tasks and manage dependencies and gates. |
| Verification | Test outputs independently and report exact status. |
| Memory governance | Store durable information in the correct authority. |
| Security and privacy | Detect injection, leakage and excessive privilege. |
| Reflection | Diagnose quality, trust, workload and learning outcomes. |

## 3. Progressive curriculum

### Level 1 — AI system literacy
Distinguish model/product, prompt/context, chat/persistent memory, tool/agent, agent/workflow, planner/executor, retrieval/canonical knowledge. Exercise: draw the boundary of a research assistant and identify read/write/execute permissions.

### Level 2 — Task and context engineering
Define outcome, scope, acceptance, relevant files/revisions, constraints and unknowns. Exercise: write a task brief that another contributor can execute without the original chat.

### Level 3 — Prompt and interaction engineering
Use `OBJECTIVE + CONTEXT + CONSTRAINTS + METHOD + OUTPUT + ACCEPTANCE + AUTHORIZATION`. Test with examples, counterexamples and ambiguity. Long prompts are not automatically good specifications.

### Level 4 — Critical collaboration
Record an independent judgement where appropriate; ask for alternatives and disconfirming evidence; verify high-impact claims; challenge explanations and source quality. Exercise: compare independent human, AI-assisted and hybrid approaches.

### Level 5 — Workflow and tool orchestration
Learn DAGs, capability discovery, tool schemas, idempotency, retries, cancellation, state persistence, audit and approval gates. Exercise: design a read-only research workflow and specify additional controls required before repository writes.

### Level 6 — Engineering delivery
Practice branch isolation, tests, review, CI, artifact manifests, version pinning, provenance, rollback and handoff. Exercise: deliver a repository change reproducible without chat access.

### Level 7 — Advanced teaming
Study complementarity, shared mental models, trust/reliance calibration, metacognition, skill retention, multi-agent accountability and sociotechnical design.

## 4. Practical prompting

A compact request specifies:
1. objective;
2. context and source authority;
3. constraints and exclusions;
4. method or required checks;
5. output contract;
6. acceptance criteria;
7. permission boundary.

Example: inspect an existing EKTA capability, reuse its canonical registry and schema, do not create a parallel registry, compare declaration with implementation, run available tests, and report PASS/FAIL/NOT_RUN/BLOCKED with evidence. Do not merge or publish.

## 5. Preserve human capability

Use independent first attempts when anchoring risk matters; schedule AI-free practice for skills that must remain available; ask for verifiable examples; predict test outcomes before running; critique AI output; rotate human-led and AI-assisted sequences; measure delayed unassisted retention. Do not add friction to routine tasks where learning is not an objective.

## 6. Team onboarding

Reuse EKTA-DAEES and existing collaboration templates. Include role/authority matrix, project reading order, tool permissions, task examples, evidence vocabulary, privacy/security training, escalation, handoff and cold-start recovery. An AI contributor should pass EKTA-CSE before broader project responsibilities are assigned.

## 7. Assessment

Assess through observable tasks: brief completeness, context relevance, provenance, proposal/implementation distinction, error detection, safe authorization, reproducibility, independent explanation and delayed skill retention. No learner assessment was run by this documentation change.
