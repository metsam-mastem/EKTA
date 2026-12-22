# Acceptance tests

| ID | Given / When | Expected result | Automated evidence | Status |
|---|---|---|---|---|
| AT-01 | User submits a task with surrounding whitespace | Task title is trimmed and status is open | `core.test.mjs` | PASS |
| AT-02 | User submits blank task title | Validation rejects it | `core.test.mjs` | PASS |
| AT-03 | User toggles task state | New state is returned without mutating original record | `core.test.mjs` | PASS |
| AT-04 | User saves a non-empty note | Note content is retained | `core.test.mjs` | PASS |
| AT-05 | User saves empty note content | Validation rejects it | `core.test.mjs` | PASS |
| AT-06 | User registers duplicate plugin ID | Registry rejects duplicate | `core.test.mjs` | PASS |
| AT-07 | User exports then imports workspace | Workspace collections round-trip | `core.test.mjs` | PASS |
| AT-08 | User imports malformed JSON or unsupported version | Import is rejected | `core.test.mjs` | PASS |
| AT-09 | User refreshes the app | Browser-local state persists | Manual browser test | NOT RUN |
| AT-10 | User visits via localhost/HTTPS then disconnects | Cached app shell loads offline | Manual browser test | NOT RUN |
| AT-11 | User imports backup in a second browser profile | Valid data restores | Manual browser test | NOT RUN |
| AT-12 | User adds a plugin manifest | Metadata is registered; no code is executed | UI inspection | NOT RUN |

## Release gate
- Automated domain tests: all green.
- Manual browser checks AT-09 through AT-12: required before calling the MVP device-verified.
- Security gate: do not enable third-party executable plugins or store secrets in localStorage.
