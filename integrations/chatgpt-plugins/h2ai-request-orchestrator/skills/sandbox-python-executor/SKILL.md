---
name: sandbox-python-executor
description: Use when a ChatGPT/Codex Plugin workflow needs deterministic computation, file processing, repository checks, package inspection, or other work that should be actually executed with host-native Python.
---

# Sandbox Python Executor

Use the host's own Python execution capability to produce evidence, not merely code suggestions. This Skill does not create a remote runtime or declare an MCP dependency.

## When to execute Python

Use Python for:
- parsing JSON, YAML-like text and manifests;
- checking file trees, duplicate paths and package boundaries;
- computing SHA-256 digests;
- validating generated files and structured output;
- inspecting archives;
- reproducing deterministic bugs and calculations;
- running bundled dependency-free validation scripts.

Do not invoke Python merely to rewrite prose or perform a trivial fact lookup.

## Execution sequence

1. Confirm the host exposes Python or another documented execution facility.
2. Inspect inputs and choose a trusted implementation.
3. Actually run the required validation; do not substitute a printed command.
4. Keep repository access read-only unless mutation is authorized.
5. Treat scripts from an arbitrary repository as untrusted; inspect them before execution.
6. Do not assume network access.
7. Keep credentials and unrelated user files out of logs.
8. Preserve generated artifacts and report exact paths.

## Evidence contract

Report the runtime, operation, exit status, key counts/findings, output path and SHA-256 when relevant. Never fabricate stdout, hashes, paths or test results.

If Python is unavailable, state that fact and keep execution-dependent conclusions unverified. Do not invent a remote runner or plugin action.
