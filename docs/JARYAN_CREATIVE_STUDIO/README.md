# JARYAN Creative Studio — EKTA Integration Index

JARYAN Creative Studio is the governed creative-media production subsystem inside EKTA.

- [Project specification](../../projects/jaryan-creative-studio/README.md)
- [Product specification](../../projects/jaryan-creative-studio/PRODUCT_SPEC.md)
- [Architecture](../../projects/jaryan-creative-studio/ARCHITECTURE.md)
- [WBS](../../projects/jaryan-creative-studio/WBS.md)
- [API contracts](../../projects/jaryan-creative-studio/API_CONTRACTS.md)
- [Implemented project metadata API](../../projects/jaryan-creative-studio/contracts/project-metadata.openapi.yaml)
- [Security model](../../projects/jaryan-creative-studio/SECURITY_MODEL.md)
- [Acceptance tests](../../projects/jaryan-creative-studio/ACCEPTANCE_TESTS.md)
- [Project metadata store](../../projects/jaryan-creative-studio/PROJECT_STORE.md)
- [Model registry](../../projects/jaryan-creative-studio/registries/models.json)
- [Agent catalog](../../projects/jaryan-creative-studio/registries/agents.json)

## Integration authorities

This project reuses the EKTA Agent Ecosystem, Plugin Orchestration, EKTA Studio adapter conventions, ICI media intake and CAEA knowledge domain. It must not duplicate those systems or enable unreviewed execution.

## Current implementation

- Product/architecture specifications, WBS, API and security contracts.
- Model/agent registries and JSON Schemas.
- Read-only model-registry validator.
- Local SQLite project metadata service with schema validation and revision-checked writes.
- Loopback-only FastAPI project create/read/update endpoints with Origin and Fetch Metadata checks.
- Focused storage and API tests.

The project metadata API does not execute media jobs, access model providers or publish. Media generation, editing, rendering, UI, GPU profiling and hybrid provider execution remain NOT_ENABLED.
