# JBR — Implementation Roadmap

| Increment | Scope | Acceptance evidence | State |
|---|---|---|---|
| 0.1 | Installable PWA, offline shell, public GitHub reader, model client, plugin inventory and plan preview | Python route tests, frontend syntax checks, Android install smoke test | Code added; CI run 48816069171 PASS; device test pending |
| 0.2 | Native Android shell using Android Forge; WebView/Chromium decision spike; secure origin and navigation policy | Device matrix, origin policy tests, APK build evidence | PROPOSED |
| 0.3 | MCP client transport, server discovery, typed tool catalog and human approval UI | MCP conformance tests, denial tests, audit records | PROPOSED |
| 0.4 | Native Bridge service with authenticated loopback IPC and bounded capabilities | Threat model, permission tests, device tests | PROPOSED |
| 0.5 | Agent task sessions, resumability, evidence ledger and cancellation | adversarial tests, replay tests, resource-limit evidence | PROPOSED |
| 0.6 | Offline app catalog and signed extension packages | package signature, provenance, compatibility and rollback tests | PROPOSED |

## Native browser decision gate

Before committing to WebView or a Chromium distribution, compare license/distribution constraints, update cadence, Android API coverage, extension support, memory footprint, process isolation, site compatibility and build reproducibility. Do not equate a PWA shell with a browser engine.
