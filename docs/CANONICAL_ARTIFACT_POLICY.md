# EKTA Canonical Artifact and Knowledge Governance Policy

**Status:** PROPOSED for review  
**Effective scope:** all EKTA workstreams, agents, contributors and generated artifacts  
**Date:** 2026-12-09

## 1. Authority

The Git repository `metsam-mastem/EKTA` is the sole canonical, durable source of truth for EKTA-owned work. Chat, memory, temporary tool outputs, local scratchpads, external boards and hosted previews are transient working surfaces. They may help produce artifacts but do not supersede repository records.

Canonical repository: https://github.com/metsam-mastem/EKTA

## 2. Artifact classes

All work products must be stored in an appropriate repository path:

| Artifact class | Preferred location |
|---|---|
| Policies, charters, decisions, governance | `docs/`, `GOVERNANCE.md`, `decision-lab/ADR/` |
| Research notes and raw research logs | `research/` or subsystem `research/` |
| Source inventories and provenance | `references/`, subsystem source registers |
| Encyclopedia concepts and methods | `encyclopedia/` |
| Architecture and contracts | `architecture/`, `schemas/`, subsystem docs |
| Code and executable tools | `runtime/`, `tools/`, `projects/<id>/src/` |
| Tests and fixtures | `tests/`, subsystem `tests/` |
| Drafts and working papers | `drafts/<workstream>/` |
| Diagrams and visual assets | `assets/<workstream>/` or adjacent subsystem folder |
| Benchmarks and experiment evidence | `experiments/<workstream>/` with config, raw results and report |
| Agent runs and orchestration evidence | `orchestration/runs/<workstream>/<run-id>/` |
| Handoffs and state snapshots | `docs/handoffs/` and dated project-state records |

If a suitable path does not exist, create it additively and document the choice. Never use a chat attachment as the only copy of a project artifact.

## 3. Draft lifecycle

Drafts are first-class repository artifacts. Use explicit lifecycle metadata:
- `DRAFT`: incomplete working material; not an approved requirement.
- `RESEARCHED`: source collection and synthesis recorded; claims still need validation.
- `PROPOSED`: coherent proposal awaiting review/decision.
- `APPROVED`: decision owner explicitly accepted the artifact.
- `IMPLEMENTED`: code/content exists in the designated branch/path.
- `VALIDATED`: stated acceptance checks passed on an exact commit.
- `SUPERSEDED`: preserved historical artifact with a recorded successor.
- `BLOCKED`: progress cannot continue until a named dependency is resolved.

Do not delete drafts when a better version exists. Mark the older artifact SUPERSEDED and link the successor. Keep the revision history.

## 4. Intake-to-canonical pipeline

1. Capture the original request, source and context in a work item.
2. Stage raw inputs with provenance, retrieval date, license and integrity hash where applicable.
3. Produce a research note that separates fact, vendor claim, inference, hypothesis and measurement.
4. Create draft architecture/specification or code in a branch.
5. Check canonical IDs, schemas, taxonomy, relations and duplicate content.
6. Write tests/validators before behavior changes; preserve red/green evidence.
7. Run scoped validation and the repository CI workflow.
8. Review scope, source quality, security, license and non-destructive diff.
9. Record exact SHA, checks, review and unresolved gaps in a handoff.
10. Merge only through the repository's existing owner/review policy. Do not merge automatically.

## 5. Preservation and identity

- Add before replacing; extend before restructuring.
- No deletion, rename, bulk move, ID reuse or silent rewrite.
- Existing canonical IDs and controlled taxonomy values remain immutable without a reviewed migration.
- Workstream-local IDs must be namespaced and must not impersonate canonical EKTA IDs.
- Every supersession records predecessor, successor, reason, date and migration mapping.
- Project boundaries are explicit. Cross-project knowledge may be referenced, not silently imported.

## 6. Source and evidence requirements

Each external claim records source URL, title, organization/author, publication/revision date, access date, claim scope and evidence class. Distinguish:
- vendor documentation and marketing claims;
- standards and specifications;
- academic/peer-reviewed evidence;
- independent analysis;
- reproducible local measurements;
- unverified hypotheses.

No source link alone proves a claim. Record exact product generation, SKU, software version and conditions where relevant. Do not copy restricted material or code.

## 7. Agent and orchestration rules

- Every agent run has a workstream ID, run ID, branch, base SHA, objective, allowed paths, inputs, outputs, tests and handoff.
- Parallel workers receive disjoint file ownership. Shared registry edits are serialized by one coordinator.
- Agents may create branches and PRs; no agent may merge to main, change governance/licensing, or publish externally without explicit authorization.
- All tool-produced outputs intended for retention are committed to EKTA or explicitly marked ephemeral.
- An agent report is not evidence until the artifact and exact commit are independently inspected.

## 8. Required handoff record

Every completed or paused run records: objective; decisions; changed paths; added/deleted/renamed counts; exact base/head SHAs; commands/checks and outputs; evidence links; unresolved risks; next action; and whether a PR was opened. Status values must follow the repository's governed vocabulary.

## 9. Exceptions

An artifact may remain outside EKTA only when it is inherently external (for example, an upstream dependency or hosted service) or legally restricted. In that case EKTA stores a source pointer, version/commit pin, metadata, checksum when lawful, license assessment and recovery instructions. This exception does not transfer canonical authority away from EKTA.
