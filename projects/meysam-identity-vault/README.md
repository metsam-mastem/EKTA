# Meysam Identity Vault
**Living Resume · Verified Portfolio · Personal Agentic Workbench**

Status: **FOUNDATION IMPLEMENTED / AUTH NOT CONFIGURED / NATIVE PACKAGE NOT BUILT**

Meysam Identity Vault evolves the Meysam Heydari portfolio from a static presentation into a governed professional identity system. It combines a public portfolio, private owner workspace, evidence-backed project records, explicit sharing grants, a lightweight offline shell, and a controlled GitHub workflow.

## Product principles
- Evidence before claims: every material career/project claim can point to an evidence record.
- Public by design, private by default: private data is never shipped in the public bundle.
- Offline-first for reading and drafting; online authorization is required for privileged sync and publishing.
- Owner-in-the-loop: agents may prepare changes, tests and PRs; the owner approves release and destructive actions.
- Portable and maintainable: static web shell, small modules, exportable Markdown/JSON, Git as history.
- Progressive enhancement: no mandatory heavyweight animation, cloud model, or third-party runtime dependency.

## Project map
- `app/`: lightweight static owner-console prototype (no real authentication configured).
- `docs/`: philosophy, architecture, data model, security, device baseline, open-source implementation atlas, roadmap, QA, decisions and research sources.
- `schemas/`: JSON Schema contracts.
- `web-v2/`: public portfolio experience.
- `network/`: local-first professional profile editor and imported-directory search (no server sync or account authentication yet).
- `legacy/`: reserved for preserved original source snapshots; never overwrite without provenance.

## Run the prototype
Serve `app/` from localhost:
```bash
python -m http.server 8080 --directory projects/meysam-identity-vault/app
```
Open http://localhost:8080. Run the dependency-free source checks from the project directory with `npm run check` (Node.js 20+). The sign-in controls are intentionally non-functional placeholders until a real backend, Google OAuth client, owner email allowlist and GitHub App are configured. Never enter real credentials into this prototype.

## Status vocabulary
- IMPLEMENTED: checked-in source exists.
- VALIDATED: exact test evidence exists.
- NOT RUN: no evidence of execution.
- BLOCKED: external configuration or user action is required.
- PROPOSED: design only.

See [Professional Network](docs/PROFESSIONAL-NETWORK.md), [Backup and Restore](docs/BACKUP-RESTORE.md), [Project Status](docs/PROJECT-STATUS.md), [Device Baseline](docs/DEVICE-BASELINE.md), [Open-source Atlas](docs/OPEN-SOURCE-ATLAS.md), [Roadmap](docs/ROADMAP.md) and [QA ledger](docs/QA.md).
