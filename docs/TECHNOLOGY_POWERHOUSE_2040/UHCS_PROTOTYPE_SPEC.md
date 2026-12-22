# TP2040 — UHCS Software Prototype Specification

**Document ID:** EKTA-TP2040-UHCS-SPEC-0001  
**Version:** 0.1.0  
**Status:** IMPLEMENTED — bounded local prototype source; validation incomplete  
**Related program:** Technology Powerhouse 2040  
**Product status:** Candidate hypothesis; not an approved product commitment

## 1. Objective

Define the smallest falsifiable software prototype for the Universal Heterogeneous Compute System (UHCS) hypothesis. The prototype tests read-only host inventory, bounded deterministic CPU workloads, reproducible run metadata, and local result export. It does not yet test heterogeneous placement or real accelerator execution.

This is not a universal scheduler, compiler, device driver, hardware fabric, cloud service, or production runtime.

## 2. Validation questions

1. Can the tool inventory a documented subset of local compute resources without privileged access?
2. Can it execute deterministic workloads and preserve exact input/configuration digests and per-run measurements?
3. Can it produce repeatable measurements with raw results and explicit limitations?
4. Can the local evidence support a later, separately gated workload-placement experiment?
5. Does the evidence improve a real workload decision enough to justify further product discovery?

A negative result is valid and may trigger pivot or stop.

## 3. MVP scope

### Included

- Local command-line interface.
- Resource inventory for host OS, architecture, logical CPU count, Python/runtime version, and available memory when exposed safely by the operating system.
- Explicit capability descriptors with source, confidence, and unsupported fields.
- Versioned built-in workload profiles with bounded parameters, resource requirements, timeout, and execution profile; no user-supplied executable entrypoints.
- Local CPU execution adapter.
- Deterministic reference profile for checking workload correctness; it is not a simulator and must never be reported as target-hardware performance.
- Two deterministic workloads: bounded matrix multiplication and structured JSON transformation.
- Benchmark repetitions, warm-up control, wall-clock duration, Python allocation peak where measurable, exit status, and raw output capture.
- Machine-readable JSON result plus a concise Markdown report.
- Reproducible run manifest with software versions, configuration, workload/input hashes, and timestamp.
- Explicitly bounded parameters and deterministic output digests; workload-placement policy is deferred.

### Excluded

- Kernel modules, root access, firmware flashing, device actuation, or automatic driver installation.
- GPU/NPU/FPGA execution until a device-specific adapter and test environment are separately approved.
- Distributed execution, remote agents, cloud resources, online telemetry, account management, and billing.
- Claims of universal compatibility, energy efficiency, or performance superiority.
- New EKTA registry, taxonomy, graph, runtime, laboratory broker, or project-control system.

## 4. Logical architecture

| Component | Responsibility | Required boundary |
|---|---|---|
| CLI | Validate commands and present results | No implicit privileged actions |
| Inventory | Discover explicitly supported host properties | Read-only; unsupported values remain unknown |
| Capability model | Normalize resource descriptors | Versioned schema; provenance per field |
| Workload catalog | Expose allow-listed built-in workload profiles | No arbitrary shell command or user-supplied executable entrypoint |
| Policy evaluator | Filter eligible execution profiles | Deterministic and explainable |
| Adapter interface | Execute a bounded workload | Explicit capability declaration and timeout |
| Benchmark harness | Repeat and measure runs | Raw data retained; no inferred power metric |
| Evidence exporter | Emit JSON and Markdown artifacts | Stable IDs, hashes, environment and status |

The prototype is a single local process. Components are modules, not mandatory services. Current source implements inventory, built-in workload execution, measurement capture and local export only; the policy evaluator, adapter framework, target selection and simulator are not implemented.

## 5. Existing EKTA contract reuse

The prototype must not introduce a parallel canonical schema or ID namespace.

| Need | Existing authority | Prototype use |
|---|---|---|
| Plugin/adapter descriptor | `schemas/plugin-manifest.schema.json` and `orchestration/plugins.yml` | Reference only if/when a reviewed adapter is registered; no registration or execution in this prototype slice |
| Workflow plan | `schemas/plugin-workflow.schema.json` and Plugin Orchestration planner | Optional plan-preview crosswalk only; the current planner does not execute code |
| Execution boundary | UEIL architecture and Plugin Orchestration | Keep prototype local and bounded; do not extend the canonical runtime or bypass approval/sandbox gates |
| Claim provenance | `schemas/claim.schema.json` | Use only for scoped claims that need canonical tracking |
| Test/benchmark evidence | `schemas/evidence.schema.json` | Emit one evidence record per actual test/benchmark result, bound to exact revision, environment, method, status and artifact |
| Lifecycle traceability | `schemas/traceability-link.schema.json` | Link requirements to tests/evidence through existing predicates where records are formally registered |
| Quality and source evaluation | `docs/QUALITY_AND_EVIDENCE.md` and REA | Apply existing evidence classes and source-quality dimensions |

### Prototype-local data

- Resource inventory is an ephemeral read-only observation, not a new canonical resource registry.
- Workloads are built-in, versioned fixtures selected by identifier; no arbitrary manifest-defined executable code.
- Raw per-run measurements are immutable experiment artifacts. They are not promoted to canonical records without review.
- A local run record and Markdown summary are emitted. Canonical test/benchmark evidence must be separately reviewed and conform to `schemas/evidence.schema.json`; automatic canonical evidence registration is not implemented.
- Do not mint `EKTA-CLM`, `EKTA-EVT`, or `EKTA-TRC` identifiers independently. Follow the existing allocation and collision-check process.

The current Plugin Orchestration implementation supports registry validation and deterministic DAG plan preview only. It does not provide an execution broker, authenticated grants, persistent jobs, sandboxing, or third-party adapter execution. The UHCS prototype must not imply or silently implement those missing capabilities.

## 6. CLI contract

Proposed commands:

- `uhcs inventory --format json`
- `uhcs workloads list`
- `uhcs plan --workload <id>`
- `uhcs run --workload <id> --output <directory>`
- `uhcs report --run <run-id> --format markdown`
- `uhcs validate --run <run-id>`

The current prototype does not accept arbitrary shell commands, executable manifests, or dynamically loaded plugins. Workload parameters are bounded and validated by the built-in profile. Output paths are explicit. Existing run artifacts are not overwritten unless the explicit `--overwrite` option is supplied.

## 7. Acceptance test contract

| Test ID | Requirement | Expected result |
|---|---|---|
| UHCS-AT-001 | Inventory on supported host | Required host fields reported; unavailable fields marked unknown | NOT RUN |
| UHCS-AT-002 | Inventory without elevated privileges | Completes without requesting root or changing system state | NOT RUN |
| UHCS-AT-003 | Deterministic workload repeat | Same input and configuration produce equivalent output digest | NOT RUN |
| UHCS-AT-004 | Workload timeout | Run terminates within configured bound and records timeout | NOT RUN |
| UHCS-AT-005 | Unsupported resource | Planner rejects it with a specific reason; no fallback claim | NOT RUN |
| UHCS-AT-006 | Reference profile | Result is explicitly labelled as a host reference run, not a simulator or target-hardware benchmark | NOT RUN |
| UHCS-AT-007 | Benchmark record | Raw repetitions, environment, hashes, configuration and metrics are preserved | NOT RUN |
| UHCS-AT-008 | Explainable placement | Eligible/rejected targets and selection reason are exported | NOT RUN |
| UHCS-AT-009 | Reproducibility | A second run can be reconstructed from the saved manifest and fixture | NOT RUN |
| UHCS-AT-010 | Failure handling | Adapter error is recorded; partial output is not marked PASS | NOT RUN |
| UHCS-AT-011 | Safe output handling | Existing output is not silently overwritten | NOT RUN |
| UHCS-AT-012 | Schema validation | Invalid manifests fail before workload execution | NOT RUN |

No test is PASS until executed and its evidence path is recorded.

## 8. Measurement protocol

- Record host and software environment before each benchmark batch.
- Use deterministic fixtures and publish their generation parameters.
- Perform configurable warm-up runs separately from measured repetitions.
- Preserve per-repetition wall-clock duration, allocation peak and output digest; the current prototype does not preserve full workload payloads.\n- Report median, minimum, maximum, and sample count when the report implementation is extended; current Markdown report reports median only.
- Report wall-clock time and memory-allocation measurements separately.
- Do not infer watts, joules, thermal behavior, or total system memory use from process allocation data.
- Compare profiles only when workload, input, environment and measurement procedure are equivalent.
- Mark results NOT COMPARABLE when those conditions differ.

## 9. Security and reliability constraints

- Read-only discovery by default.
- No privilege escalation, arbitrary command execution, network access, package installation, or device writes in MVP.
- Strict built-in parameter validation and bounded input sizes.
- Built-in workload size bounds; explicit timeout and bounded raw-output capture are not implemented yet.
- Explicit error states; no silent fallback to a different adapter.
- Local evidence storage; no telemetry upload.
- Dependency and license review before adding third-party packages.

## 10. Implementation sequence

1. Inspect and reuse applicable EKTA schemas, test conventions and runtime boundaries.
2. Record an architecture decision confirming that this is a bounded local experiment, not a new runtime or canonical schema.
3. Implement built-in workload parameter validation and deterministic fixtures.
4. Implement read-only inventory and capability descriptors.
5. Implement CPU and simulator adapters behind one narrow interface.
6. Implement policy evaluation and decision trace.
7. Implement benchmark capture and evidence export.
8. Execute acceptance tests on a documented host.
9. Conduct a small user evaluation against an existing manual workflow.
10. Decide continue, pivot, or stop using technical and customer evidence.

## 11. Exit criteria for the prototype gate

The prototype may pass its technical gate only when:
- All applicable UHCS-AT tests have recorded results and evidence.
- At least two workloads execute reproducibly on the documented host.
- Unsupported capabilities fail closed and are clearly reported.
- Benchmark output is traceable to exact inputs and environment.
- No privileged or external side effect occurs.
- A reviewer can reproduce one result from the exported evidence bundle.

Passing this gate does not establish product-market fit, production readiness, or superiority over existing tools.

## 12. Current status

Prototype source: **IMPLEMENTED**.\nFocused isolated local harness: **8/8 PASS** for the test harness copy.\nRepository CI run **48733950382: SUCCESS** on revision `62d8c426bb6fbcc146171d3ff6b3f4e0ad8c3153`; unit/runtime tests, pytest integration/adapter tests and documentation validation completed successfully. This result is revision-bound and does not validate unimplemented UHCS acceptance criteria.\nFull UHCS acceptance contract: **NOT RUN / PARTIAL IMPLEMENTATION**.  
Customer validation: **NOT RUN**.  
Hardware acceleration adapters: **OUT OF SCOPE**.  
Product approval: **PENDING EVIDENCE**.
