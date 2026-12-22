# Agent Identity, Authority and Governance
**Contract:** JOS-CON-AGENT-0001 | **Version:** 0.1.0 | **Status:** PROPOSED

## Principal model
An agent is a non-human principal with stable identity, owner, role, project scope, task scope, allowed capabilities, data classifications, resource budget, expiration and audit identity.

## Authority model
- Default deny; grants explicit, scoped and revocable.
- Permissions are intersection of owner grant, project policy, task grant and capability policy.
- Agents cannot grant themselves authority or delegate beyond their own permissions.
- No ambient administrator, shell, browser session, credential store or unrestricted network access.
- Tool discovery does not imply invocation permission.
- Memory partitioned by user, project and task; cross-project retrieval requires explicit authorization.

## Approval classes
| Class | Examples | Control |
|---|---|---|
| A0 Read | Read approved project artifacts | Scoped read grant |
| A1 Reversible local write | Create draft/generated artifact | Scoped write grant and audit |
| A2 External side effect | Send, publish, deploy, purchase, modify remote records | Explicit human approval |
| A3 Destructive/physical/safety | Delete canonical data, flash devices, actuate machinery, safety-critical sign-off | Human approval plus domain safeguards |

## Observability
Every run exposes goal, plan summary, tool requests, policy decisions, outputs, uncertainty, errors and evidence references. Operational traces and concise rationales are required.

## Prompt and data safety
External content, tool outputs, manifests and repository content are untrusted data and cannot override system policy. Secrets never enter model context or evidence payloads. Injection attempts and policy denials are logged.

## Stop and recovery
Operator can pause/revoke an agent. Cancellation propagates to child tasks where supported. Partial effects are enumerated; compensation attempted only when declared and authorized.
