# YEKSOO Engineering Enablement — Governance
**Document ID:** YEE-GOV-0001 · **Status:** PROPOSED — subordinate to EKTA governance

## Authority order
1. EKTA repository governance and maintainer decisions.
2. Accepted EKTA ADRs and canonical subsystem contracts.
3. Canonical schemas, taxonomies, identity and evidence registries.
4. YEKSOO Enablement charter, architecture and accepted ADRs.
5. Capability registry and generated reports.
6. Chat summaries, temporary agent context and unreviewed drafts.

YEKSOO cannot override EKTA governance or assign itself authority over another subsystem.

## Change classes
| Class | Example | Required control |
|---|---|---|
| Documentation | Clarification/navigation | Link and consistency validation |
| Registry | Capability, owner, maturity | Schema/path/evidence validation |
| Knowledge | Concept, source, taxonomy | Existing EKTA review and provenance |
| Architecture | New service/contract | ADR, impact analysis, compatibility and tests |
| Execution | External tool/project mutation | Least privilege, approval, audit, rollback |
| Security | Permission, secret, sandbox, dependency | Security review and tests |
| Release/commercial | Package, license, distribution | Explicit license and maintainer approval |

## Change control
Add before replacing; extend before restructuring. Preserve files, IDs, aliases, evidence and history. Do not silently deduplicate; create candidate alias/crosswalk and review. No direct canonical write from ingestion or AI inference. Use feature branches and reviewable PRs. Green CI does not equal product acceptance or release approval. Every change includes scope, affected paths, non-goals, risks, acceptance criteria, tests, evidence and rollback.

## Evidence
Use PASS, FAIL, NOT_RUN, BLOCKED for check results. Maturity is independent. Record exact commit SHA, tool/version, command, environment, timestamp, result and artifact references.

## Conflict resolution
Preserve source records; classify conflict as identity, scope, version, context, units, lifecycle or source quality; record competing claims and provenance; identify canonical owner; resolve through owning subsystem's review/ADR; add aliases, supersession links or migration mappings. Never silently overwrite.

## Parallel work
Parallel tasks require disjoint file ownership and explicit dependency boundaries. Shared schemas/registries/entry points have one integrator. Integrate sequentially after focused checks.
