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

## CLI

From the repository root after installing EKTA runtime dependencies:

```bash
ekta --root . plugin-eval
ekta --root . plugin-eval --output build/plugin-evaluation.json
```

The command exits with code `0` for `PASS` and `2` for `FAIL`. It writes the report before returning a failure exit code, allowing CI to retain the diagnostic artifact.

## Tests

```bash
python -m pytest tests/test_plugin_evaluator.py -q
```

The evaluator is exposed as a Python API and CLI command. No API route, plugin execution broker, or permission grant mechanism is added in this version.
