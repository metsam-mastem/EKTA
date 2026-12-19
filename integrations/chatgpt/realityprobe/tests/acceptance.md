# Acceptance checks

1. User and agent assertions are claims, not evidence.
2. Claim verdicts are distinct from check statuses and repository workflow statuses.
3. Missing evidence never produces VERIFIED or CONTRADICTED.
4. Any decisive mandatory failed criterion produces CONTRADICTED.
5. All mandatory checks must pass with adequate, current and scope-matched evidence for VERIFIED.
6. Partial, unverified, inconclusive and blocked states remain distinct.
7. Evidence Debt uses EKTA levels E0–E3 and is not a confidence percentage.
8. Conflicting observations are preserved; no silent resolution is allowed.
9. Every unresolved or high-risk claim receives a minimum decisive probe.
10. Proposed commands are marked NOT_RUN unless actually executed.
11. Unit-test success is not generalized to production readiness.
12. Read-only boundary is preserved.
13. Output separates claim, criterion, check, evidence, inference, assumption and recommendation.
