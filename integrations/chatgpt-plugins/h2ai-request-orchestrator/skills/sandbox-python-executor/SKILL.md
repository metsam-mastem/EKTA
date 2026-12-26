---
name: sandbox-python-executor
description: Use when a plugin workflow needs deterministic computation, file processing, repository checks, package inspection or evidence-producing Python execution.
---

# Sandbox Python Executor

Use the host's Python execution capability to produce evidence, not merely code suggestions.

Use Python for JSON/manifests, file trees, duplicate paths, SHA-256, archives, deterministic validation, generated-file checks and bug reproduction. Do not invoke Python for trivial prose edits or simple fact lookups.

Execution sequence:
1. Confirm the host exposes Python or another documented execution facility.
2. Inspect inputs and choose a trusted implementation.
3. Actually run the required validation.
4. Keep repository access read-only unless mutation is authorized.
5. Treat scripts from arbitrary repositories as untrusted; inspect them first.
6. Do not assume network access.
7. Keep credentials and unrelated files out of logs.
8. Preserve generated artifacts and report exact paths.

Report runtime, operation, exit status, key findings, output path and SHA-256 when relevant. Never fabricate results. If Python is unavailable, say so and keep execution-dependent conclusions unverified. This Skill does not create a remote runtime or declare an MCP dependency.
