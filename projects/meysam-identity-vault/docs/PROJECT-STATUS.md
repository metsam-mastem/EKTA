# MIV project control board

Last reviewed: 2026-12-19  
Project owner approval boundary: production release, external account connection, secrets, and PR merge remain owner-controlled.

## Executive status

**Estimated implementation progress: 39%**  
**Production readiness: not achieved**  
**Latest delivery tranche: PR #328 — claims workspace + loopback PWA/FTS5 API + backup integrity checks (draft; exact-head CI pending)**

The 39% is a weighted engineering-scope estimate, not a production-readiness score. The project includes merged foundations and implementation in open review branches; unmerged code is not released capability. Recalculate after acceptance criteria or scope change.

## Weighted phase ledger

| Phase | Weight | Current completion | Evidence / status |
|---|---:|---:|---|
| P0 — Product definition, architecture and safety boundaries | 10% | 90% | Architecture and security docs exist; production threat review remains |
| P1 — Local execution engine and workflow foundation | 12% | 45% | Workflow runner and routing exist; durable journal merged in PR #318; browser persistence tests remain |
| P2 — Identity/profile model and local persistence | 12% | 45% | Profile schema, IndexedDB store, backup/restore merged in PR #324; claim lifecycle and local IndexedDB claims workspace are in draft PR #328; migrations/encryption incomplete |
| P3 — Local professional directory and search | 12% | 65% | ID/handle/name/skill/project search and privacy projection merged in PR #324 |
| P4 — Relationship and activity domain | 12% | 45% | Connection/follow/block/post rules merged in PR #324; no server authorization or full UI workflows |
| P5 — Product UI, accessibility and browser QA | 10% | 40% | Local profile/directory UI merged; claims workspace and offline module precache are in draft PR #328; a11y and real-browser tests pending |
| P6 — Authenticated self-hosted API and search | 12% | 0% | A loopback-only read-only PUBLIC search slice exists in draft PR #328; authenticated owner API, private data routes, sync and production deployment remain unimplemented |
| P7 — Resume Studio and export | 8% | 20% | JSON Resume interchange research/schema; mapping and export incomplete |
| P8 — Android companion and device validation | 6% | 0% | Not built; Redmi physical-device validation not run |
| P9 — Agent runtime, external integrations and optional federation | 6% | 0% | Design/research only; no live provider integration |

Weighted total: **38.6% ≈ 39%**. PR #328 is not counted as released capability before review and merge.

## Delivery tracker

| ID | Task | Phase | Status | Acceptance evidence |
|---|---|---|---|---|
| MIV-001 | Dependency-light project shell and baseline architecture | P0 | Implemented, partially validated | Repo docs and checks |
| MIV-002 | Deterministic workflow runner and task routing | P1 | Implemented | MIV CI smoke checks |
| MIV-003 | Durable workflow journal and runtime hints | P1 | Merged in PR #318 | CI evidence exists; browser persistence pending |
| MIV-004 | Public profile schema and safe projection | P2 | Merged in PR #324 | Unit and schema checks |
| MIV-005 | Local IndexedDB network repository | P2 | Merged in PR #324 | Static checks; real browser test pending |
| MIV-006 | Local directory search by MIV ID and handle | P3 | Merged in PR #324 | Unit tests and privacy assertions |
| MIV-007 | Connection/follow/block/post domain rules | P4 | Merged in PR #324 | Unit tests |
| MIV-008 | Local profile creation and directory UI | P5 | Merged in PR #324 | CI; manual browser/a11y test pending |
| MIV-017 | Versioned backup/restore with SHA-256 integrity and atomic multi-store restore | P2 | Merged in PR #324 | Node test; browser storage test pending |
| MIV-018 | Offline PWA shell for local network UI | P5 | Merged in PR #324 | Service-worker static checks; offline browser test pending |
| MIV-019 | Evidence-backed claim lifecycle, conflict detection and audience projection | P2 | Implemented in draft PR #328; CI pending | Deterministic tests wired into npm run check; exact-head CI pending |
| MIV-020 | Local claims workspace: IndexedDB, evidence linking, conflict view, JSON import/export and offline shell | P5/P2 | Implemented in draft PR #328; browser QA pending | Source syntax check, offline asset precache assertion and manual browser tests pending |
| MIV-021 | Loopback-only SQLite FTS5 read-only API + same-origin owner PWA server | P6/P5 | Implemented in draft PR #328; Python security tests wired into CI | Loopback binding, static asset allowlist, Origin/Host checks, read-only DB, public-only index, bounded JSON importer/search and negative tests |
| MIV-022 | Claims backup structural and referential integrity validation | P2 | Implemented in draft PR #328; deterministic tests added | Rejects duplicate IDs, orphan evidence, broken claim/evidence links, malformed revisions and oversized imports |
| MIV-009 | Profile schema migrations and recovery compatibility | P2 | Not started | Migration fixtures and forward/backward compatibility tests |
| MIV-010 | Authenticated API + SQLite FTS5 | P6 | Not started | Server integration and auth tests |
| MIV-011 | Server-side authorization, rate limits and moderation | P6/P4 | Not started | Security tests and threat review |
| MIV-012 | Activity feed, comments and notifications UI | P4/P5 | Not started | Browser workflow tests |
| MIV-013 | Resume mapping and HTML/PDF export | P7 | Not started | Persian typography and export tests |
| MIV-014 | Android package and offline lifecycle tests | P8 | Not started | Built APK/AAB and physical device evidence |
| MIV-015 | Optional ActivityPub gateway | P9 | Deferred | Federation security review and interoperability tests |
| MIV-016 | Local AI adapters and agent approvals | P9 | Deferred | Opt-in model tests and approval audit |

## Current pull requests

- PR #318 — durable local journal and runtime capability adapters: merged.
- PR #324 — local-first professional identity network, directory, relationships, backup/restore and offline UI: merged.
- PR #325 — GitHub/Nature research atlas: open draft; currently reports mergeable=false against its older base and needs base refresh before it can be considered merge-ready.
- PR #328 — evidence-backed claims adapter, local claims workspace, loopback-only read-only FTS5 API and credential research atlas: open draft; exact-head CI re-run pending; do not merge until checks and review pass.

## Definition of done

A phase is complete only when:
1. Source is committed to a reviewed branch.
2. Automated checks pass on the exact head commit.
3. Data/privacy/security boundaries are documented.
4. Manual browser/device checks are recorded where relevant.
5. The PR is reviewed and merged by the owner-approved release process.

## Next critical path

1. Confirm PR #328 exact-head CI and inspect any failures.
2. Review and improve claim lifecycle tests, then add browser persistence and privacy-leak tests.
3. Add schema migrations and recovery tests for backup/restore.
4. Add a minimal authenticated SQLite + FTS5 service; keep local mode fully functional without it.
5. Implement server-side handle uniqueness, authorization, rate limits, block/report moderation.
6. Add feed and connection workflows to the UI.
7. Resume export, Android companion, then optional AI and federation.

## Risks and blockers

- IndexedDB is not encrypted and is accessible to same-origin JavaScript; XSS remains a data risk.
- Local unique handle indexes do not guarantee global uniqueness.
- Browser storage can be evicted; backup/restore is mandatory before production.
- Domain functions do not replace authenticated server authorization.
- Claim review gate is not cryptographic VC proof verification and does not establish real-world truth.
- No real OIDC, GitHub App, production API, native Android package or ActivityPub federation is connected.
- Do not publish owner contact details or evidence marked private.
