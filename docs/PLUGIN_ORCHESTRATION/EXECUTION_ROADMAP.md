# JARYAN Plugin Orchestration — Execution Roadmap

**Version:** 0.1.0  
**Execution policy:** branch-isolated; no merge or publication without explicit approval

## Work packages

| ID | Work package | Deliverable | Gate |
|---|---|---|---|
| PO-01 | Baseline audit | Existing registry/schema/runtime map and gap list | Evidence references |
| PO-02 | Capability catalog | Versioned YAML catalog using canonical IDs | Schema + lint validation |
| PO-03 | Workflow compiler | Deterministic DAG validation and plan output | Cycle/missing-dependency tests |
| PO-04 | Policy enforcement | Deny-by-default decision point and grant contract | Negative authorization tests |
| PO-05 | Adapter SDK | discover/inspect/plan/execute/evaluate/revoke/health contract | Contract tests |
| PO-06 | Plugin Creator pipeline | Manifest, skills, app UI and package validation | Reproducible package checks |
| PO-07 | Plugin Eval pipeline | Positive/negative/edge scenario runner and regression reports | Repeatable benchmark |
| PO-08 | REA evidence pipeline | source registry, claim evidence, clean-room implementation trace | Provenance and license audit |
| PO-09 | Personal Control Plane routing | Typed action routing and connector permission map | Connector-specific tests |
| PO-10 | Termux Bridge hardening | workspace root, secret exclusion, origin and write policy | Security regression tests |
| PO-11 | Workbench UI | registry, plan preview, approval queue and evidence views | Responsive and accessibility checks |
| PO-12 | Distribution | local package, MCP host compatibility and optional hosted route | explicit release approval |

## Implementation order

### Phase A — Security and baseline

- Verify merged PR #314 state and current mainline.
- Replace full-HOME file scope with a dedicated workspace by default.
- Deny token/config/SSH/credential paths.
- Add origin validation and bounded request handling for HTTP routes.
- Make write operations opt-in; separate plan from execute.
- Record residual TOCTOU and local-process risks.

### Phase B — Registry and workflow contracts

- Reuse canonical schemas; do not create duplicate registries.
- Add capability catalog entries with truthful maturity and execution state.
- Validate dependencies and workflow DAGs.
- Keep planning read-only.

### Phase C — Runtime adapters

- Add adapter interfaces and a local read-only adapter first.
- Add subprocess/container execution only after isolation controls are tested.
- Keep cloud/network adapters optional and replaceable.
- Use stable IDs and version-pinned manifests.

### Phase D — Evaluation and packaging

- Create scenario suites for each adapter.
- Measure real runtime and token use only with an executable harness.
- Package reproducibly with checksums and provenance.
- Separate local validation, submission readiness, submission, approval and publication.

### Phase E — User interface and device integration

- Extend the existing EKTA Studio and Termux Bridge rather than creating duplicate workbenches.
- Show capability availability, requested permissions, approval state, execution status and evidence.
- Test on the actual Android device and compatible MCP host.
- Native ChatGPT UI is a separate host integration and is not implied by the web dashboard.

## Completion gates

- `PASS`: the exact test or operation ran and produced recorded evidence.
- `FAIL`: the exact test ran and failed.
- `NOT RUN`: no execution evidence exists.
- `BLOCKED`: execution requires an unavailable capability or external user action.

A documentation commit is not an implementation pass. A green CI run does not prove live Termux, remote MCP, or native ChatGPT UI compatibility.
