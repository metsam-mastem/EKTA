# Applied Systems Engineering Atlas (ASEA)
# اطلس مهندسی سیستم‌های کاربردی

**Atlas ID:** EKTA-ATL-000009  
**Version:** 0.1.0  
**Status:** DOCUMENTED — initial architecture baseline  
**Operating profile:** Git-native, offline-first, evidence-aware, modular

## Mission
ASEA provides a practical engineering method for discovering, bounding, analyzing, composing, verifying, validating, operating and evolving systems that solve real problems. It connects system theory and lifecycle engineering to physical, digital, cyber-physical, industrial, service and product applications.

ASEA is a cross-domain systems-engineering method and application map. It is not a replacement for EKTA's canonical taxonomy, HES, CESA, AI Systems Engineering Atlas, Systems Graph/Vector/Signal Atlas, Runtime Modes, EKTA Studio or other specialist atlases. Those domains retain ownership of their detailed technical records.

## Start here
| Need | Entry |
|---|---|
| Scope, terminology and exclusions | [Scope and boundaries](SCOPE.md) |
| System abstraction and reference model | [System model](SYSTEM_MODEL.md) |
| Architecture styles and selection | [Architecture patterns](ARCHITECTURE_PATTERNS.md) |
| End-to-end lifecycle | [Engineering lifecycle](LIFECYCLE.md) |
| Metrics, verification and validation | [Evaluation and assurance](EVALUATION.md) |
| Application domains and composition examples | [Application domains](APPLICATION_DOMAINS.md) |
| Canonical data model and graph relations | [Data model](DATA_MODEL.md) |
| Research sources and evidence status | [Research register](RESEARCH_REGISTER.md) |
| Delivery stages and acceptance gates | [Roadmap](ROADMAP.md) |
| Architecture decision | [ADR-ASEA-0001](ADR-ASEA-0001.md) |

## Core operating model
Problem → Context → Requirements → System Model → Architecture → Allocation → Realization → Integration → Verification → Validation → Operation → Evolution

A system description is incomplete unless it records its purpose, boundary, environment, stakeholders, requirements, constituent elements, interfaces, operating states, failure behavior, lifecycle constraints and evidence.

## Relationship to EKTA
- Reuse canonical territory, domain, layer, knowledge-type, identifier and provenance systems.
- Reference specialist records by stable IDs; do not copy their canonical content.
- Use Atlas of Atlases for discovery and federation metadata.
- Use Engineering Fabric and existing schemas/contracts where applicable.
- Treat conversation-derived content as a candidate until reviewed against sources and repository evidence.

## Maturity statement
This release documents the atlas architecture, method, reference models, data contracts, application map, research plan and acceptance criteria. It does not claim a complete corpus, executable system-composition engine, simulation engine, automated compliance checker, production runtime or validated commercial product.

## Governance
All additions follow AGENTS.md, GOVERNANCE.md, the Atlas of Atlases integration contract and EKTA evidence rules. Existing canonical IDs and records are immutable absent an approved migration.

## Executable record contracts

Version 0.2 adds JSON Schema contracts for SystemCase, SystemElement, Requirement, InterfaceContract and VerificationRecord. Example records are stored in `examples/`. Run `python tools/asea/validate_records.py` to validate schemas, examples and cross-record references. The validator checks only structural contracts and declared references; it does not prove engineering correctness, device behavior, safety or operational validation.
