# ECCS Failure and Constraint Taxonomy

**Document ID:** EKTA-ECCS-TAX-0001  
**Version:** 0.1.0

| Code | Category | Detection evidence | Permitted response |
|---|---|---|---|
| ECCS-AVAIL-001 | Tool unavailable | Health probe, provider response, operator report | Resolve another registered adapter |
| ECCS-RUNTIME-002 | Runtime failure | Exit code, exception, worker state | Retry only under bounded policy; otherwise fallback |
| ECCS-RESOURCE-003 | Resource exhaustion | CPU, memory, disk, GPU telemetry | Reduce workload or select resource-compatible worker |
| ECCS-TIMEOUT-004 | Execution timeout | Monotonic deadline exceeded | Cancel safely; checkpoint or fallback |
| ECCS-RATE-005 | API rate limit | Explicit provider rate-limit response | Respect Retry-After and provider policy |
| ECCS-NET-006 | Network failure | Connection and DNS diagnostics | Offline path or approved alternate network |
| ECCS-STORAGE-007 | Storage failure | I/O error, quota, integrity check | Read-only recovery or verified replica |
| ECCS-MODEL-008 | Model unavailable | Provider/model health response | Route to an enrolled compatible model |
| ECCS-CONTEXT-009 | Context limit | Explicit token/context budget | Summarize, retrieve, partition, or checkpoint |
| ECCS-PERM-010 | Permission denied | OS/API authorization response | Request proper authorization or use already-authorized path |
| ECCS-FORMAT-011 | Format incompatibility | Schema/parser validation failure | Explicit, loss-checked conversion |
| ECCS-LIFECYCLE-012 | Service discontinued | Vendor notice or failed support verification | Planned migration to a reviewed alternative |

## Required incident fields

Every detected constraint should eventually record: event ID, category code, affected capability, adapter/runtime ID, timestamp, environment fingerprint, operation ID, evidence references, severity, retryability, data-loss risk, and recovery decision.

## Safety rules

- A permission denial is not a signal to bypass controls.
- Rate limits must be respected; use documented backoff and quota policies.
- A timeout must trigger bounded cancellation, not unlimited retries.
- A fallback must preserve data provenance and output validation.
- Never mark an operation recovered until its acceptance checks pass.
