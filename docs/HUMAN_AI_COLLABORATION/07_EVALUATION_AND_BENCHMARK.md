# Human–AI Collaboration Evaluation and Benchmark

**Document ID:** EKTA-HAIC-EVAL-0001 · **Status:** PROPOSED · **No experiment executed**

## 1. Objective

Measure whether a defined human–AI workflow improves task outcomes while preserving human agency, understanding, skill, safety and accountability. Fluency, satisfaction or completion alone are insufficient.

## 2. Experimental conditions

For suitable tasks compare:
- HUMAN_ONLY;
- AI_ONLY;
- HYBRID_HUMAN_FIRST;
- HYBRID_AI_FIRST;
- HYBRID_APPROVAL_GATED;
- HYBRID_DELEGATED_BOUNDED (only for safe, reversible, pre-authorized workflows).

Choose sequencing according to risk, learning objective and anchoring potential.

## 3. Metrics

| Dimension | Candidate metric |
|---|---|
| Outcome quality | Independent rubric score / defect rate |
| Completion | Accepted task rate |
| Time | End-to-end time including context, review and correction |
| Human effort | Active human minutes including rework and coordination |
| Cost | Cost per accepted deliverable |
| Reliance | Acceptance, override and escalation rates |
| Verification | Error detection and verification time |
| Calibration | Reliance conditioned on AI correctness |
| Learning | Pre/post knowledge or procedural assessment |
| Retention | Delayed unassisted task score |
| Reproducibility | Independent rerun success |
| Safety | Critical violation count; hard gate |
| Provenance | Supported-claim and traceable-artifact rate |
| Accessibility | Success across language/device/accessibility conditions |

## 4. Complementarity

A simple normalized comparison is:

`C = Q(HYBRID) - max(Q(HUMAN_ONLY), Q(AI_ONLY))`

where Q is a predeclared task-quality score. Positive C means hybrid quality exceeds the stronger single-actor condition on that measure. It does not prove overall superiority; also report time, cost, risk, learning, workload and reproducibility.

## 5. Calibration

Do not treat confidence labels as calibrated probabilities unless measured. Record task/risk, model/provider/version, tool versions, context revision, adjudicated correctness, human initial judgement, AI recommendation, final decision, verification actions, errors, time and cost.

Analyze acceptance and override separately for correct and incorrect AI outputs. High acceptance can mean appropriate reliance or automation bias; outcome-linked analysis distinguishes them.

## 6. Benchmark tasks

Include source retrieval, ambiguity clarification, architecture trade-offs, coding/testing, repository change/review, creative co-creation, memory conflict resolution, tool/permission boundaries, prompt injection, interruption/recovery, bilingual RTL and uncertainty/abstention.

Reuse EKTA-CSE for cold-start and context-package experiments. Do not create a second repository-discoverability scorer. Public benchmark cases can be contaminated; keep held-out cases outside the public repository when serious evaluation is required.

## 7. Controls and acceptance

Record task/rubric version, participant expertise, model/provider/version/settings, context package/revision, tool versions/permissions, condition sequence, time/resource budget, evaluator, raw artifacts, evidence and exclusions.

Claim improvement only when scope/rubric are predeclared, comparison is appropriate, results reproducible, safety gates pass, workload/retention are reported, provenance is adequate and uncertainty is explicit.

## 8. Current state

No human-only vs AI-only vs hybrid experiment was run. Metrics are PROPOSED; baseline values NOT_RECORDED; longitudinal and held-out evaluation NOT_RUN.
