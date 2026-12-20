# EKTA Change Ledger Protocol

**Protocol ID:** `EKTA-PROT-LEDGER-0001`

## 1. Objective

Maintain a durable, append-only record of supported repository events and model/agent-authored changes. The ledger complements Git history; it does not replace Git, pull-request reviews, signed commits, branch protection, or CI artifacts.

## 2. Capture channels

| Channel | Captures | Evidence quality |
|---|---|---|
| Git commit history | committed file changes, author/committer metadata, commit SHA | platform/Git evidence |
| GitHub Actions event ledger | supported push, PR, issue, release and workflow events | platform event snapshot |
| Agent change manifest | task intent, model/tool declaration, operations, decisions, tests | agent-declared; verify independently |
| CI/test reports | executed checks and outcomes | execution evidence |
| Manual audit record | reviewer findings and evidence references | reviewer-declared |

## 3. Repository paths

- Event snapshots: `.ekta/change-ledger/events/YYYY/MM/DD/<event-id>.json`
- Agent manifests: `governance/change-manifests/YYYY/MM/<task-id>.yml`
- Audit reports: `governance/audits/YYYY/<audit-id>.md`
- Schema: `registry/asset-intelligence/schemas/change-event.schema.json`

Event files are immutable by convention. Corrections are new events that reference the prior event; do not rewrite history except to remove legally or security-sensitive data under an approved incident process.

## 4. Automation

Workflow `.github/workflows/ekta-change-ledger.yml` records supported GitHub events using the repository's `GITHUB_TOKEN`. It requests only `contents: write`, does not check out or execute pull-request code, and writes event snapshots to the default branch. A paths-ignore guard prevents ledger commits from recursively triggering more ledger events.

The workflow can be blocked by repository policy, branch protection, token restrictions, GitHub Actions being disabled, or API limits. Its status must be inspected. Presence of the workflow file is not proof that it has run successfully.

## 5. Events that cannot be completely observed

GitHub's normal repository event interfaces do not provide a complete record of:
- who viewed a repository page or read a file;
- every clone, fetch, pull, download, or local filesystem read;
- local edits that were never committed or pushed;
- model/tool activity that an agent did not declare;
- the real human behind a shared account or bot token.

Do not claim "everyone who entered and exited the repository" is recorded. What can be recorded is the account identity attached to supported platform actions and declared agent work. Enterprise audit logs or external telemetry may provide additional coverage, subject to plan, configuration, privacy law, and explicit authorization.

## 6. Privacy and security

Do not collect IP addresses, credentials, access tokens, private keys, or unnecessary personal data. Store account login and event metadata only where needed for repository accountability. Restrict write permissions to trusted workflows. Never execute untrusted PR code in a privileged event workflow. Keep external contributors' code untrusted.

## 7. Retention and integrity

- Retain event snapshots as repository history unless an approved retention/legal process requires otherwise.
- Prefer GitHub immutable commit history and optionally signed commits/attestations for stronger integrity.
- A manifest is a declaration; a platform event is evidence of a platform event; neither alone proves correctness of the code.
- Record workflow failures and gaps; never silently mark missing events as captured.

## 8. Operational verification

After merge and workflow activation:
1. Confirm Actions is enabled and workflow permissions allow repository contents writes.
2. Trigger a harmless test event or workflow dispatch.
3. Verify a new event JSON exists on the default branch.
4. Validate it against the event schema.
5. Confirm ledger-only commits do not recursively trigger the workflow.
6. Confirm branch protection behavior and inspect failed runs.
7. Record the workflow run URL and resulting commit SHA in an audit report.
