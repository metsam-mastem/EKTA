# H2AI Request Orchestration — Governance and Authority

**Document ID:** EKTA-H2AI-GOV-0001  
**Version:** 0.1.0

## 1. Authorization model

Authorization is evaluated for a specific actor, action, target, scope, environment and time. A broad statement such as "full authority" does not silently authorize every future high-impact operation or unrelated target.

## 2. Capability levels

| Level | Capability | Default handling |
|---|---|---|
| A0 | Answer and reason from available context | Direct response |
| A1 | Read, list, search and inspect | Allowed within available scope |
| A2 | Draft, plan and generate non-external artifacts | Allowed when requested |
| A3 | Create files or modify an isolated branch/workspace | Requires clear task authorization |
| A4 | Execute tests, builds and bounded local processes | Requires supported runtime and resource policy |
| A5 | External writes, connected account changes, network publication or PR creation | Explicit action authorization |
| A6 | Merge, publish, deploy, spend money, delete, flash hardware or control devices | Separate explicit approval at point of action |

Authorization to inspect is not authorization to modify. Authorization to create a branch is not authorization to merge. Authorization to create a plugin privately is not authorization to publish it publicly.

## 3. Default policy

- Deny by default when target, permission or capability is uncertain.
- Use least privilege and bounded target paths.
- Separate plan preview from execution.
- Recheck authorization immediately before side effects.
- Record approval references and exact targets.
- Do not infer user approval from silence, prior broad language or a successful plan.
- Preserve existing artifacts and history.
- Do not reveal secrets or place them in Git, logs or model context.

## 4. Repository governance

For EKTA:
- Read AGENTS.md and relevant subsystem documentation before changes.
- Use additive feature branches.
- Avoid modifying main directly.
- Do not delete, rename or bulk-move existing assets.
- Reuse canonical schemas, registries, IDs and ownership.
- Create a draft PR for review when appropriate.
- Do not merge or publish without explicit approval.
- Record commit SHA, changed paths, tests and remaining blockers.

## 5. External and physical actions

Fresh point-of-action approval is required for:
- sending messages or emails;
- uploading private data to an external provider;
- changing account permissions or credentials;
- purchases, billing and paid API use;
- publishing, deployment and release;
- deleting or overwriting data;
- hardware flashing, actuation, energizing, measurement or device control.

Approvals are bound to the exact action and target. Material changes require renewed approval.

## 6. Data classification

At minimum classify data as:
- PUBLIC: intended for public distribution.
- INTERNAL: project or business material not intended for public release.
- CONFIDENTIAL: sensitive business, personal or access-controlled material.
- SECRET: credentials, private keys, tokens and authentication material.

Secrets are never placed in repository artifacts, plugin packages, conversation transcripts or ordinary evidence records. Confidential data is not transferred remotely without explicit policy and user authorization.

## 7. Risk gates

Assess:
- reversibility;
- external visibility;
- data sensitivity;
- financial cost;
- physical safety;
- account and permission impact;
- legal/licensing exposure;
- runtime isolation;
- blast radius;
- ability to recover.

If any high-impact dimension is unresolved, stop at planning or inspection and report BLOCKED.
