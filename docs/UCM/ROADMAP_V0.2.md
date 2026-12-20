# UCM v0.2 Roadmap and Verification Plan

Document ID: EKTA-UCM-ROADMAP-0002  
Version: 0.2.0  
Status: PROPOSED — no completion implied

## Scope
Extend the existing UCM foundation without creating a parallel memory subsystem. Reuse EKTA taxonomy, stable identifiers, graph/search services, provenance, repository governance and existing runtime package.

## Work packages
| ID | Deliverable | Priority | Exit evidence |
|---|---|---:|---|
| UCM-014 | Narrative record contract and projection | P0 | schema and traceability fixtures |
| UCM-015 | Event/temporal contract | P0 | bitemporal migration and tests |
| UCM-016 | Memory class/domain stack crosswalk | P0 | taxonomy crosswalk validation |
| UCM-017 | Context Firewall contract | P0 | isolation and relevance tests |
| UCM-018 | Consolidation/replay contract | P1 | deterministic replay tests |
| UCM-019 | Conversation import adapters | P1 | ChatGPT JSON/HTML fixtures |
| UCM-020 | Conversation coverage manifest | P1 | imported/skipped/restricted counts |
| UCM-021 | Retrieval evaluation harness | P1 | labelled dataset and metrics |
| UCM-022 | Local UI and export bundle | P2 | offline UI and round-trip tests |
| UCM-023 | Optional graph/vector adapters | P2 | adapter conformance tests |

## Execution order
A. Audit existing runtime, schemas, tests and branch history.  
B. Freeze contracts and migrations.  
C. Implement narrative/temporal vertical slice using SQLite and filesystem.  
D. Add context retrieval with project isolation.  
E. Add import adapters and a coverage ledger.  
F. Run tests on a clean checkout and record exact commit/CI evidence.

## Verification protocol
Report PASS only with command, exact revision and successful output. Otherwise use FAIL, NOT RUN or BLOCKED. Separate documentation, implementation, local tests and CI. Never report planned work as completed.

## Resource constraints
The local-first baseline uses SQLite, filesystem and deterministic Python. Vector databases, distributed event brokers and cloud inference remain optional adapters, not MVP dependencies. No paid services or publishing are required for the initial slice.