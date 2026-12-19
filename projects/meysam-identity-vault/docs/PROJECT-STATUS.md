# MIV project control board

Last reviewed: 2026-12-19  
Project owner approval boundary: production release, external account connection, secrets, and PR merge remain owner-controlled.

## Executive status

**Estimated implementation progress: 39%**  
**Production readiness: not achieved**  
**Current delivery branch: `feat/miv-network-profile-and-relationships-v2` (PR #324, draft)**

The 39% is a weighted engineering-scope estimate, not a claim that the product is 37% production-ready. It includes implemented work in open branches; it does not count unmerged code as released. The percentage must be recalculated when acceptance criteria or scope change.

## Weighted phase ledger

| Phase | Weight | Current completion | Evidence / status |
|---|---:|---:|---|
| P0 — Product definition, architecture and safety boundaries | 10% | 90% | Architecture and security docs exist; production threat review remains |
| P1 — Local execution engine and workflow foundation | 12% | 45% | Workflow runner and routing exist; durable journal was merged in PR #318; browser persistence tests remain pending |
| P2 — Identity/profile model and local persistence | 12% | 45% | Public schema, IndexedDB store and versioned integrity-checked backup/restore are in PR #324; migrations/encryption incomplete |
| P3 — Local professional directory and search | 12% | 65% | ID/handle/name/skill/project search and privacy projection implemented in PR #324 |
| P4 — Relationship and activity domain | 12% | 45% | Connection/follow/block/post rules implemented; no server authorization or UI workflow yet |
| P5 — Product UI, accessibility and browser QA | 10% | 40% | Local profile/directory UI and offline PWA shell exist; full UX, a11y and real-browser tests pending |
| P6 — Authenticated self-hosted API and search | 12% | 0% | Not implemented; SQLite + FTS5 is the planned first server |
| P7 — Resume Studio and export | 8% | 20% | JSON Resume interchange research/schema; mapping and export not complete |
| P8 — Android companion and device validation | 6% | 0% | Not built; Redmi physical-device validation not run |
| P9 — Agent runtime, external integrations and optional federation | 6% | 0% | Design/research only; no live provider integration |

Weighted total: **38.6% ≈ 39%**.

## Delivery tracker

| ID | Task | Phase | Status | Acceptance evidence |
|---|---|---|---|---|
| MIV-001 | Dependency-light project shell and baseline architecture | P0 | Implemented, partially validated | Repo docs and checks |
| MIV-002 | Deterministic workflow runner and task routing | P1 | Implemented | MIV CI smoke checks |
| MIV-003 | Durable workflow journal and runtime hints | P1 | Merged in PR #318 | CI pass exists for recorded head; browser persistence still pending |
| MIV-004 | Public profile schema and safe projection | P2 | Implemented in PR #323 | Unit and schema checks |
| MIV-005 | Local IndexedDB network repository | P2 | Implemented in PR #323 | Static checks; real browser test pending |
| MIV-006 | Local directory search by MIV ID and handle | P3 | Implemented in PR #323 | Unit tests and privacy assertions |
| MIV-007 | Connection/follow/block/post domain rules | P4 | Implemented in PR #323 | Unit tests |
| MIV-008 | Local profile creation and directory UI | P5 | Implemented in PR #323 | CI pending; manual browser/a11y test pending |
| MIV-017 | Versioned backup/restore with SHA-256 integrity and atomic multi-store restore | P2 | Implemented in PR #323 | Node test; browser storage test pending |
| MIV-018 | Offline PWA shell for local network UI | P5 | Implemented in PR #323 | Service-worker static checks; offline browser test pending |
| MIV-009 | Profile schema migrations and recovery compatibility | P2 | Not started | Migration fixtures and forward/backward compatibility tests |
| MIV-010 | Authenticated API + SQLite FTS5 | P6 | Not started | Server integration and auth tests |
| MIV-011 | Server-side authorization, rate limits and moderation | P6/P4 | Not started | Security tests and threat review |
| MIV-012 | Activity feed, comments and notifications UI | P4/P5 | Not started | Browser workflow tests |
| MIV-013 | Resume mapping and HTML/PDF export | P7 | Not started | Persian typography and export tests |
| MIV-014 | Android package and offline lifecycle tests | P8 | Not started | Built APK/AAB and physical device evidence |
| MIV-015 | Optional ActivityPub gateway | P9 | Deferred | Federation security review and interoperability tests |
| MIV-016 | Local AI adapters and agent approvals | P9 | Deferred | Opt-in model tests and approval audit |

## Current pull requests

- PR #318 — durable local journal and open-source integrations: merged into main.
- PR #322 — earlier directory-only tranche: closed as superseded.
- PR #323 — stale-base draft; superseded by PR #324 after PR #318 merged into main.
- PR #324 — current profile, directory, relationships, backup/restore and offline UI tranche: draft; exact-head CI pending.

## Definition of done

A phase is complete only when:
1. Source is committed to a reviewed branch.
2. Automated checks pass on the exact head commit.
3. Data/privacy/security boundaries are documented.
4. Manual browser/device checks are recorded where relevant.
5. The PR is reviewed and merged by the owner-approved release process.

## Next critical path

1. Confirm exact-head CI and run browser/PWA/IndexedDB QA.
2. Add schema migrations and recovery tests for backup/restore.
3. Add a minimal authenticated SQLite + FTS5 service; keep local mode fully functional without it.
4. Implement server-side handle uniqueness, authorization, rate limits, block/report moderation.
5. Add feed and connection workflows to the UI.
6. Resume export, Android companion, then optional AI and federation.

## Risks and blockers

- IndexedDB is not encrypted and is accessible to same-origin JavaScript; XSS remains a data risk.
- Local unique handle indexes do not guarantee global uniqueness.
- Browser storage can be evicted; backup/restore is mandatory before production.
- Domain functions do not replace authenticated server authorization.
- No real OIDC, GitHub App, production API, native Android package or ActivityPub federation is connected.
- Do not publish owner contact details or evidence marked private.
