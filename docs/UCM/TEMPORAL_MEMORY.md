# UCM Temporal Memory and Capture Cadence

Document ID: EKTA-UCM-TEMPORAL-0001  
Version: 0.2.0  
Status: PROPOSED — specification only

## Temporal dimensions
UCM distinguishes:
- event_time: when the represented occurrence happened;
- ingested_at: when UCM received the source;
- processed_at: when a transformation completed;
- valid_time: when a fact applies in the represented domain;
- system_time: when the system stored or superseded a representation.

Do not collapse these timestamps into one created_at field. For changing facts, retain valid_from/valid_until and system_from/system_until or an equivalent append-only version ledger.

## Capture model
Capture is hybrid and trigger-based, not continuous indiscriminate logging.

| Trigger | Expected action |
|---|---|
| High-impact decision or state transition | Immediate append-only event |
| Task completion/failure | Result, evidence and deviation event |
| Session close | Episode boundary and session snapshot |
| Periodic cadence | Bounded consolidation and index maintenance |
| Threshold reached | Queue deduplication/reconciliation |
| Conflict detected | Create conflict record; do not silently choose |
| Retention expiry | Evaluate policy; derived caches only by default |

Cadence is policy-configurable by domain, sensitivity, source cost and operational importance. Financial prices, sensor streams and project decisions require different policies.

## Heartbeat semantics
Heartbeat means scheduled health and consolidation checkpoints, not repeated indiscriminate writes. Each checkpoint records the cursor/watermark processed, pending backlog, failures, duration and output version. A heartbeat with no meaningful change SHOULD update operational telemetry only, not create duplicate semantic memories.

## Bitemporal queries
The query layer SHOULD support state valid at domain time T; what the system had recorded at system time S; changes between valid-time points; late-arriving events and corrections; and replay from a known event cursor.

## Ordering and late data
Use event_time as primary domain ordering where reliable, then deterministic tie-breakers such as source sequence, ingestion time and stable ID. Preserve original timestamps and timezone/offset. Missing or uncertain event time remains unknown; do not infer precision.

## Acceptance criteria
Tests must cover out-of-order arrival, late corrections, overlapping validity intervals, timezone offsets, equal timestamps, replay idempotency and historical state reconstruction. Temporal verification requires successful tests against the exact release revision.