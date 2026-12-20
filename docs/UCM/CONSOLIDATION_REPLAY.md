# UCM Consolidation, State Reconstruction and Replay

Document ID: EKTA-UCM-REPLAY-0001  
Version: 0.2.0  
Status: PROPOSED — implementation pending

## Consolidation operations
- Deduplication: detect exact and probable duplicate sources/records.
- Entity resolution: propose identity links with match evidence.
- Claim reconciliation: retain competing claims and epistemic states.
- Relation reconciliation: validate typed edges against EKTA registries.
- Narrative synthesis: regenerate explanatory projections from canonical records.
- State projection: derive current state from ordered events and accepted decisions.
- Index maintenance: rebuild derived indexes from canonical data.

## Non-destructive policy
Raw source bytes and canonical history are immutable by default. Consolidation creates proposals and new versions. It MUST NOT silently overwrite source content, erase contradictory claims, or merge identities solely because names are similar. High-impact semantic merges require review and a reversible migration plan.

## Replay modes
- State-at-time: reconstruct domain state at valid time T.
- System-as-known: reconstruct what the system had recorded at system time S.
- Event replay: replay events after a checkpoint using idempotent handlers.
- Decision replay: reconstruct decision inputs, constraints, evidence and outcome.
- Narrative replay: regenerate a narrative for a historical interval using records available at that time.

Replay must distinguish historical truth from historical system belief.

## Version and audit requirements
Each operation records input IDs/digests, output IDs, transformation version, policy version, actor/tool, timestamps, outcome and errors. A failed operation leaves source records unchanged and can be retried safely.

## Acceptance criteria
Test deterministic replay, idempotency, rollback of derived projections, preservation of contradictory claims, reversible entity merge, source immutability and historical as-known queries.