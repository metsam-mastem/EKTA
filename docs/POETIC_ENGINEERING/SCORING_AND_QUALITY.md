# Mapping Scoring and Quality Assurance
## امتیازدهی، اعتبار و کنترل کیفیت

**Model ID:** EKTA-PE-SCORE-0001  
**Version:** 0.1.0  
**Status:** PROPOSED rubric; weights require expert calibration.

## 1. Never collapse all trust into one number
Maintain independent dimensions:
- source authenticity and provenance;
- creator attribution;
- textual/contextual interpretation;
- engineering model correctness;
- structural/functional mapping strength;
- practical/educational usefulness;
- rights and review status.

A high mapping score cannot repair an unverified source or a weak engineering model.

## 2. Mapping strength score (0–100)
Initial rubric:
| Dimension | Weight |
|---|---:|
| Structural correspondence | 20 |
| Functional correspondence | 20 |
| Relation correspondence | 15 |
| Constraint and boundary alignment | 10 |
| Contextual/textual support | 10 |
| Evidence and provenance completeness | 10 |
| Explicit differences/counterexamples | 5 |
| Interpretive clarity and reproducibility | 5 |
| Practical or educational utility | 5 |
| Total | 100 |

Each dimension is rated 0–5, converted proportionally to its weight. A dimension may be marked NOT_ASSESSED; the total then must be marked INCOMPLETE rather than silently renormalized unless a documented scoring profile explicitly permits it.

## 3. Separate confidence labels
- `LOW`: speculative lead; insufficient evidence.
- `MODERATE`: plausible and reasoned, but important uncertainty remains.
- `HIGH`: strong, reviewed correspondence within a clearly bounded scope.
- `EXPERT_VALIDATED`: reviewed by relevant literary and engineering specialists against explicit criteria.

These labels do not imply historical authorial intent or engineering correctness.

## 4. Mapping maturity
`M0_LEXICAL`, `M1_IMAGISTIC`, `M2_SEMANTIC`, `M3_FUNCTIONAL_STRUCTURAL`, `M4_RELATIONAL_CONSTRAINT`, `M5_GENERATIVE_HYPOTHESIS`. M5 is a hypothesis-generation state, not proof or implementation.

## 5. Hard gates
A mapping cannot be marked VALIDATED if:
- source identity or locator is missing;
- attribution is materially disputed and the mapping depends on author identity;
- engineering concept has no reviewed definition or functional profile;
- mapping has no explicit differences/limits;
- rights status is unknown where publication requires rights;
- no appropriate reviewer exists for a claim that requires specialist adjudication.

## 6. Evaluation protocol
Create expert-labelled sets with positive, weak and negative pairs. Measure precision@k, recall@k, nDCG for retrieval, inter-annotator agreement, calibration, abstention quality, false-positive rate, source attribution accuracy and reviewer time. Evaluate literary quality and engineering usefulness separately using blinded rubrics.

## 7. Initial score for the user's idea
The earlier conversational estimate of 91/100 is an informal strategic-opportunity opinion, not an empirical benchmark. This repository does not adopt it as an official quality score. A more defensible evaluation should score novelty, feasibility, research depth, practical utility, evidence and implementation independently after the prior-art review and prototype tests.
