# Executable Knowledge Catalog

**Document ID:** EKTA-EXEC-CATALOG-0001  
**Version:** `0.2.0`  
**Status:** Initial implementation inventory; capability-level verification is not yet asserted.

## Purpose

This catalog provides a machine-readable connection between selected canonical knowledge areas and implementation interfaces already present in EKTA. It is an index, not a second source of implementation truth. Source code remains authoritative for behavior; tests and evidence remain authoritative for verification.

## Current executable surface

The catalog initially registers seven existing capabilities: repository inventory, typed graph export, electronic component identification, embedded engineering calculations, computational geometry, engineering frames, and the Android project generation foundation.

Each record declares:
- stable capability ID and domain mapping;
- implementation path and invocation interface;
- inputs and outputs at the currently supportable level;
- execution mode, side effects, and approval requirement;
- separate implementation and verification states;
- optional `processing_engine_ids` references to the canonical `orchestration/processing-engines.yml` registry. A mapping is accepted only when the engine declares the same implementation module.

A record marked `IMPLEMENTED` means an implementation file/interface exists. It does **not** mean the capability has passed runtime validation, is production-ready, or is safe for every environment. The initial verification state is `NOT RUN`.

## Validate the catalog

From the repository root:

```bash
python tools/validate_execution_catalog.py
```

The validator is read-only. It enforces the JSON Schema, checks stable-ID uniqueness, implementation path containment and file existence, and validates every declared processing-engine reference against the canonical engine registry and shared implementation path. Unmapped capabilities are reported as coverage gaps, not silently assigned. It does not import, execute, or grant permissions to catalog targets.

The JSON Schema is at `schemas/execution-capability-catalog.schema.json`.

## Execution contract

1. Discovery and inspection are read-only by default.
2. A declared interface is metadata, not permission to execute it.
3. Any operation that writes project files, changes hardware state, accesses credentials, invokes external services, incurs cost, or deploys must have an explicit capability contract and approval boundary.
4. Hardware and physical-process procedures require independent safety constraints, instrument requirements, operating limits, and evidence before being exposed as executable actions.
5. Verification evidence must identify the exact commit, environment, command or procedure, result, and relevant output artifact.
6. Never promote `NOT RUN` to `PASS` based on file existence or documentation.

## Extension workflow

Add a capability only after inspecting its canonical implementation, local specification, safety constraints, and tests. Preserve existing IDs. Add or update tests for validator behavior before extending validator logic. Run the focused tests and full repository suite, then record the exact commit and evidence.

## Known limitations

- The initial catalog is deliberately a partial inventory, not a complete scan of all EKTA domains or modules.
- Module interfaces are indexed without importing or probing them; detailed parameter contracts must be extracted from the implementation and its tests before automation.
- The current engine mapping is intentionally partial: graph export and geometry/frame capabilities are linked; EID, embedded calculations, inventory and Android project generation remain unmapped until a matching canonical engine and implementation contract are established.
- Capability verification remains `NOT RUN` until a capability-specific test or controlled runtime check produces evidence. CI validates the catalog contract and traceability references; it does not automatically verify domain-level engineering correctness.
