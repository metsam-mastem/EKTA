# ECCS Fallback Selection Strategy

**Document ID:** EKTA-ECCS-FALLBACK-0001  
**Version:** 0.1.0

## Candidate eligibility

A candidate is eligible only when all required conditions hold:
1. Its status is explicitly `available`.
2. Trust is explicitly established (`trusted=true`).
3. It declares the requested capability.
4. It has every permission required by the task, with grants independently checked by the execution broker.
5. It supports the target platform.
6. It satisfies offline requirements, if any.
7. It is not explicitly excluded by policy.

Missing metadata is a rejection, not an implicit approval.

## Ranking

Eligible candidates are ranked in this order:
1. Explicit operator preference.
2. Higher declared priority.
3. Preferred local execution modes.
4. Stable adapter ID as deterministic tie-break.

Ranking is not a substitute for compatibility or authorization.

## Execution safety

The resolver only returns a decision. Before execution, a separate broker must:
- authenticate the actor and job;
- re-check current adapter health and exact version;
- enforce task-scoped permissions and approvals;
- pin inputs and environment;
- apply filesystem/network/resource limits;
- support cancellation and timeout;
- capture immutable logs and artifact hashes.

## Recovery semantics

- `resolved`: an eligible candidate was selected; no execution is implied.
- `blocked`: no candidate satisfied all constraints.
- Future states such as `running`, `verified`, and `recovered` must be issued only by the corresponding runtime/evidence services.
