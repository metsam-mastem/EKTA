# EMEW Integration Contract

**Document ID:** EKTA-EMEW-INT-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Ownership boundaries

| Existing EKTA authority | EMEW responsibility | Prohibited duplication |
|---|---|---|
| JARYAN Android Forge (JAF) | Consume project scaffolding/build capabilities | New competing Android project factory |
| Runtime Modes | Select OFFLINE / ONLINE / HYBRID behavior | New global runtime-mode authority |
| Execution Broker and Capability Policy | Request bounded operations and approvals | UI-side arbitrary process execution |
| SOURCE | Register and acquire upstream sources/artifacts | Untracked bulk source mirroring |
| Plugin Orchestration | Host and govern tool adapters | Parallel plugin registry |
| Agent Ecosystem | Display and invoke governed agent profiles | Unreviewed autonomous agent registry |
| Knowledge Intelligence | RAG, graph and retrieval contracts | Duplicate canonical graph/taxonomy |
| Evidence / Provenance | Record action and artifact evidence | Untraceable local success claims |

## 2. Device-local data

EMEW may store device-local:
- session state and terminal scrollback;
- package cache and installed runtime metadata;
- workspace indexes and search projections;
- job state, logs and local audit records;
- downloaded documentation and derived embeddings.

Every synchronized or exported record must identify its canonical source/revision where applicable. Secrets remain in Android Keystore or a suitable OS credential store and are never exported into Git.

## 3. API boundaries

All application features call typed application services. Only the execution broker may launch managed processes. Package installation, Git writes, file mutation, device control, network egress and publishing each require explicit capability evaluation.

MCP tool calls are subject to the same policy as UI-originated calls. A model or agent cannot grant itself capabilities.

## 4. JAF relationship

JAF is the preferred EKTA subsystem for reproducible Android project scaffolding and build orchestration. EMEW should be represented as a JAF-managed Android Native application project once the JAF manifest and adapter contracts are confirmed. JAF's current documented state does not establish a completed Gradle generator or APK build; do not assume these capabilities exist until implementation and CI evidence prove them.

## 5. Canonical and derived state

- Product requirements, architecture, UI tokens, source records and accepted decisions are Git-canonical.
- SQLite, FTS, vector and graph indexes are derived and rebuildable.
- Downloaded runtime binaries are artifacts, not canonical knowledge records.
- Runtime install state is device-local and revisioned.
- Synchronization never overwrites a newer canonical record without conflict handling.
