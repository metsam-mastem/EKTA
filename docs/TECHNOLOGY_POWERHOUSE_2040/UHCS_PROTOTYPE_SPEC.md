# TP2040 — UHCS Software Prototype Specification

**Document ID:** EKTA-TP2040-UHCS-SPEC-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — implementation not started  
**Related program:** Technology Powerhouse 2040  
**Product status:** Candidate hypothesis; not an approved product commitment

## 1. Objective

Define the smallest falsifiable software prototype for the Universal Heterogeneous Compute System (UHCS) hypothesis. The prototype tests whether a local tool can describe available compute resources, execute bounded workloads, capture reproducible measurements, and produce evidence suitable for workload-placement decisions.

This is not a universal scheduler, compiler, device driver, hardware fabric, cloud service, or production runtime.

## 2. Validation questions

1. Can the tool inventory a documented subset of local compute resources without privileged access?
2. Can it execute the same workload through at least two execution profiles and preserve the exact configuration?
3. Can it produce repeatable measurements with raw results and explicit limitations?
4. Can a user understand why a placement was selected or rejected?
5. Does the evidence improve a real workload decision enough to justify further product discovery?

A negative result is valid and may trigger pivot or stop.

## 3. MVP scope

### Included

- Local command-line interface.
- Resource inventory for host OS, architecture, logical CPU count, Python/runtime version, and available memory when exposed safely by the operating system.
- Explicit capability descriptors with source, confidence, and unsupported fields.
- Workload manifest with input, resource requirements, timeout, and execution profile.
- Local CPU execution adapter.
- Deterministic simulator adapter for testing placement logic; simulator output must never be reported as physical hardware performance.
- Two deterministic workloads: bounded matrix multiplication and structured JSON transformation.
- Benchmark repetitions, warm-up control, wall-clock duration, Python allocation peak where measurable, exit status, and raw output capture.
- Machine-readable JSON result plus a concise Markdown report.
- Reproducible run manifest with software versions, configuration, workload/input hashes, and timestamp.
- Explainable policy decision: eligible targets, rejected targets, reasons, and selected target.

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
| Workload catalog | Validate workload manifests | No arbitrary shell command by default |
| Policy evaluator | Filter eligible execution profiles | Deterministic and explainable |
| Adapter interface | Execute a bounded workload | Explicit capability declaration and timeout |
| Benchmark harness | Repeat and measure runs | Raw data retained; no inferred power metric |
| Evidence exporter | Emit JSON and Markdown artifacts | Stable IDs, hashes, environment and status |

The prototype is a single local process. Components are modules, not mandatory services.

## 5. Initial data contracts

### Resource descriptor

Required fields:
- `resource_id`: stable identifier within one inventory snapshot.
- `resource_type`: host_cpu, simulator, or a future explicitly supported type.
- `capabilities`: typed capability list.
- `limits`: known limits only; unknown values are null, not guessed.
- `discovery_method`: exact method or API used.
- `observed_at`: timestamp.
- `evidence`: source and confidence for each discovered property.

### Workload manifest

Required fields:
- `workload_id` and `version`.
- `entrypoint`: allow-listed internal workload identifier, not arbitrary shell text.
- `input_digest` and deterministic input parameters.
- `requirements`: minimum capabilities and resource bounds.
- `timeout_seconds`.
- `measurement_profile`: warm-up count, measured repetitions, and metrics requested.

### Run record

Required fields:
- `run_id`, `workload_id`, `resource_id`, `adapter_id`.
- `configuration_digest`, `input_digest`, and environment fingerprint.
- Per-repetition duration, status, and captured output digest.
- Allocation metric only where measured with a documented method.
- `decision_trace`: eligible, rejected, and selected profiles with reasons.
- Final status: PASS, FAIL, NOT RUN, or BLOCKED.

Schema ownership must be reconciled with existing EKTA schemas before implementation; these field lists are design requirements, not authorization to create a parallel canonical schema.

## 6. CLI contract

Proposed commands:

- `uhcs inventory --format json`
- `uhcs workloads list`
- `uhcs plan --workload <id> --input <manifest>`
- `uhcs run --manifest <path> --output <directory>`
- `uhcs report --run <run-id> --format markdown`
- `uhcs validate --run <run-id>`

The first release must not accept arbitrary shell commands as workload entrypoints. Output paths must be explicit or use a documented local default. Existing files must not be overwritten without an explicit overwrite flag.

## 7. Acceptance test contract

| Test ID | Requirement | Expected result |
|---|---|---|
| UHCS-AT-001 | Inventory on supported host | Required host fields reported; unavailable fields marked unknown |
| UHCS-AT-002 | Inventory without elevated privileges | Completes without requesting root or changing system state |
| UHCS-AT-003 | Deterministic workload repeat | Same input and configuration produce equivalent output digest |
| UHCS-AT-004 | Workload timeout | Run terminates within configured bound and records timeout |
| UHCS-AT-005 | Unsupported resource | Planner rejects it with a specific reason; no fallback claim |
| UHCS-AT-006 | Simulator execution | Result is explicitly labelled simulated and excluded from hardware-performance claims |
| UHCS-AT-007 | Benchmark record | Raw repetitions, environment, hashes, configuration and metrics are preserved |
| UHCS-AT-008 | Explainable placement | Eligible/rejected targets and selection reason are exported |
| UHCS-AT-009 | Reproducibility | A second run can be reconstructed from the saved manifest and fixture |
| UHCS-AT-010 | Failure handling | Adapter error is recorded; partial output is not marked PASS |
| UHCS-AT-011 | Safe output handling | Existing output is not silently overwritten |
| UHCS-AT-012 | Schema validation | Invalid manifests fail before workload execution |

No test is PASS until executed and its evidence path is recorded.

## 8. Measurement protocol

- Record host and software environment before each benchmark batch.
- Use deterministic fixtures and publish their generation parameters.
- Perform configurable warm-up runs separately from measured repetitions.
- Preserve every raw repetition; report median, minimum, maximum, and sample count.
- Report wall-clock time and memory-allocation measurements separately.
- Do not infer watts, joules, thermal behavior, or total system memory use from process allocation data.
- Compare profiles only when workload, input, environment and measurement procedure are equivalent.
- Mark results NOT COMPARABLE when those conditions differ.

## 9. Security and reliability constraints

- Read-only discovery by default.
- No privilege escalation, arbitrary command execution, network access, package installation, or device writes in MVP.
- Strict manifest validation and bounded input sizes.
- Per-workload timeout and bounded output capture.
- Explicit error states; no silent fallback to a different adapter.
- Local evidence storage; no telemetry upload.
- Dependency and license review before adding third-party packages.

## 10. Implementation sequence

1. Inspect and reuse applicable EKTA schemas, test conventions and runtime boundaries.
2. Record an architecture decision confirming schema ownership and the initial supported host.
3. Implement manifest validation and deterministic workload fixtures.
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

All implementation and acceptance tests: **NOT RUN**.  
Customer validation: **NOT RUN**.  
Hardware acceleration adapters: **OUT OF SCOPE**.  
Product approval: **PENDING EVIDENCE**.
