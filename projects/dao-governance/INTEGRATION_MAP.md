# EKTA Integration Map

| Existing EKTA capability | DAO integration responsibility | Integration mode |
|---|---|---|
| Taxonomy / Encyclopedia | Canonical concepts, typed relations, terminology | Reuse; no parallel taxonomy |
| Knowledge Graph | DAO entities, dependencies and provenance edges | Typed graph adapter |
| Evidence / SOURCE | Source provenance, claims and verification records | Evidence references |
| Schema registry | Versioned DAO/proposal/vote contracts | Schema registration after review |
| Plugin Orchestration | Connectors and permission-scoped actions | Adapter registry |
| Runtime / Workflow | Proposal lifecycle and execution plans | Workflow adapter |
| Identity / Access | Member identity, roles and authorization | Existing IAM contract where available |
| Repository / Git | Policy-as-code, version history and review | Git-backed change control |
| UCM | Durable governance context and decision records | Canonical memory references |
| Audit / Registry | Action ledger, version and provenance | Append-only event integration |
| UI / PWA | Member console, proposal and voting interface | Future frontend adapter |

## External tool candidates (not installed or validated by this package)
- [Snapshot](https://snapshot.org/) — off-chain governance voting.
- [Tally](https://www.tally.xyz/) — governance interface and proposal analytics.
- [Safe](https://safe.global/) — multisignature smart accounts and treasury control.
- [Aragon OSx](https://aragon.org/) — modular on-chain DAO framework.
- [OpenZeppelin Governor](https://docs.openzeppelin.com/contracts/5.x/governance) — composable Solidity governance primitives.
- [EVM / Ethereum](https://ethereum.org/developers/docs/) — smart-contract execution ecosystem.

Integration rule: connectors must expose capability, permission, cost, data residency, failure modes, provenance and idempotency. No connector is allowed to bypass EKTA authorization or evidence contracts.
