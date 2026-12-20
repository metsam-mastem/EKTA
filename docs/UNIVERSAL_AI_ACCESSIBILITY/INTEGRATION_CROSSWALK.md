# UCAP Integration Crosswalk

**Document ID:** EKTA-UCAP-INT-0001  
**Status:** PROPOSED  
**Version:** 0.1.0

## Integration principle

UCAP is an experience and task-composition layer. Existing EKTA subsystems remain authoritative for data, execution, permissions and evidence. This crosswalk is a routing contract, not evidence that every runtime connection is already implemented.

## Canonical ownership map

| Need | Existing owner | UCAP uses | UCAP must not create |
|---|---|---|---|
| Workspace, project and visual surfaces | `docs/EKTA_STUDIO/`, `docs/UNIVERSAL_WORKBENCH/` | Entry point, project handoff, visual editing | Second app shell or workspace runtime |
| AI model/provider selection | `docs/AI_PLATFORM_RUNTIME/` | Model gateway adapter and locality policy | Second model gateway/provider registry |
| Agent lifecycle and task delegation | Agent Ecosystem | Planner/executor integration | Second agent runtime |
| Tool discovery, permission grants, approvals | `docs/PLUGIN_ORCHESTRATION/`, `orchestration/` | Capability invocation after authorization | Second tool registry or permission engine |
| Capability identities and engineering skill composition | Engineering Enablement / EEE, YEE, PROMETHEUS | Capability lookup and prerequisite resolution | Second capability catalog |
| Creative assets and media workflows | `docs/MEDIA_MOTION_FOUNDRY/`, `docs/CREATIVE_ARTS_ATLAS/` | Animation/media project creation and export | Second media engine or asset lifecycle |
| Game creation | Media & Motion Foundry; Game & Motion Runtime Foundry PR #355 (open at audit) | Game pipeline adapter after review/merge | Separate game workbench or duplicate engine registry |
| User/customer and commerce context | Customer, User & Commerce Operations PR #356 (open at audit); Content Operations; Commercialization | Contextual roles and service workflows | Duplicate CRM, customer database or billing |
| Learning and skill retention | `docs/HUMAN_AI_COLLABORATION/` | Optional explain-as-you-go learning | Forced tutorial system or LMS |
| Knowledge retrieval and memory | Knowledge Intelligence / RAG / UCM | Scoped retrieval with provenance | Second RAG index authority or memory store |
| Jobs, execution, artifact and evidence lifecycle | EKTA Runtime, UPDS, Execution Lab | Run tracking and verification handoff | Second job ledger or evidence registry |
| Classification and cross-domain relations | Existing taxonomy and Atlas of Atlases | Canonical references and federation links | Parallel taxonomy or graph |

## Existing workstreams to reconcile

| Workstream | Relationship | Required action |
|---|---|---|
| PR #355 — Game & Motion Runtime Foundry | Directly supports creation workflows and engine selection | Preserve PR; after its review/merge, add the canonical adapter reference. Do not duplicate its game pipeline. |
| PR #356 — Customer, User & Commerce Operations Atlas | Supplies contextual user/customer/role and service-operation concepts | Preserve PR; use its canonical IDs and model after merge. Do not define a competing user/customer taxonomy. |
| PR #333 — Capability Discovery & Engineering Opportunity Portfolio | Contains Capability Compiler and Capability Marketplace hypotheses | Route capability planning and commercial packaging to these existing records; do not add duplicate opportunity entries. |
| Media & Motion Foundry | Existing local media project/intake/validation/render foundation | Use its project manifest, validator, provenance and renderer as the first creation adapter. |
| AI Platform Runtime | Existing model gateway vertical slice | Reuse gateway and locality policy; multimodal job adapter remains a planned extension. |
| EKTA Studio / UWIA | Existing product/workbench composition authority | Host user-facing flows here rather than creating a parallel studio. |
| Human–AI Collaboration | Existing learning guide | Use as optional learning and evaluation authority. |

## Data and contract boundaries

- User preferences are optional, scoped and user-editable. Do not use a global profile as an unrestricted personalization feed.
- Task requests contain the goal, output constraints, optional assistance/accessibility preferences and explicit runtime policy.
- Capability references point to canonical IDs; proposals without a known ID are marked UNRESOLVED.
- Artifacts use the existing media/project asset model and retain provenance, rights and consent metadata.
- Job status, approvals and evidence use existing runtime/UPDS records.
- Any external provider transfer is governed by AI Platform Runtime locality policy and explicit consent.
- Customer records, payment data and account credentials remain in their owning services; UCAP receives only the minimum scoped context required.

## Integration states

| Connection | Design state | Runtime state |
|---|---|---|
| Studio/UWIA | MAPPED | NOT RUN |
| AI Platform Runtime | MAPPED | NOT RUN |
| Plugin Orchestration / Agent Ecosystem | MAPPED | NOT RUN |
| EEE/YEE/PROMETHEUS | MAPPED | NOT RUN |
| Media & Motion Foundry | MAPPED | NOT RUN |
| Human–AI Collaboration | MAPPED | NOT RUN |
| UCM / Knowledge Intelligence | MAPPED | NOT RUN |
| Runtime / UPDS / Evidence | MAPPED | NOT RUN |
| PR #355 and #356 integration | DEPENDENCY IDENTIFIED | BLOCKED pending their independent review/merge and stable IDs |

No connector, adapter or end-to-end execution is claimed as connected by this documentation change.
