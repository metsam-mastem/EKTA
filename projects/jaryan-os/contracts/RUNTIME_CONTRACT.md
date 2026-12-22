# Runtime Adapter Contract
**Contract:** JOS-CON-RUNTIME-0001 | **Version:** 0.1.0 | **Status:** PROPOSED

## Purpose
Normalize lifecycle management across heterogeneous execution backends without pretending they provide identical isolation or semantics.

## Required operations
probe(target, requirements) → RuntimeAvailability  
prepare(invocation, policy) → PreparedExecution  
launch(prepared) → ExecutionHandle  
inspect(handle) → ExecutionStatus  
stream(handle, channel, cursor) → EventStream  
cancel(handle, reason) → CancellationResult  
terminate(handle, reason) → TerminationResult  
collect_artifacts(handle) → ArtifactManifest  
cleanup(handle) → CleanupResult

## Required metadata
Adapter ID/version, supported OS/architecture, runtime family/version, isolation class, network model, filesystem model, resource controls, cancellation semantics, artifact handling, known limitations and supported capability ABI.

## Execution states
DISCOVERED → RESOLVED → AUTHORIZED → PREPARED → RUNNING → SUCCEEDED | FAILED | CANCELLED | TIMED_OUT | BLOCKED. Cleanup is separate and must be recorded.

## Invariants
1. Adapter cannot elevate caller authority.
2. Every invocation has unique ID and immutable resolved manifest/version.
3. Timeouts and resource limits are enforced by trusted supervisor where possible.
4. Cancellation is best-effort only when backend cannot guarantee it; report limitation.
5. Environment variables and secrets are allowlisted; secret values redacted from logs.
6. Output schemas validated before downstream workflow use.
7. Runtime isolation level visible to user and policy engine.
8. A child process is not automatically a security sandbox.

## Initial profiles
| Profile | Intended use | Security note |
|---|---|---|
| Host process | Trusted local utilities/developer tools | Weak isolation; strict allowlist |
| Web | UI and remote web services | Browser-origin and connector policy |
| WASI/WASM | Portable constrained extensions | Depends on WASI implementation |
| Python/Node | Development and data tasks | Dependency/filesystem risks |
| OCI container | Later reproducible services | Requires runtime hardening |
| GPU/model | Later inference and compute | Device access and memory quotas |
| Simulation | Domain models | Solver assumptions and validation |
