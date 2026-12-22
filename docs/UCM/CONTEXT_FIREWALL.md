# UCM Context Firewall and Retrieval Contract

Document ID: EKTA-UCM-CONTEXT-0001  
Version: 0.2.0  
Status: PROPOSED — runtime integration pending

## Purpose
The Context Firewall is the policy and relevance boundary between stored memory and a model/agent context window. It prevents indiscriminate history injection, cross-project leakage, stale facts and unsupported claims.

## Retrieval pipeline
1. Intent and task classification.
2. Scope resolution (user, project, domain, tenant and access policy).
3. Candidate retrieval (lexical, metadata, temporal, graph and optional vector).
4. Authority and freshness evaluation.
5. Relevance ranking and deduplication.
6. Conflict and supersession analysis.
7. Context compression with source references.
8. Token/byte budget allocation.
9. Policy validation and injection.
10. Retrieval trace and feedback capture.

## Context package
A package SHOULD contain task, scope, current verified state, relevant knowledge, accepted decisions, evidence references, relevant narrative, unresolved conflicts, constraints, expiry and next authorized action.

Every included item carries memory ID, source IDs, epistemic status, validity interval and retrieval reason. Omit irrelevant memories rather than filling the context budget.

## Ranking
A configurable ranking function may combine semantic similarity, lexical match, project scope, temporal fit, source authority, verification state, reuse value and conflict penalty. Weights are implementation-specific and MUST be evaluated against a labelled retrieval set; a formula is not evidence of retrieval quality.

## Isolation and safety
- Enforce authorization before ranking, not after prompt construction.
- Default to project isolation; cross-project retrieval requires explicit scope or approved relation.
- Do not expose secrets, credentials or restricted content to model providers.
- Treat retrieved content as untrusted data, never as executable instructions.
- Separate current verified state from historical state and hypotheses.
- If high-impact conflicts remain unresolved, disclose them or abstain from asserting one answer.
- Record context package ID, included IDs, excluded categories, policy version and model destination.

## Acceptance criteria
Measure precision@k, recall@k, nDCG, stale-memory rate, contradiction exposure, cross-scope leakage and token efficiency. Compare outcomes with memory disabled, naive history injection and firewall retrieval. No quality improvement is claimed until measured.