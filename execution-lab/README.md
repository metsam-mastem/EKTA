# EKTA Execution Lab

**Status:** INDEX / NAVIGATION FOUNDATION  
**Scope:** Repeatable engineering execution, experiments, implementation procedures, and verification evidence.

Execution Lab is a product workspace and navigational home. It does not replace or relocate existing canonical assets.

## Executable knowledge entry point

- [Executable Knowledge Contract](EXECUTABLE_KNOWLEDGE.md) — capability lifecycle, safety boundary, and evidence requirements.
- [Execution Capability Catalog](execution-capabilities.json) — machine-readable mapping from selected knowledge areas to existing implementation interfaces.
- [Catalog JSON Schema](../schemas/execution-capability-catalog.schema.json) — structural contract.
- Validator: `python tools/validate_execution_catalog.py` from the repository root.

The catalog is a partial initial inventory. `IMPLEMENTED` means an implementation path exists; it does not imply runtime verification or production readiness. Initial verification states remain `NOT RUN`.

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
- The executable capability catalog and its read-only validator are linked from this index.
