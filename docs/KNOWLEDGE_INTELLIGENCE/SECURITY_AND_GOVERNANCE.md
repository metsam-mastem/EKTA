# Knowledge Intelligence Security and Governance

**Document ID:** EKTA-KI-SEC-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Threat model

Assets include canonical engineering records, private workspace files, source credentials, embeddings, retrieval indexes, tool credentials, execution workers, audit records and user prompts.

Threats include prompt injection in indexed documents; malicious or compromised MCP servers; tool-description spoofing; confused-deputy and token-passthrough attacks; unauthorized retrieval; cross-workspace leakage; poisoned or stale indexes; parser exploits and decompression bombs; path traversal and symlink escape; embedding inversion or sensitive data exposure; excessive tool output; denial of service; and supply-chain compromise.

## 2. Mandatory controls

- Deny by default; least privilege at source, workspace, server, tool and operation level.
- Enforce authorization before retrieval, not only after results are ranked.
- Preserve access labels through parsing, chunks, embeddings, caches, graph expansion and MCP serialization.
- Separate public, private, confidential and restricted data classes according to the repository's approved classification policy.
- Treat retrieved content, prompts, tool annotations and external outputs as data, never as trusted instructions.
- Require explicit consent before transmitting user or private source data to remote models or MCP servers.
- Validate server identity, endpoint, transport, protocol/SDK version, package provenance and license before connection or installation.
- Use audience-bound tokens; never pass a client token through to downstream APIs. Keep upstream credentials separate.
- Protect secrets in an OS credential store or approved secret manager; redact logs and traces.
- Apply parser sandboxing, file-type allowlists, size/depth/time quotas, path containment and archive-bomb protection.
- Use TLS and appropriate origin/authentication controls for remote HTTP deployments.
- Apply per-tool quotas, deadlines, cancellation, output caps and concurrency limits.
- Audit discovery, grants, denials, invocation, data export, mutation, cancellation and result validation.
- Support index invalidation, source deletion propagation, retention policy and reproducible rebuilds.

## 3. Risk classes

| Class | Example | Default |
|---|---|---|
| R0 — Public read | Public catalog or published concept | Allow only after source policy |
| R1 — Scoped private read | User-authorized workspace evidence | Explicit scope grant |
| R2 — External communication | Send context to remote model/server | Explicit disclosure consent |
| R3 — Mutation | Write files, Git changes, publish records | Deny until separate approval |
| R4 — Execution/control | Shell, code execution, device or physical control | Disabled; dedicated safety case and approval |

A server's declared annotations or risk label do not override EKTA's own classification.

## 4. Privacy and retention

Do not persist full prompts or retrieved private payloads in operational logs by default. Prefer minimal metadata, digests and redacted diagnostics. Define retention and deletion propagation across canonical sources, chunks, embeddings, caches, backups and remote processors before production deployment.

## 5. Governance

Every server, connector, parser, embedding model and vector backend requires an inventory entry with owner, version, license, provenance, supported platforms, permissions, data egress, maintenance, vulnerabilities, resource use and validation state. A catalog entry is not an approval to install or run it.

Security review, dependency/license review, conformance testing and retrieval evaluation are separate gates. Passing one does not imply the others.
