# HEXA Security and Permission Model

## Trust boundaries

1. User-selected source roots.
2. Browser sandbox and browser-granted handles.
3. Native runtime adapters (desktop, Android/Termux, Linux).
4. MCP and third-party connectors.
5. Remote workers and model providers.
6. Acquired third-party repositories, packages, models and datasets.

## Mandatory controls

- Default-deny filesystem and shell capabilities.
- Canonical path resolution; reject traversal and symlink escapes.
- Separate read, write, execute, delete, network and device permissions.
- Per-resource and per-workflow scopes; no manifest grants permissions.
- Explicit approval for destructive writes, deletion, external publication and remote execution.
- Worker CPU, memory, storage, network, wall-clock and output-size quotas.
- Download staging, checksum validation, archive path validation and malware scanning where available.
- No secrets in Git, logs, manifests, prompts or evidence artifacts.
- MCP tools are treated as privileged adapters; tool descriptions and remote content are untrusted data.
- Third-party source code is not copied into the product unless license and compatibility review permit it.

## Integrity failure

A digest mismatch is a security/integrity event, not an ordinary missing-resource warning. The resource is quarantined and dependent execution is blocked. Other unrelated resources and workflows continue.

## Audit

Record actor, action, resource, scope, decision, approval reference, runtime, timestamp and result. Do not record secret values.

## Approval boundaries

Repository branch creation and additive files are permitted within the feature branch. Default-branch changes, repository rename, deletion of existing paths, merging, release publication and irreversible external actions remain separate operations with explicit evidence and owner confirmation at the operation boundary.