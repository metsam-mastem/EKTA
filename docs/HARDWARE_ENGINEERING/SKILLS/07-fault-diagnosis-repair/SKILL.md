# HES-SK-007 — Fault Diagnosis and Repair Engineering

**Version:** 0.1.0 · **Mode:** PLAN_ONLY · **Risk:** HIGH

## Objective
Diagnose hardware faults systematically, preserve evidence and select repair, reuse or replacement actions based on safety, economics and confidence.

## Inputs
Device identity and history; symptoms; board photographs; schematic if available; failure conditions; prior repairs; safe access and isolation information.

## Procedure
1. Record symptoms, environment, event timeline and affected functions.
2. Inspect visually for damage, corrosion, contamination, cracked joints and thermal evidence.
3. Identify hazardous energy sources, stored charge, batteries and isolation requirements.
4. Form competing fault hypotheses and rank by evidence, not intuition.
5. Select non-destructive tests first; define expected outcomes and stop conditions.
6. Verify component identity and ratings through EID and manufacturer sources.
7. Distinguish failed part, upstream cause and collateral damage.
8. Estimate repairability, replacement cost, parts availability and reliability impact.
9. Plan repair only after isolation, skill/tool suitability and risk review.
10. After repair, repeat functional and safety-relevant verification; document residual risk.

## Outputs
Fault tree; hypothesis/test matrix; evidence log; repair/reuse/recycle recommendation; parts and labor estimate; post-repair test report.

## Verification
A repair is not validated by visual improvement or power-on alone. Acceptance requires defined functional tests and relevant safety checks.

## Stop conditions
Mains/high voltage, damaged lithium battery, unknown stored energy, hazardous materials, insufficient isolation or lack of competent equipment/supervision. Escalate rather than improvise.
