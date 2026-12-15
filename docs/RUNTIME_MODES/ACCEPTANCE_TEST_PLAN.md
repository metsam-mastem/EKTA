# EKTA Runtime Modes — Acceptance Test Plan

## 1. Test policy

A feature is not accepted because documentation exists or a route returns HTTP 200. Each test records environment, revision, procedure, expected result, observed result, logs/artifacts and reviewer.

Allowed statuses: `PASS`, `FAIL`, `NOT_RUN`, `BLOCKED`. Do not infer PASS from a planned test.

## 2. Test matrix

| ID | Area | Test | Expected evidence | Initial status |
|---|---|---|---|---|
| OFF-01 | Offline | Run supported local UI with external network disabled | Browser/runtime logs and successful route | NOT_RUN |
| OFF-02 | Offline | Search canonical corpus with no internet | Query, result IDs, source paths | NOT_RUN |
| OFF-03 | Offline | Create local draft while disconnected | Draft file/state and revision | NOT_RUN |
| OFF-04 | Persistence | Restart runtime and verify draft/state | Before/after IDs and checksums | NOT_RUN |
| OFF-05 | PWA | First load and repeat load with network disabled | Service Worker/cache inspection | NOT_RUN |
| OFF-06 | PWA data | Request uncached API data offline | Explicit offline behavior, no false success | NOT_RUN |
| AI-01 | Local AI | Inference with outbound network blocked | Provider/model metadata and output | NOT_RUN |
| AI-02 | Local RAG | Retrieve known source-grounded answer | Source spans and revision references | NOT_RUN |
| NET-01 | Online | Reach approved provider | Request ID, status, redacted logs | NOT_RUN |
| NET-02 | Security | Attempt unapproved endpoint | Denial and audit event | NOT_RUN |
| NET-03 | Cost | Exceed quota/timeout | Bounded termination and usage record | NOT_RUN |
| SYNC-01 | Sync | Exchange non-conflicting changeset | Hashes and reconciliation record | NOT_RUN |
| SYNC-02 | Conflict | Modify same canonical record on two nodes | Both revisions preserved; review required | NOT_RUN |
| SYNC-03 | Retry | Replay same idempotency key | No duplicate side effect | NOT_RUN |
| WORK-01 | Worker | Execute bounded approved test job | Worker identity, toolchain digest, artifact hash | NOT_RUN |
| SEC-01 | Auth | Unauthenticated remote request | Denied response and audit event | NOT_RUN |
| SEC-02 | Isolation | Attempt path escape from adapter | Denied access and logs | NOT_RUN |
| REC-01 | Backup | Restore into isolated path | Hash comparison and restore report | NOT_RUN |
| MOB-01 | Android | Install/run Termux path on named device | Device/build, logs, resource metrics | NOT_RUN |
| MOB-02 | Android | Background/foreground lifecycle | Process and service-worker evidence | NOT_RUN |

## 3. Test environment record

Each run must record:
- test ID and timestamp;
- repository commit and branch;
- OS, version and architecture;
- CPU/RAM/GPU/storage;
- Python/runtime/browser versions;
- provider/model/tool versions;
- network state and policy;
- test data and expected outputs;
- actual outputs and artifact checksums;
- status, deviations and reviewer.

## 4. Required negative tests

- Offline operation must not attempt hidden remote calls.
- Cloud provider must reject restricted data.
- Unknown plugin capability must be denied.
- Plugin manifest must not execute code by being loaded.
- Unauthorized worker must not accept jobs.
- Sync must not overwrite canonical changes without review.
- Malformed archive/path traversal must be rejected.
- Expired approval must not authorize execution.
- Duplicate retry must not duplicate non-idempotent actions.
- Secret values must not appear in logs or Git.

## 5. Acceptance gates

**Gate A — Offline Core:** OFF-01 through OFF-04 pass on a supported desktop OS.

**Gate B — Local Intelligence:** AI-01 and AI-02 pass with outbound network blocked.

**Gate C — Online Security:** NET-01 through NET-03 and SEC-01 pass under an explicit policy.

**Gate D — Hybrid Integrity:** SYNC-01 through SYNC-03 and REC-01 pass.

**Gate E — Mobile Support:** MOB-01 and MOB-02 pass on each device/build claimed as supported.

A gate remains blocked if a required test is NOT_RUN, unless the release explicitly excludes that capability.
