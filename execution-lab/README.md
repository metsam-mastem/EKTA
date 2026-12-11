# EKTA Execution Lab

**Status:** INDEX / NAVIGATION FOUNDATION  
**Scope:** Repeatable engineering execution, experiments, implementation procedures, and verification evidence.

Execution Lab is a product workspace and navigational home. It does not replace or relocate existing canonical assets.

## Executable knowledge entry point

- [Executable Knowledge Integration](EXECUTABLE_KNOWLEDGE.md) — maps knowledge to existing engine contracts, implementation interfaces, tests and evidence.
- Canonical engine contract: `schemas/processing-engine.schema.json`.
- Canonical engine catalog: `orchestration/processing-engines.yml`.
- Runtime planner and registry: `runtime/ekta_runtime/processing.py`.
- Explicit adapter protocol and provenance result: `runtime/ekta_runtime/processing_adapters.py`.
- Cross-cutting capability registry: `enablement/registry.yml`.

No parallel capability or engine registry is introduced. Execution Lab links to the canonical owners above.

## Connected sources

- `workflows/` — knowledge intake, maintenance, and publishing workflows.
- `projects/` — subsystem-specific implementations and project work.
- `tools/` — validators, graph builders, and engineering utilities.
- `tests/` and `projects/ves/tests/` — executable checks and regression suites.
- `templates/` — reusable work-item and collaboration templates.
- `decision-lab/` — approved decisions and constraints that govern execution.
- `docs/QUALITY_AND_EVIDENCE.md` — evidence and verification rules.

## Standard execution record

Every reusable procedure should state:
1. Stable ID, title, owner/maintainer, status, and revision.
2. Purpose, scope, exclusions, prerequisites, and safety constraints.
3. Required inputs, expected outputs, dependencies, and environment.
4. Ordered steps with commands or reproducible actions.
5. Acceptance criteria and measurable verification method.
6. Failure modes, rollback/recovery, and escalation path.
7. Evidence: exact source revision, environment, commands, result, logs/artifacts, and limitations.
8. Related concepts, decisions, standards, sources, and tests.

## Lifecycle

`PROPOSED → REVIEWED → APPROVED → EXECUTABLE → VERIFIED → MAINTAINED`

The lifecycle above is a workspace workflow proposal. It does not replace the repository's existing record-status vocabularies. Approval, implementation, and verification remain separate facts.

## Non-duplication rule

Do not copy an existing workflow, project implementation, tool, or test into this directory. Add a governed index or cross-reference to the canonical location. Any future relocation requires a separate migration proposal, path mapping, link update, preservation check, and owner review.

## Initial acceptance

- This index exists and is linked from the unified architecture.
- Existing assets remain in their current paths.
- No execution procedure is claimed to be complete merely because this index exists.
- Executable knowledge links resolve to the canonical processing and enablement registries.
