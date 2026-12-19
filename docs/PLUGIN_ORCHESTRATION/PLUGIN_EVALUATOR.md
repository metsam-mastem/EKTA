# EKTA Plugin Registry Evaluator

**Version:** 0.1.0  
**Mode:** Static, deterministic, non-executing  
**Implementation:** `runtime/ekta_runtime/plugin_evaluator.py`

## Scope

The evaluator validates the canonical `orchestration/plugins.yml` registry against `schemas/plugin-manifest.schema.json`, checks registry-wide deny-by-default policy, resolves plugin dependency references, detects dependency cycles, and validates repository-relative input/output schema references.

It does not import plugin modules, execute tools, spawn processes, access devices, contact remote services, verify signatures, grant permissions, or certify runtime behavior.

## Result contract

The function `evaluate_plugin_registry(root)` returns a JSON-serializable report with:

- `status`: `PASS` when static checks have no errors; otherwise `FAIL`.
- `mode`: always `static_non_executing`.
- `execution_enabled`: always `false`.
- `findings`: deterministic, sorted findings with stable codes.
- `checks`: separate static checks and explicit `NOT RUN` states for runtime execution, external evidence and permission-grant verification.

A static `PASS` is not a runtime safety or compatibility certification. Evidence-dependent and environment-dependent checks remain `NOT RUN` until a separate evidence verifier and controlled runtime test harness exist.

## Run

From the repository root:

```bash
python -m pytest tests/test_plugin_evaluator.py -q
```

The evaluator is currently a Python API module. No API route, CLI command, plugin execution broker, or permission grant mechanism is added in this version.
