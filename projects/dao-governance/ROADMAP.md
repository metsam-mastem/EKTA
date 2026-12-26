# DAO Implementation Roadmap

| Phase | Deliverable | Acceptance evidence | Status |
|---|---|---|---|
| P0 | Domain charter, atlas, glossary, threat model | Docs and source register | PASS — authored in branch |
| P1 | Offline governance kernel | Unit tests, deterministic tally, schema validation | NOT RUN |
| P2 | Persistence and event ledger | SQLite migration, append-only events, recovery test | NOT RUN |
| P3 | EKTA graph/schema/identity integration | Contract crosswalk, integration tests | NOT RUN |
| P4 | Web/PWA member console and CLI/API | UX, accessibility, API contract tests | NOT RUN |
| P5 | External adapters (Snapshot/Tally/Safe) | Sandbox integration, permissions and failure tests | NOT RUN |
| P6 | On-chain execution | Independent audit, testnet rehearsal, legal review | BLOCKED |
| P7 | Commercial deployment | Operations, support, security and legal acceptance | BLOCKED |

## Release policy
Each phase requires evidence at its own boundary. A completed document is not a completed runtime; a passed unit test is not a security audit; a successful vote is not proof of execution. Preserve additive changes and do not deploy or transfer funds by default.
