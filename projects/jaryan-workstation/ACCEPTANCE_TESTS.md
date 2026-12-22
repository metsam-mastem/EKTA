# Acceptance Test Specification

**Suite:** JWSTN-AT-0001 · **Baseline:** 0.2.0

| ID | Requirement | Test method | Expected result | Current state |
|---|---|---|---|---|
| AT-001 | Runtime health | GET /api/v1/health | 200 and product/API identity | PASS — GitHub Actions |
| AT-002 | Workspace creation | POST valid name | 201 and persisted metadata | PASS — GitHub Actions |
| AT-003 | Workspace listing | GET after create | Created workspace returned once | PASS — GitHub Actions |
| AT-004 | Traversal rejection | POST ../escape | 400; no outside path created | PASS — GitHub Actions |
| AT-005 | Body bounded | Content-Length >8192 | 413 | PASS — GitHub Actions |
| AT-006 | Media type enforced | POST non-JSON | 415 | PASS — GitHub Actions |
| AT-007 | Non-loopback bind blocked | Bind 0.0.0.0 | ValueError before listener | PASS — GitHub Actions |
| AT-008 | UI create flow | Browser test | Same-origin UI/API works | NOT RUN — no browser automation |
| AT-009 | Android app | Build + physical device | App starts and calls runtime | NOT RUN — app not implemented |
| AT-010 | Default-deny policy | Policy unit tests | Known diagnostic allowed; unknown/malformed IDs blocked | PASS — GitHub Actions |
| AT-011 | Fixed process registry | Adapter tests | Only fixed python.version command; no caller argv | PASS — GitHub Actions |
| AT-012 | Process timeout/output limits | Adapter tests | 3-second timeout mapping; 4096-character output caps | PASS — GitHub Actions |
| AT-013 | Process API and audit | API integration tests | Fixed command runs; invocation ID and JSONL audit created | PASS — GitHub Actions |
| AT-014 | Cross-origin mutation | API integration test | Mismatched Origin returns 403 ORIGIN_REJECTED | PASS — GitHub Actions |
| AT-015 | Container support | OCI capability probe | Accurate capability report | BLOCKED — OCI adapter absent |
| AT-016 | Device non-modification | Before/after audit | No wipe/flash/partition/boot changes | NOT RUN — no device operation |

## Commands
PYTHONPATH=src python -m unittest discover -s tests -v
python -m compileall -q src tests

A test is PASS only with exact output, commit and environment. CI evidence validates the fixed read-only diagnostic adapter only; it does not validate general process isolation, sandboxing or production readiness.
