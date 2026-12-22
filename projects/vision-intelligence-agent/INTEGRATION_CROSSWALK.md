# VIA–EKTA Integration Crosswalk

| Existing authority | Reuse contract | VIA responsibility | Boundary |
|---|---|---|---|
| EKTA taxonomy | `ai-ml-systems`, `media-graphics-simulation`, `systems-engineering`, `data-engineering`, `security-privacy`, `testing-verification-validation-quality` | Apply existing IDs to concepts and artifacts | No new domain ID in P0 |
| EKTA typed graph | Existing node and predicate vocabulary | Submit reviewed visual concepts, methods, tools and implementations | VIA does not create a parallel graph |
| Agent Ecosystem | `agent-profile.schema.json`, `agent-task.schema.json`, `orchestration/agents.yml` | Define a future vision-agent profile after runtime readiness | Agent Ecosystem currently NOT ENABLED |
| Plugin Orchestration | Existing planner and approval boundaries | Request bounded model/tool work | No second orchestrator |
| ICI | URL intake, authorized acquisition, local archive, frame extraction, MCP handoff | Consume authorized media references and analyze media | No duplicate social media acquisition |
| VES | Visual boards, gallery, cards and engineering workbench | Provide analysis outputs and visual evidence | No duplicate general-purpose canvas |
| UEIL (integrated) | Capability catalog, deployment profiles and device integration architecture | Request compute profile and worker capability | Reuse descriptive catalogs; capability listing is not authorization |
| EEF (PR #93) | Proposed shared participant contracts | Future adapter candidate | PR remains open; no dependency until approved |

## Taxonomy mapping

- Primary: `ai-ml-systems`
- Secondary: `media-graphics-simulation`, `systems-engineering`, `data-engineering`, `security-privacy`
- Verification: `testing-verification-validation-quality`
- Territories are derived through the existing `taxonomy/territories.yml` mappings; do not invent a territory or rewrite registries for VIA.

## Integration rule

EKTA Git stores software, schemas, documentation, source metadata and reviewed knowledge. User media, private annotations and trained weights stay in user-controlled storage unless a separate explicit publication decision authorizes an artifact.
