# Acceptance Test Specification

**Suite:** JWSTN-AT-0001 · **Baseline:** 0.1.0

| ID | Requirement | Test method | Expected result | Current state |
|---|---|---|---|---|
| AT-001 | Runtime health | GET /api/v1/health | 200 and product/API identity | PASS — local test |
| AT-002 | Workspace creation | POST valid name | 201 and persisted metadata | PASS — local test |
| AT-003 | Workspace listing | GET after create | Created workspace returned once | PASS — local test |
| AT-004 | Traversal rejection | POST ../escape | 400; no outside path created | PASS — local test |
| AT-005 | Body bounded | Content-Length >8192 | 413 | PASS — local test |
| AT-006 | Media type enforced | POST non-JSON | 415 | PASS — local test |
| AT-007 | Non-loopback bind blocked | Bind 0.0.0.0 | ValueError before listener | PASS — local test |
| AT-008 | UI create flow | Browser test | Same-origin UI/API works | NOT RUN — no browser automation |
| AT-009 | Android app | Build + physical device | App starts and calls runtime | NOT RUN — app not implemented |
| AT-010 | Process isolation | Adversarial suite | Policy/limits enforced | BLOCKED — adapter absent |
| AT-011 | Container support | OCI capability probe | Accurate capability report | BLOCKED — adapter absent |
| AT-012 | Device non-modification | Before/after audit | No wipe/flash/partition/boot changes | NOT RUN — no device operation |

## Commands
PYTHONPATH=src python -m unittest discover -s tests -v
python -m compileall -q src tests

A test is PASS only with exact output, commit and environment. The local nine-test run does not promote the broader product to validated or production-ready.
