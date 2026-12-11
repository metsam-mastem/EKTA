# Executable Knowledge Integration

**Integration ID:** EKTA-EXEC-INTEGRATION-0001  
**Version:** 0.2.0  
**Status:** IMPLEMENTATION / CI VALIDATION PENDING

## Objective

Make EKTA knowledge operational without introducing a duplicate capability registry. Knowledge becomes executable only through an explicitly declared processing engine, a concrete implementation interface, a bounded input/output contract, tests, and revision-bound evidence.

## Canonical ownership

This integration reuses existing authorities:

- `schemas/processing-engine.schema.json` defines the engine contract.
- `orchestration/processing-engines.yml` is the canonical processing-engine catalog.
- `runtime/ekta_runtime/processing.py` validates engine declarations and creates deterministic plan-only pipeline plans.
- `runtime/ekta_runtime/processing_adapters.py` provides the explicitly allow-listed in-process adapter protocol and provenance result envelope.
- `enablement/registry.yml` remains the cross-cutting engineering capability registry.
- `schemas/engineering-enablement-registry.schema.json` and `tools/validate_enablement.py` remain authoritative for engineering enablement declarations.
- Domain-specific schemas, tests, and runtime modules remain owned by their existing subsystems.

This integration does not create another engine registry, capability namespace, taxonomy, execution authorization service, or canonical data store.

## Knowledge-to-execution contract

Each knowledge-to-execution path must establish:

1. **Knowledge source:** canonical record, source identity, revision and provenance.
2. **Executable specification:** problem definition, assumptions, units, constraints, preconditions and acceptance criteria.
3. **Engine mapping:** existing `engine_id`, version, input/output types, execution mode, risk class and dependencies.
4. **Implementation mapping:** repository-relative module paths that exist at the target revision.
5. **Invocation boundary:** an explicit adapter or CLI/API contract. Catalog metadata alone never triggers imports or execution.
6. **Verification:** unit/integration tests, domain validation, boundary cases and reproducible evidence.
7. **Result envelope:** input/output digests, engine/version, execution status, actor, source reference and timestamps where applicable.
8. **Operational controls:** side-effect declaration, permission scope, approval requirement, resource limits and recovery behavior.

## Execution states

Keep these facts separate:

- **Declaration maturity:** PROPOSED, PARTIAL, IMPLEMENTED, VERIFIED, BLOCKED or DEPRECATED.
- **Implementation status:** NOT_IMPLEMENTED, PARTIAL or IMPLEMENTED.
- **Run status:** PASS, FAIL, NOT_RUN or BLOCKED.
- **Authorization:** independently evaluated; never inferred from registration or implementation status.

A file existing is not proof of correct behavior. A passing schema check is not a runtime test. A plan is not execution. A successful execution is not engineering validation unless domain-specific acceptance criteria also pass.

## Current runtime boundary

The processing registry and pipeline planner are read-only and plan-only. The processing adapter registry uses explicit in-process allow-list registration and enforces engine declaration, version, risk and execution-mode constraints. No dynamic module loading is implied by catalog entries.

External workers, arbitrary command execution, persistent job scheduling, hardware actuation, firmware flashing, deployment, paid external APIs, destructive file operations and canonical knowledge promotion remain outside this integration's automatic execution authority.

## Automated implementation mapping audit

Run:

```bash
python tools/validate_processing_engine_implementations.py
python -m pytest tests/test_processing_engine_implementations.py -q
```

The audit validates the existing processing-engine JSON Schema and catalog, duplicate engine IDs, implementation-status/module consistency, repository path containment and existence of every declared implementation path. It is read-only and never imports or executes mapped modules.

## Expansion sequence

1. Close implementation-path drift between engine declarations and repository files.
2. Add engine-specific input/output schemas and typed invocation contracts.
3. Connect existing domain tests to engine acceptance criteria.
4. Register only adapters whose safety, side effects and provenance are explicit.
5. Produce reproducible result/evidence artifacts tied to exact source revisions.
6. Add domain-specific computation and simulation only after reference models and test vectors exist.
7. Design isolated worker execution separately; do not extend plan-only orchestration by implication.
