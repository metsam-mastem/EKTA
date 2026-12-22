# UAPGE — Security Model

**Document ID:** EKTA-SEC-UAPGE-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Threat model

UAPGE processes potentially hostile archives, project files, manifests, templates, dependencies and build outputs. Principal risks include archive path traversal, symlink escape, decompression bombs, malicious build hooks, dependency confusion, license incompatibility, secret leakage, destructive overwrite, command injection, compromised toolchains and unintended signing or installation.

## 2. Required controls

1. Inspect archives before extraction; reject absolute paths, traversal entries, unsafe symlinks, duplicate normalized paths and excessive file count/expanded size.
2. Enforce workspace containment for all reads and writes.
3. Use non-destructive output semantics; never recursively delete an existing destination.
4. Treat source and pack contents as data during inspection; do not execute scripts or hooks.
5. Validate manifests against pinned JSON Schemas.
6. Resolve dependencies only from configured sources and record exact versions/hashes.
7. Check license and provenance before copying or redistributing external material.
8. Execute fixed programs with argument arrays, bounded timeouts, cancellation and sanitized environment.
9. Require explicit approval for dependency installation, network access, build/test process execution, signing, device installation and publishing.
10. Keep signing credentials outside Git, manifests, logs and distributable archives.
11. Redact secrets and preserve bounded logs and process exit codes.
12. Generate SBOM/checksum evidence when the relevant implementation exists.

## 3. Default-deny capability policy

| Capability | Default |
|---|---|
| Read and inspect source | Allowed within selected workspace |
| Extract archive | Approval after safe archive preflight |
| Write generated files | Preview + explicit destination policy |
| Overwrite/delete | Denied |
| Execute project scripts | Denied |
| Download/install dependencies | Denied |
| Network access | Denied |
| Build/test subprocess | Explicit approval |
| Sign package | Explicit separate approval |
| Install on device/system | Explicit separate approval |
| Publish/release | Disabled in 0.1 |

## 4. Security acceptance tests

Required tests include archive traversal, symlink escape, zip bomb limits, duplicate paths, destination collision, no source mutation, shell metacharacter handling, timeout/cancellation, non-zero exit propagation, secret redaction, dependency pinning and approval-gate enforcement. These tests are not yet implemented for UAPGE.
