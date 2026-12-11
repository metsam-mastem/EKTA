# JARYAN Workstation — Acceptance Tests

**Test profile:** V0.1 local control-plane MVP

| ID | Requirement | Test method | Expected result | Current evidence |
|---|---|---|---|---|
| JW-AT-001 | Service starts locally | Launch module | Binds to 127.0.0.1:8765 | NOT RUN in this authoring session |
| JW-AT-002 | Health endpoint | GET /health | 200; execution_enabled=false | Automated test added |
| JW-AT-003 | Capability inventory | GET /capabilities | Execution and device mutation disabled | Automated test added |
| JW-AT-004 | Plan preview never executes | POST /actions/plan | DENY; execution_started=false | Automated test added |
| JW-AT-005 | Caller cannot self-grant | POST with grants/approved | Request rejected | Automated test added |
| JW-AT-006 | Unknown fields rejected | POST with extra property | 400 | Automated test added |
| JW-AT-007 | No arbitrary command field | POST with command/shell | 400 | Automated test added |
| JW-AT-008 | Loopback default | Inspect CLI defaults | 127.0.0.1 | Source-level test added |
| JW-AT-009 | No destructive device API | Inspect route inventory | No wipe/flash/unlock endpoint | Automated test added |
| JW-AT-010 | Existing EKTA suite remains intact | Full pytest suite | No regression | NOT RUN pending CI |
| JW-AT-011 | Android UI build | Gradle build | Debug APK builds | NOT RUN; target not implemented |
| JW-AT-012 | Web UI build | Web test/build | Workbench builds | NOT RUN; target not implemented |
| JW-AT-013 | Linux sandbox | Integration test | Isolation proven on declared backend | BLOCKED; backend not implemented |
| JW-AT-014 | OS emulator boot | Emulator/VM test | Boot and smoke checks pass | NOT RUN; OS track research |

## Acceptance rule

A test is PASS only with recorded command, environment, revision and result. Tests merely authored are not PASS. CI results must be reviewed before promoting the MVP to validated.
