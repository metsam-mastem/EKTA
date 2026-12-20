# Executable Knowledge Catalog

**Catalog reference:** EKTA-EXEC-CATALOG-0001 (canonical declaration: `execution-capabilities.json`)  
**Version:** `0.1.0`  
**Status:** Initial implementation inventory; capability-level verification is not yet asserted.

## Purpose

This catalog provides a machine-readable connection between selected canonical knowledge areas and implementation interfaces already present in EKTA. It is an index, not a second source of implementation truth. Source code remains authoritative for behavior; tests and evidence remain authoritative for verification.

## Current executable surface

The catalog initially registers seven existing capabilities: repository inventory, typed graph export, electronic component identification, embedded engineering calculations, computational geometry, engineering frames, and the Android project generation foundation.

Each record declares:
- stable capability ID and canonical domain/territory crosswalk, with explicit mapping status;
- implementation path and invocation interface;
- inputs and outputs at the currently supportable level;
- execution mode, side effects, and approval requirement;
- separate implementation and verification states.

A record marked `IMPLEMENTED` means an implementation file/interface exists. It does **not** mean the capability has passed runtime validation, is production-ready, or is safe for every environment. The initial verification state is `NOT RUN`.

## Validate the catalog

From the repository root:

```bash
python tools/validate_execution_catalog.py
```

The validator is read-only. It validates the JSON Schema, canonical taxonomy crosswalk, stable-ID uniqueness, approval/side-effect invariants, implementation path containment, and implementation-file existence. It does not import, execute, or grant permissions to catalog targets.

The JSON Schema is at `schemas/execution-capability-catalog.schema.json`.

## Execution contract

1. Discovery and inspection are read-only by default.
2. A declared interface is metadata, not permission to execute it.
3. Any operation with declared side effects or a file-writing execution mode must set required_approval=true. Approval metadata does not itself execute or authorize the operation; a separate approved execution boundary is required.
4. Hardware and physical-process procedures require independent safety constraints, instrument requirements, operating limits, and evidence before being exposed as executable actions.
5. Verification evidence must identify the exact commit, environment, command or procedure, result, and relevant output artifact.
6. Never promote `NOT RUN` to `PASS` based on file existence or documentation.

## Extension workflow

Add a capability only after inspecting its canonical implementation, local specification, safety constraints, and tests. Preserve existing IDs. Add or update tests for validator behavior before extending validator logic. Run the focused tests and full repository suite, then record the exact commit and evidence.

## Known limitations

- The initial catalog is deliberately a partial inventory, not a complete scan of all EKTA domains or modules. Its seven entries map only to existing canonical taxonomy IDs; the catalog does not define a parallel domain vocabulary.
- Module interfaces are indexed without importing or probing them; detailed parameter contracts must be extracted from the implementation and its tests before automation.
- Capability-specific runtime tests and CI execution for this branch are not available through the current GitHub file-editing session; verification remains `NOT RUN`.
