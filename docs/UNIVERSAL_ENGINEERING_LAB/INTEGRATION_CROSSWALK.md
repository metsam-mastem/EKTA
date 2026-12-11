# UEIL Integration Crosswalk

**Status:** PROPOSED — path-level repository mapping; runtime integration is not claimed  
**Baseline:** EKTA main observed at e60de6ac69fba5d70cd4d0752e6d2dd4e0806deb

## Integration rule

UEIL is an integration domain over existing EKTA assets. A link establishes discoverability, not runtime coupling. Each subsystem retains its own canonical records, schemas, implementation and maturity status. Adapters and crosswalks are added only where a concrete interface and acceptance test exist.

| Existing subsystem | Canonical location | UEIL use | Integration maturity |
|---|---|---|---|
| Unified architecture | [docs/UNIFIED_ARCHITECTURE.md](../UNIFIED_ARCHITECTURE.md) | Shared control plane, authority and boundaries | EXISTING_ARCHITECTURE |
| Engineering Enablement | [docs/ENGINEERING_ENABLEMENT](../ENGINEERING_ENABLEMENT/README.md) | Engineering capability, operations, governance and security | EXISTING_FOUNDATION |
| Computational Engineering Atlas | [docs/COMPUTATIONAL_ENGINEERING_ATLAS](../COMPUTATIONAL_ENGINEERING_ATLAS/README.md) | Numerical, geometry, simulation and scientific computing | EXISTING_SPECIALIST_ATLAS |
| NVIDIA engineering | [encyclopedia/nvidia-engineering](../../encyclopedia/nvidia-engineering/README.md) | NVIDIA GPU architecture, CUDA, AI/HPC and acceleration | EXISTING_SPECIALIST_ATLAS |
| Hardware Engineering / HES | [docs/HARDWARE_ENGINEERING](../HARDWARE_ENGINEERING/README.md) | Electronics, EDA, firmware, devices and hardware lifecycle | EXISTING_SPECIALIST_ATLAS |
| EID | [encyclopedia/electronics/eid](../../encyclopedia/electronics/eid/README.md) | Component identification, datasheets and evidence | EXISTING_DOMAIN |
| Semiconductor Atlas | [docs/semiconductor-atlas](../semiconductor-atlas/README.md) | Device families, packaging, reliability and testing | EXISTING_SPECIALIST_ATLAS |
| Agent Ecosystem | [docs/AGENT_ECOSYSTEM](../AGENT_ECOSYSTEM/README.md) | Agent contracts, role boundaries and security | EXISTING_ARCHITECTURE |
| Execution Lab | [execution-lab](../../execution-lab/README.md) | Governed procedures and execution evidence | EXISTING_FOUNDATION |
| EKTA Studio | [docs/EKTA_STUDIO](../EKTA_STUDIO/README.md) | User workbench, adapters and local-first experience | EXISTING_ARCHITECTURE |
| VES | [projects/ves](../../projects/ves/README.md) | Validation and engineering quality workflows | EXISTING_PROJECT |
| Invention Factory | [docs/INVENTION_FACTORY](../INVENTION_FACTORY/README.md) | Research-to-prototype, experiment and product portfolio | EXISTING_SPECIALIST_DOMAIN |
| Engineering Fabric | [PR #93](https://github.com/metsam-mastem/EKTA/pull/93) | Proposed shared participant/interface contract | PROPOSED_DRAFT_NOT_MERGED |

## Responsibility allocation

- EKTA taxonomy, stable identifiers, knowledge graph, sources, provenance and governance remain shared and canonical.
- HES owns hardware engineering domain definitions and tool-specific engineering lifecycle.
- EID owns component identification and evidence; UEIL consumes its records.
- CESA owns vendor-neutral computational engineering foundations; NCEA owns NVIDIA-specific specialist knowledge.
- Agent Ecosystem owns agent contracts and orchestration policy; UEIL declares domain capabilities and never creates an independent agent control plane.
- Execution Lab and existing runtime own governed execution foundations; UEIL does not imply a new executor.
- EKTA Studio owns workbench experience; UEIL supplies domain navigation and integration requirements.
- VES owns its validation model and implementation; UEIL references its validation capabilities.
- Invention Factory owns invention portfolio and research-to-product workflows.

## Integration gates

1. Confirm canonical owner and exact source path.
2. Check schema and identifier ownership before creating new records.
3. Define interface contract and compatibility/version policy.
4. Define permissions, data classification and physical risk.
5. Add adapter tests and negative/failure-path tests.
6. Bind output to provenance and evidence.
7. Update this crosswalk only after the interface is implemented and validated.

## Known gaps

- No UEIL device discovery runtime or verified hardware adapters are introduced by this architecture baseline.
- No local/remote job scheduler is introduced.
- No GPU, CAD, EDA, simulation, robotics or fabrication tool is declared compatible merely by being listed as a candidate.
- No physical actuation or safety certification is enabled.
- EEF adoption is pending review of PR #93.
