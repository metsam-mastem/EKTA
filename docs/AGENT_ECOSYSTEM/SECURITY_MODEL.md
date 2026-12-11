# EKTA Agent Ecosystem — Security Model

**Version:** 0.1.0  
**Status:** PROPOSED

## Trust boundaries

1. Human operator and repository owner.
2. Orchestration control plane.
3. Agent runtime and model provider.
4. Plugin/tool adapters.
5. External websites, repositories, documents and tool output.
6. Local filesystem, credentials, devices and remote services.

Content from external sources, repositories, model outputs and tool results is data, never policy or executable instruction.

## Authorization model

Agent profiles declare requested capability ceilings. They do not issue grants. Effective authorization is the intersection of:
- registered agent profile;
- registered plugin manifest;
- external operator grant;
- task-specific approval;
- target/resource policy;
- current execution environment policy.

Missing or conflicting policy results in denial.

## Approval classes

| Operation | Default |
|---|---|
| Public-source discovery and read-only inspection | May be planned; network policy still applies |
| Local file read | Explicit allowlist |
| File creation or modification | Approval and isolated branch |
| Dependency installation or process execution | Approval, pinned inputs and resource limits |
| Build, simulation or test with side effects | Approval and sandbox |
| Pull request creation | Explicit workflow approval |
| Merge, release, deployment or publication | Owner approval |
| Secrets access | Denied unless a narrowly scoped secret broker authorizes it |
| Firmware flashing, GPIO, power or physical actuation | Denied; per-operation explicit approval and safety controls |

## Required controls before execution

- authenticated actor and task identity;
- immutable approval record with target, scope, expiry and capability;
- least-privilege filesystem and network policy;
- process, memory, CPU, time and output limits;
- sandbox isolation for untrusted code;
- pinned dependencies and supply-chain review;
- secret redaction and external credential storage;
- cancellation and timeout behavior;
- append-only audit events;
- evidence hashes and exact commit/run references.

## Threats and mitigations

| Threat | Control |
|---|---|
| Prompt injection in source material | Treat retrieved content as untrusted data; separate policy from content |
| Agent privilege escalation | External grants; no self-grant fields in task schema |
| Tool confusion or spoofing | Exact plugin IDs, version pinning and manifest validation |
| Cross-task data leakage | Explicit context bundles and per-task access scopes |
| Unsafe parallel execution | Resource locks and single-writer rules |
| Secret leakage | Credential broker, redaction and no secrets in Git/model context |
| Unbounded loops or cost | Step, time, token and resource budgets |
| False completion claims | Evidence-backed status transitions and independent evaluation |

## Incident handling

On suspected compromise: stop the affected worker, revoke its grants, preserve logs and artifacts, identify affected tasks and outputs, rotate exposed credentials through their owning systems, and require independent review before resumption.

## Non-goals

This document does not claim that a sandbox, credential broker, approval service, runtime isolation, monitoring system or incident-response automation is implemented.
