# JARYAN Policy Engine and Safe Process Adapter Implementation Plan

> For agentic workers: implement task-by-task with TDD in this isolated feature branch.

**Goal:** Add a default-deny policy layer and a minimal read-only Process Adapter that executes only fixed diagnostic commands through the local API.

**Architecture:** Keep policy evaluation independent of HTTP and subprocess mechanics. The Process Adapter owns a static command registry and invokes fixed argument vectors with shell disabled, bounded timeout, controlled working directory and sanitized environment. The API composes policy evaluation before execution and emits bounded invocation evidence.

**Tech Stack:** Python 3.11 standard library; unittest; GitHub Actions.

**Spec:** projects/jaryan-workstation/SECURITY_MODEL.md, ARCHITECTURE.md, API_CONTRACTS.md.

## Global Constraints
- Runtime is local-first and binds to explicit loopback IP addresses only.
- No arbitrary shell, caller-supplied executable, caller-supplied argv, or caller-supplied environment.
- No root, device-control, file-delete, install, network, container or privilege-escalation operation.
- Unknown capabilities are denied by default.
- Process commands are fixed, read-only diagnostics and have a 3-second timeout.
- Process output is capped at 4096 characters per stream.
- Process working directory is the configured runtime data directory, never a caller-selected path.
- All new behavior must have tests that fail before implementation.
- No device wipe, unlock, flash, partition or firmware operations.

## Review Focus
- Unknown command identifier: must return a policy denial and must never spawn a process.
- Malformed JSON or unexpected fields: must be rejected before policy evaluation.
- Process timeout: must return TIMED_OUT with bounded evidence and no traceback.
- Executable unavailable: must return BLOCKED rather than attempt a fallback shell.
- Browser-origin mutation request: must be rejected when Origin does not match the request Host.

### Task 1: Policy Decision Engine
Files:
- Create projects/jaryan-workstation/src/jaryan_workstation/policy.py
- Test projects/jaryan-workstation/tests/test_policy.py

Interfaces:
- Produces PolicyDecision and evaluate_process_request(command_id: str) -> PolicyDecision.
- Decision fields: allowed: bool, decision: str, reason: str, policy_version: str.
- Only registered read-only command identifiers are allowed. Unknown identifiers return BLOCK.

Steps:
1. Write tests for known diagnostic command allow, unknown command deny, and malformed command ID deny.
2. Run policy tests and confirm they fail because the policy module is absent.
3. Implement the minimal immutable decision type and default-deny evaluator.
4. Run policy tests and full suite.
5. Commit Task 1.

### Task 2: Fixed-Registry Process Adapter
Files:
- Create projects/jaryan-workstation/src/jaryan_workstation/process_adapter.py
- Test projects/jaryan-workstation/tests/test_process_adapter.py

Interfaces:
- list_commands() -> list[dict]
- execute(command_id: str, data_dir: Path) -> ProcessResult
- ProcessResult fields: command_id, status, return_code, stdout, stderr, duration_ms.
- Initial registry: python.version maps to [sys.executable, --version]; no caller-supplied command or arguments.
- Process launch uses shell=False, close_fds=True, fixed 3-second timeout, data directory as cwd, and a minimal environment containing only host PATH and a fixed UTF-8 locale when supported.
- Stdout and stderr are truncated to 4096 characters before returning.
- Missing executable and timeout produce BLOCKED and TIMED_OUT results respectively.

Steps:
1. Write tests for registry contents, successful Python version invocation, unknown command denial at adapter boundary, timeout mapping, output truncation and fixed cwd/argv behavior.
2. Run tests and confirm the missing module causes the expected failure.
3. Implement the static registry and bounded subprocess invocation.
4. Run adapter tests and full suite.
5. Commit Task 2.

### Task 3: API Integration, Origin Check and Evidence
Files:
- Modify projects/jaryan-workstation/src/jaryan_workstation/server.py
- Modify projects/jaryan-workstation/contracts/openapi.yaml
- Modify projects/jaryan-workstation/API_CONTRACTS.md
- Modify projects/jaryan-workstation/SECURITY_MODEL.md
- Modify projects/jaryan-workstation/WBS.md
- Test projects/jaryan-workstation/tests/test_jaryan_workstation.py

Interfaces:
- GET /api/v1/processes/commands returns the fixed command registry and policy version.
- POST /api/v1/processes/execute accepts exactly {"command_id":"python.version"}.
- Unknown or denied commands return HTTP 403 with POLICY_DENIED.
- Successful execution returns invocation ID, command ID, status, return code, bounded stdout/stderr, duration and policy version.
- Malformed payloads and extra keys return HTTP 400.
- If an Origin header is present, its scheme/host must match the request Host; requests without Origin remain usable by CLI clients.
- No CORS is enabled.

Steps:
1. Add failing API tests for command discovery, successful fixed command invocation, unknown command denial, extra-field rejection and mismatched Origin rejection.
2. Run tests and confirm expected failures.
3. Integrate policy then process adapter; generate invocation IDs and append JSONL audit records under runtime data directory.
4. Run all unit/integration tests and compile check.
5. Update OpenAPI and engineering documents to match the implemented API.
6. Commit Task 3.

## Completion Criteria
- All unit/integration tests pass in GitHub Actions.
- Python compile check passes.
- No arbitrary shell or caller-controlled argv is exposed.
- No non-loopback bind is possible.
- No device-affecting operation is implemented.
- CI evidence is linked to the exact final commit.
