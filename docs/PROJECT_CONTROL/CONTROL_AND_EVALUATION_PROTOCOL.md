# PMCS Control and Evaluation Protocol

**Document ID:** EKTA-PMCS-PRO-0001  
**Canonical PMCS record:** [Project record](../../upds/pmcs/projects/EKTA-PRJ-PMCS-0001.yml)  
**Version:** 0.2.0  
**Status:** IMPLEMENTED FOUNDATION

UPDS owns project-scoped records; EKTA owns reusable engineering methods and taxonomies. Every project record defines identity, lifecycle, owner, approval authority, scope, baseline, work packages, dependencies, milestones, ten acceptance dimensions, risks and review date.

The ten gate dimensions are IDENTITY, BASELINE, SCOPE, OWNERSHIP, DEPENDENCIES, DELIVERY, QUALITY, RISK, GOVERNANCE and CONFIGURATION. Each must occur exactly once. PASS requires PASS evidence carrying a revision or immutable artifact identity. Any FAIL evidence prevents PASS. Missing or unbound evidence downgrades a claimed PASS to NOT RUN. NOT APPLICABLE is valid only for an optional gate with a rationale. Required-gate evaluation is non-compensatory: FAIL dominates BLOCKED, which dominates NOT RUN; all required gates must otherwise pass.

The validator checks structure and evidence metadata only. It does not certify evidence truth, legal status or engineering correctness. It is read-only and does not mutate issues, pull requests, baselines or releases.

TEIR: TEST → EVALUATE → IDENTIFY DEVIATION → CORRECT → RETEST → RE-EVALUATE. Human approval remains mandatory for baselines, critical-risk acceptance, spending, merge, release and deployment.
