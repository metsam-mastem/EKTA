# UCM Narrative Memory

Document ID: EKTA-UCM-NARRATIVE-0001  
Version: 0.2.0  
Status: PROPOSED — specification only

## Purpose
Narrative Memory provides a human-readable, temporally coherent explanation of how a project, decision, entity or body of knowledge evolved. It is a derived projection over source-linked events, claims, decisions, evidence and state snapshots. It is not the authoritative store of facts and never replaces raw sources or canonical records.

## Design rule
Preserve evidence as records; explain change as narrative. A narrative sentence must resolve to one or more canonical record IDs, source anchors or evidence IDs. Unsupported connective prose must be labelled as interpretation.

## Narrative unit
A narrative unit SHOULD contain stable narrative ID and subject scope; title, language and audience; time interval and ordering policy; linked event, episode, decision, claim, evidence and artifact IDs; opening state and triggering conditions; change sequence and causal links (causality only when evidenced); resulting state and unresolved questions; generation method and model/tool version; source coverage and known omissions; revision, validity and review status.

## Narrative forms
| Form | Scope | Use |
|---|---|---|
| Session narrative | One interaction session | Resume work |
| Project evolution narrative | Project lifecycle | Understand decisions and state changes |
| Decision narrative | One decision and consequences | Audit rationale |
| Experience narrative | Reusable attempt/result | Improve execution |
| Knowledge evolution narrative | Concept or domain | Explain revisions |
| Preference narrative | Authorized stable preferences | Personalization |

## Generation pipeline
1. Select bounded subject and time interval.
2. Retrieve source-linked canonical records.
3. Order by event time, retaining ingestion time separately.
4. Identify gaps, duplicates and conflicts.
5. Build a fact/event outline before prose generation.
6. Generate concise narrative with citations to record IDs.
7. Validate every factual clause against its references.
8. Mark interpretation, uncertainty and missing coverage.
9. Version the projection; never overwrite source records.

## Quality constraints
- No fabricated transitions, motivations or causal claims.
- Distinguish user statements, external observations, model inferences and approved decisions.
- Preserve contradictory accounts and show their status.
- Narratives are regenerable projections; source records are not.
- Disclose source coverage and last generated time.
- Preserve active constraints, unresolved blockers and next authorized action.

## Acceptance criteria
A conforming implementation can regenerate a narrative from canonical records; trace each factual clause to source IDs; show unresolved conflicts; reproduce deterministic event ordering; and report missing source coverage. Narrative generation alone does not establish truth.