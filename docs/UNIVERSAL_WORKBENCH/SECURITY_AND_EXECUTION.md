# UWIA — Security and Execution Model

**Status:** PROPOSED / mandatory design constraints

## 1. Trust boundaries

Treat users, agents, repository content, imported files, plugin packages, external APIs, device firmware and remote workers as distinct trust domains. Repository text and model-generated plans are untrusted input.

## 2. Default-deny capabilities

No tool or agent receives access merely because it appears in a toolbox or workspace. Grants are scoped to:
- actor and role;
- adapter and exact version;
- workspace, project and target resource;
- requested operation;
- filesystem paths and network destinations;
- resource/time budget;
- validity period;
- approval reference.

## 3. High-impact operations

Require a fresh, explicit approval bound to the exact target and operation:
- arbitrary shell or package installation;
- writes outside an isolated worktree;
- network transfer of private project data;
- hardware flashing, actuation or device control;
- account, credential or permission changes;
- purchase, billing or paid API usage;
- publishing, deployment, release or canonical merge.

Approvals are not transferable across materially changed targets, arguments or revisions.

## 4. Isolation and resource controls

Use the strongest practical isolation available on each platform: disposable worktree, restricted process, browser sandbox, rootless container or remote worker. Declare residual limitations where a platform cannot provide strong isolation.

Set and enforce CPU, memory, storage, process count, network, GPU and wall-clock budgets. Support cancellation and cleanup. Do not assume Android provides desktop-grade container isolation or unrestricted process control.

## 5. Secrets and data handling

- Never commit secrets, tokens, private keys or credentials.
- Keep secrets in OS or dedicated credential stores; manifests carry references only.
- Redact secrets from logs and model context.
- Classify data before remote transfer.
- Record destination, purpose, payload class and approval for outbound data.
- Browser localStorage is not encrypted secret storage.

## 6. Supply chain and adapter trust

Before enabling an adapter, verify source, maintainer, license, version, release integrity, dependency tree, supported platform and security posture. Pin versions and checksums where feasible. Unknown or unsigned adapters remain disabled or inspection-only.

## 7. Audit and evidence

Record actor, timestamp, workspace, target revision, adapter/version, requested and granted capabilities, approval, arguments summary, outputs, digests, exit status and side effects. Keep credentials and sensitive payloads out of audit records.

Use only these result statuses:
- `PASS`: acceptance criteria satisfied with evidence.
- `FAIL`: executed and did not satisfy criteria.
- `NOT RUN`: no execution evidence.
- `BLOCKED`: execution prevented by a named dependency, permission or environment constraint.

## 8. Recovery and rollback

Before writes, create a recoverable snapshot or Git branch. For non-idempotent operations, require explicit compensation or manual recovery instructions. Restore previews must never replay hardware, payment, publish or deployment actions automatically.
