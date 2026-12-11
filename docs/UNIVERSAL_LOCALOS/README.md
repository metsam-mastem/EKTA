# Universal LocalOS — EKTA Integration

**Project ID:** ULOS  
**Version:** 0.1.0  
**Status:** MVP implemented; browser/device validation NOT RUN  
**Implementation:** [`projects/universal-localos/`](../../projects/universal-localos/)

Universal LocalOS is a local-first modular personal workbench with an optional hybrid evolution path. The current deliverable is a static browser PWA with local browser storage, tasks, notes, a metadata-only plugin catalogue, versioned JSON backup/restore and an app-shell service worker.

## Product boundary
Universal LocalOS is not a bootable operating system, kernel, hypervisor or production multi-tenant SaaS platform. It is independent from the broader JARYAN OS project. Any future integration must be adapter-based and approved through a separate ADR and versioned contract.

## Integration invariants
- Local operation must not require a cloud account, API key or paid service.
- Optional providers must not become hard dependencies of the local core.
- Plugin manifests are metadata only; arbitrary code execution is disabled.
- Browser localStorage is not encrypted; secrets and sensitive credentials are prohibited.
- No duplicate global plugin registry, agent runtime, workflow engine or identity service is introduced by this project.
- Project status is scoped to exact evidence; device validation remains NOT RUN.

## Key artifacts
- [Project implementation](../../projects/universal-localos/README.md)
- [Architecture](../../projects/universal-localos/docs/ARCHITECTURE.md)
- [Feasibility](../../projects/universal-localos/docs/FEASIBILITY.md)
- [Work breakdown](../../projects/universal-localos/docs/WBS.md)
- [Acceptance criteria](../../projects/universal-localos/docs/ACCEPTANCE.md)
- [Boundary ADR](ADR-0001-project-boundary.md)
- [Repository integration record](../../projects/universal-localos/docs/REPOSITORY_INTEGRATION.md)
