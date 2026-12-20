# WBR Security and Acceptance Requirements

## Trust boundaries

Model output, task payloads, repository content, third-party packages, container images and remote workers are untrusted. A valid task schema does not authorize an operation.

## Mandatory controls

- Bearer authentication with a high-entropy secret; store it outside Git and rotate it.
- Keep the API loopback-bound until TLS, reverse proxy, rate limiting, identity and remote access controls are reviewed.
- Use allowlisted operation IDs; never accept arbitrary shell text as an executable command.
- Enforce path normalization, file count, byte limits, CPU, RAM, storage, process count and wall-clock limits.
- Use per-job disposable workspaces and deny-by-default network egress.
- Never mount the host Docker/Podman socket into untrusted jobs.
- Keep credentials out of task payloads, environment dumps, model context and logs.
- Bind approvals to exact operation, target, input revision, arguments and expiry.
- Record actor, timestamps, adapter versions, policy result, exit status, artifact digest and side effects.
- Verify artifact digest on download and restore.
- Pin dependencies and base images; generate SBOM and preserve license notices.

## Current vertical slice controls

- Only `package_text_files` is enabled.
- UTF-8 text files only; maximum 32 files, 1 MB per file and 4 MB total.
- Reject absolute paths, traversal, backslashes, drive paths and reserved manifest namespace.
- Reject duplicate case-insensitive paths.
- Do not overwrite an existing task artifact.
- Require configured bearer token; fail closed if absent or shorter than 32 characters.
- No arbitrary command or generated-code execution.

## Acceptance matrix

| ID | Criterion | Evidence required | Current status |
|---|---|---|---|
| WBR-AC-001 | Task contract rejects unknown fields and unsupported operations | Unit test | Implemented; CI pending |
| WBR-AC-002 | Unsafe paths and duplicate paths rejected | Unit test | Implemented; CI pending |
| WBR-AC-003 | ZIP manifest and SHA-256 match actual bytes | Unit test | Implemented; CI pending |
| WBR-AC-004 | API denies missing/invalid token | API test | Implemented; CI pending |
| WBR-AC-005 | Offline run works with outbound network blocked | Isolated host test | NOT RUN |
| WBR-AC-006 | Hybrid egress approval and provider failover | Integration test | NOT RUN |
| WBR-AC-007 | Online worker sandbox and quota enforcement | Security/integration test | NOT RUN |
| WBR-AC-008 | Arbitrary code execution is sandboxed | Adversarial test suite | BLOCKED; execution adapter not implemented |
| WBR-AC-009 | Clean install, backup and restore | Recovery drill | NOT RUN |

## Release gates

Do not enable subprocess/container execution until a separate execution-adapter ADR, threat model, policy integration, resource quota tests, egress tests and cancellation/recovery tests are reviewed. No merge, deployment, paid API use or public release is authorized by this foundation change.
