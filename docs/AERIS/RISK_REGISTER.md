# AERIS Initial Risk Register

**Document ID:** AERIS-RISK-0001  
**Version:** 0.1.0  
**Status:** OPEN — preliminary risks

| Risk ID | Risk statement | Initial severity | Mitigation / evidence required | Status |
|---|---|---|---|---|
| AER-R-001 | Parallel AERIS control plane duplicates EKTA orchestration, registries or policy | HIGH | Ownership crosswalk; reuse decision; architecture review | OPEN |
| AER-R-002 | Agent profile is mistaken for executable/authorized agent | HIGH | Explicit lifecycle states; dispatch-time policy; negative tests | OPEN |
| AER-R-003 | In-memory task state is lost on process failure | HIGH | Durable state machine, atomic checkpoints and recovery drills | OPEN |
| AER-R-004 | Retry duplicates a non-idempotent side effect | CRITICAL | Idempotency keys, effect ledger, compensation and no automatic retry by default | OPEN |
| AER-R-005 | Untrusted source or model output triggers code execution or prompt injection | CRITICAL | Data/instruction separation, no execution during discovery, sandbox and allowlists | OPEN |
| AER-R-006 | Sensitive data enters logs, artifacts or model context | HIGH | Data classification, redaction, reference-only payload logging and tests | OPEN |
| AER-R-007 | Concurrent writers corrupt shared canonical resources | HIGH | Single-writer locks, optimistic concurrency and conflict tests | OPEN |
| AER-R-008 | Completion is declared for an incomplete or changing source | HIGH | Revision-bound scope, independent observer and completion certificate | OPEN |
| AER-R-009 | Hidden dependency or environment drift breaks reproducibility | HIGH | Lockfiles, SBOM, pinned toolchains and clean-environment runs | OPEN |
| AER-R-010 | Resource exhaustion from recursive discovery or unbounded loops | HIGH | Depth, size, time, worker, disk, CPU and memory budgets | OPEN |
| AER-R-011 | Platform adapters behave inconsistently across OS/architecture | MEDIUM | Compatibility matrix and target-specific CI | OPEN |
| AER-R-012 | CI status is green while critical behaviors remain untested | HIGH | Requirement-to-test coverage matrix and independent assurance | OPEN |
| AER-R-013 | Open PRs and stale base branches cause integration regressions | HIGH | PR/path/dependency census; serialized integration; exact-SHA validation | OPEN |
| AER-R-014 | Third-party dependencies introduce vulnerabilities or incompatible licenses | HIGH | Provenance, license inventory, vulnerability review and OpenSSF checks | OPEN |
| AER-R-015 | Multi-tenant SaaS boundary leaks data or execution privileges | CRITICAL | Defer SaaS until identity, tenant isolation, quotas, audit and security review are complete | OPEN |

## Risk handling rules

- Severity is qualitative and preliminary; do not interpret it as a quantified probability.
- No numeric aggregate score overrides a CRITICAL or mandatory gate.
- Every risk requires an owner, trigger, mitigation, residual risk and evidence before closure.
- Preserve risk history and link corrective actions to exact revisions.
