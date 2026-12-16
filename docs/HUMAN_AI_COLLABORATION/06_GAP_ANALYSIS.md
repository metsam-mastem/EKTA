# Human–AI Collaboration Gap Analysis

**Document ID:** EKTA-HAIC-GAP-0001 · **Status:** RESEARCHED / PROPOSED · **Audit date:** 2026-12-16

## 1. Main finding

EKTA already contains foundations for continuity, task contracts, capability discovery, orchestration, project governance, source provenance and cold-start evaluation. The uncovered gap is the lack of one explicit, teachable and measurable model connecting those mechanisms to human cognition, interaction, trust, learning, authority and sustained collaboration quality.

This is a crosswalk and operating specification, not another runtime or registry.

## 2. Existing coverage and residual gaps

| Topic | Existing authority | Residual gap |
|---|---|---|
| General collaboration | EKTA-MTH-000001 | Human–AI specialization and learning path. |
| Dual-actor execution | EKTA-DAEES | Cross-domain operating guidance and evaluation. |
| Agent/task contracts | Agent Ecosystem and schemas | Human-facing role allocation and review literacy. |
| Tool/workflow policy | Plugin Orchestration | Consent comprehension and reliance evaluation. |
| Cross-system contracts | Engineering Fabric | Complete human working agreement and accountability. |
| Context semantics | DARBAST | Practical relevance filtering and stale-memory handling. |
| Project memory | UPDS / Project Continuity | Clear distinction among product memory, chat history and project memory. |
| Cold-start | EKTA-CSE | Collaboration quality and human learning outcomes. |
| Capability inventory | YEKSOO Capability Genome | Capability declaration versus task-specific validated performance. |
| AI system architecture | AI Systems Engineering Atlas | Co-creation attribution, skill retention and shared mental model. |

## 3. Under-addressed dimensions

1. **Complementarity:** do not assume hybrid work is better. Compare human-only, AI-only and hybrid conditions.
2. **Trust vs reliance:** self-reported trust is not actual appropriate reliance. Measure acceptance, override, verification and error detection against correctness.
3. **Skill retention:** throughput can rise while human capability falls. Measure delayed unassisted performance.
4. **Epistemic over-attribution:** fluent text is not proof of knowledge. Require claim-level evidence.
5. **Explanation reliability:** incorrect explanations can teach false procedures. Evaluate explanation correctness separately.
6. **Anchoring:** early AI suggestions can narrow search. Use human-first judgement or independent alternatives where suitable.
7. **Agency/authority separation:** initiative, execution and decision authority are distinct.
8. **Co-creation attribution:** preserve provenance, contribution history, authorship and applicable IP/licensing review.
9. **Shared mental model:** expose current task state, constraints, decisions and next actions.
10. **Memory lifecycle:** scope, provenance, review dates, conflict handling and deletion are explicit.
11. **Prompt injection:** retrieved content is untrusted data; it cannot override task policy.
12. **Multi-agent accountability:** use actor/task lineage, owner, handoff schema and evidence per transition.
13. **Interruption recovery:** support checkpoints, idempotency, cancellation and safe resume.
14. **Calibration drift:** model/tool/domain changes invalidate old reliability assumptions; requalify.
15. **Oversight quality:** test whether reviewers detect seeded defects; approval is not proof of review.
16. **Cognitive workload:** measure review, rework, context switching and coordination—not only generation time.
17. **Language/accessibility parity:** test Persian RTL/English LTR, technical terminology, device and accessibility conditions.
18. **Privacy/data minimization:** classify data, limit context, obtain consent and govern retention.
19. **Cost/resource externalities:** measure cost per accepted deliverable, compute, energy and human review.
20. **Incident learning:** track recurring causes, near misses, regression examples and post-incident changes.
21. **Benchmark contamination:** use held-out tasks and independent adjudication; separate safety gates from aggregate scores.
22. **Incentive alignment:** do not reward output volume at the expense of quality, learning or safety.
23. **Uncertainty communication:** distinguish source confidence, model uncertainty, evidence status and test result.
24. **Provider portability:** use versioned contracts and cold-start tests to avoid hidden provider dependencies.
25. **Contestability:** provide visible pause, override, appeal, cancellation and recovery.
26. **Anthropomorphism boundary:** describe a professional working alliance without implying human motives or reciprocal feelings.

## 4. Minimum controls

| Control family | Minimum control |
|---|---|
| Goal/scope | Human-confirmed objective and exclusions. |
| Context | Scope- and revision-bound provenance. |
| Capability | Actual schema, version, availability and test evidence. |
| Authority | Least privilege and action-specific approval. |
| Interaction | Correction, disagreement and escalation procedure. |
| Reliability | Task-specific performance and calibration. |
| Human factors | Workload, skill retention and accessibility review. |
| Security | Threat model, injection handling and data minimization. |
| Recovery | Checkpoints, idempotency, cancellation and rollback. |
| Delivery | Provenance, acceptance and reproducible handoff. |
| Learning | Training objectives and independent practice. |

## 5. Priority

Proposed, not measured risk score:
- **P0:** memory scope, project isolation, explicit authority, provenance, approvals and untrusted-data handling.
- **P1:** complementarity, trust/reliance, uncertainty, oversight and shared state.
- **P2:** skill retention, workload, learning, accessibility and language parity.
- **P3:** recovery, drift, cost, incident learning and provider portability.
- **P4:** multi-agent accountability, incentive alignment and longitudinal evaluation.

Before implementing any gap, map it to an existing schema, registry, API, workflow, runtime or governance owner. Extend canonical authorities; do not create competing stores.
