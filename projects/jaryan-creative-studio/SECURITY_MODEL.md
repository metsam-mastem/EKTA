# JARYAN Creative Studio — Security and Rights Model

**Revision:** 0.1.0  
**Status:** PROPOSED; implementation enforcement incomplete

## 1. Trust boundaries

- User/browser ↔ Studio API.
- Agent ↔ task planner and policy service.
- Planner ↔ execution broker.
- Broker ↔ local process/container.
- Broker ↔ remote provider.
- Application ↔ filesystem/object storage.
- Source asset ↔ generated derivative.
- Model/adapter package ↔ host runtime.

All provider responses, model outputs, prompts embedded in media, metadata, files and agent messages are untrusted input.

## 2. Default-deny capabilities

| Capability | Default | Approval |
|---|---|---|
| DISCOVER / INSPECT / VIEW | allowed where data scope permits | no |
| IMPORT | denied until source and storage scope validated | user action |
| EDIT / BUILD / SIMULATE | denied | explicit scoped grant |
| NETWORK / REMOTE_INFERENCE | denied | per-provider and per-project grant |
| FILESYSTEM_WRITE / PROCESS_SPAWN | denied | sandbox-specific grant |
| EXPORT | denied until destination and data policy validated | user action |
| PUBLISH | denied | explicit human approval per artifact and destination |
| SECRET_READ | denied to agents and model prompts | broker-only secret injection |

No install, package manager, model download, weight download, account creation, payment, subscription, deployment or publishing operation is authorized by this project configuration.

## 3. Filesystem and process controls

- Resolve paths under an approved project root; reject traversal and symlink escape.
- Use temporary output directories and atomic promotion after validation.
- Never overwrite source assets; derived outputs receive new immutable IDs.
- Enforce maximum bytes, dimensions, duration, frame count, process count, CPU/GPU memory and wall-clock time.
- Run untrusted adapters in a sandbox/container/VM when execution is enabled.
- No arbitrary shell command or dynamic import from model/adapter metadata.
- Cancellation and timeout must terminate child process trees and record evidence.

## 4. Network and cloud controls

- Network access is disabled unless an adapter and provider are explicitly allowlisted.
- Remote inference requires data-classification check, destination/provider approval, region review and cost ceiling.
- Do not silently upload local assets, prompts containing confidential content or project metadata.
- Provider credentials are injected by a broker from an OS secret store; never stored in Git, manifests, logs or agent context.
- Provider-specific retention/training terms must be recorded before sensitive data transfer.

## 5. Media rights and safety

Track source owner/creator, acquisition method, consent where applicable, license/permission, territory, expiry, allowed transformations, attribution and publication rights. Unknown rights block publication. Model output does not automatically establish rights clearance. Preserve provenance for reference images, voices, music and likenesses. Voice cloning and identity-sensitive transformations require documented authorization.

## 6. Supply chain

Pin adapter versions and checksums; record model card, weight source, license text, dependencies, vulnerability status and source commit. Review license compatibility for commercial use and redistribution. Do not equate open weights with OSI-approved open source. No model or adapter is installed automatically.

## 7. Audit events

Record actor, project, resource revision, task, requested/granted capabilities, approval, adapter/model version, input/output hashes, provider request ID, resource usage, cost, state transitions and timestamps. Redact secrets and sensitive payloads.

## 8. Threat scenarios

Prompt injection through source media; malicious project manifest; path traversal; poisoned model/LoRA; arbitrary adapter code; GPU/CPU exhaustion; remote data exfiltration; provider cost runaway; unauthorized voice/likeness use; license violation; stale approval replay; artifact substitution before publication.

Mitigations include strict schema validation, content scanning, sandboxing, capability isolation, resource quotas, hash-bound approvals, immutable lineage, explicit data egress grants and human publication review.

## 9. Residual risks

Sandbox implementation, authenticated identity, secret broker, provider retention review, license counsel, media safety classifier and audit-log tamper resistance are NOT_IMPLEMENTED in this initial slice. No production execution is authorized until these controls are implemented and independently tested.
