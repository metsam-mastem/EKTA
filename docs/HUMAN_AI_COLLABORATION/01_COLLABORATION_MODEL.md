# Human–AI Collaboration Model

**Document ID:** EKTA-HAIC-MOD-0001  
**Status:** RESEARCHED / PROPOSED · **Version:** 0.1.0

## 1. Definitions

| Term | Operational definition | Boundary |
|---|---|---|
| Human–AI interaction | A person exchanges information or actions with an AI system. | Interaction alone is not collaboration. |
| Human–AI collaboration | Human and AI make coordinated contributions toward an outcome, using feedback and shared task context. | Does not imply equal authority. |
| Human–AI teaming | Sustained collaboration with role allocation, coordination, shared situational understanding and performance evaluation. | More than a single prompt. |
| Co-creation | Human and AI iteratively shape an artifact or idea with review and attributable contributions. | Not unreviewed generation. |
| Complementarity | Combined contributions add measurable value beyond the relevant single-actor baseline. | Hybrid is not automatically better. |
| Automation | A system performs a task with reduced human intervention. | Can remove meaningful participation. |
| Human oversight | Human capacity to evaluate, redirect, substitute, contest, pause or stop a system. | Not a rubber-stamp approval. |
| Shared mental model | Sufficiently aligned understanding of goals, roles, constraints, state and next actions. | Not identical internal representations. |
| Calibrated reliance | Acceptance, verification, override or rejection proportional to demonstrated reliability and task risk. | Not simply high or low trust. |
| Cognitive offloading | Delegation of memory or cognitive work to external aids. | Effects depend on what is offloaded and what is retained. |
| Provenance | Traceable origin and transformation history of information, decisions and artifacts. | More than a citation. |

## 2. Socio-technical system boundary

Analyze the complete work system:

`Human + AI model(s) + context + tools + interface + policies + artifacts + environment + feedback + governance`

Failures can arise in any component or at an interface: stale context, excessive permissions, misleading explanations, poor review, untraceable transformations, or a workflow that improves throughput while eroding human skill.

## 3. Complementary functions

| Work function | Human contribution | AI contribution | Required safeguard |
|---|---|---|---|
| Goal formation | Values, purpose, lived context and risk tolerance | Clarifying questions and alternative framings | Human confirms objective. |
| Context judgement | Tacit knowledge and consequence assessment | Cross-reference and structured synthesis | Surface assumptions and missing context. |
| Recall and search | Knowing what matters | Broad retrieval and indexing | Verify source and coverage. |
| Generation | Intention, taste and domain judgement | Rapid drafts and transformations | Human selection and attribution. |
| Analysis | Critical interpretation | Computation and comparison | Independent checks for material claims. |
| Execution | Authorization and accountability | Bounded repeatable operations | Least privilege, logs and rollback. |
| Evaluation | Acceptance and risk judgement | Test generation and anomaly detection | Inspectable evidence. |
| Learning | Meaning-making and skill development | Scaffolding and practice feedback | Avoid passive answer consumption. |

These are allocation hypotheses, not universal facts. Measure them by task, participant, model, version and operating conditions.

## 4. Agency and autonomy

Describe autonomy using independent dimensions:
- initiative: who starts the next step?
- planning: who decomposes and sequences work?
- selection: who chooses source, model, tool or method?
- execution: who performs the action?
- evaluation: who judges correctness?
- authority: who may commit, publish, spend, delete, deploy or affect a physical system?
- recovery: who may pause, reverse, contain or resume?

A practical teaching spectrum:

| Mode | AI contribution | Human control |
|---|---|---|
| M0 Informational | Explain or retrieve; no external action. | Human directs and acts. |
| M1 Advisory | Propose options and plans. | Human selects and executes. |
| M2 Assisted production | Create drafts, code or artifacts. | Human reviews and accepts. |
| M3 Approval-gated execution | Perform bounded actions after explicit authorization. | Human authorizes exact scope and can intervene. |
| M4 Delegated bounded operation | Run pre-authorized constrained workflow with monitoring and stop conditions. | Human sets policy, reviews exceptions and can revoke. |

M0–M4 are a proposed learning taxonomy, not an EKTA permission schema. Assign a mode per task/action. Initiative does not grant authority.

## 5. Control allocation

Separate AI operative contribution from human evaluative authority. AI may search, draft, transform, plan, run permitted tests and execute bounded operations. The human defines acceptable outcomes, evaluates consequences, authorizes risk-bearing actions, contests results and accepts delivery.

For complex tasks, use a solve–verify asymmetry: the AI may perform difficult generation, while its result is packaged for efficient human inspection through criteria, evidence, diffs, tests, assumptions and failure conditions. Do not treat generated rationales as proof of model-internal reasoning.

## 6. Trust and reliance calibration

Distinguish perceived competence, measured task accuracy, predictability, source integrity, transparency of limitations, recoverability, privacy expectations, willingness to rely and actual reliance behavior.

Reliance depends on task risk, reversibility, model/tool/version, evidence quality, historical performance, novelty and cost of independent verification. Measure acceptance/override rates, error detection, verification time, correction and escalation. Self-reported trust alone is insufficient.

## 7. Collaboration dynamics

`Orient → Propose → Inspect → Challenge → Revise → Authorize → Act → Verify → Reflect`

Handle disagreement as a structured operation:
1. state conflicting claims;
2. identify source and timestamp;
3. distinguish fact, inference, preference and policy;
4. test claims where possible;
5. record unresolved parts;
6. request human adjudication when values, scope or authority are involved.

## 8. Failure modes

| Failure | Symptom | Control |
|---|---|---|
| Automation complacency | Routine outputs stop being checked. | Calibration tasks and independent spot checks. |
| Automation bias | AI recommendation dominates contrary evidence. | Independent judgement and challenge prompts. |
| Algorithm aversion | Useful support is rejected after one error. | Task-specific performance evidence. |
| Epistemic over-attribution | Fluency is mistaken for knowledge. | Claim-level sources and verification. |
| Skill atrophy | Human cannot perform or explain the work unaided. | Unassisted practice and retention checks. |
| Anchoring | First AI option narrows the search space. | Human-first framing or independent alternatives. |
| Rubber-stamp oversight | Approval without meaningful review. | Reviewable evidence bundles and seeded-defect tests. |
| Explanation misinformation | Incorrect explanation teaches a false procedure. | Evaluate explanation separately from answer. |
| Agency ambiguity | Actor and decision owner are unclear. | Explicit actor, action and authority record. |
| Context contamination | Unrelated or malicious context affects work. | Scope-bound context and untrusted-data handling. |
| Memory drift | Old decision or preference is treated as current. | Timestamp, scope and review date. |
| Accountability diffusion | Contributions cannot be attributed. | Provenance, change history and human approver. |

## 9. Professional working agreement

Use existing collaboration charter and team-working-agreement templates. Add, where relevant: objective, success criteria, AI role and limits, permitted tools, project boundaries, read/write/execute scope, approval gates, evidence expectations, privacy and memory rules, disagreement procedure, correction protocol and session handoff. Review the agreement when model, tool, risk or project context materially changes.
