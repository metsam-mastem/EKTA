# Feasibility assessment

| Capability | MVP feasibility | Decision / constraint |
|---|---:|---|
| Local dashboard, tasks, notes | High | Delivered in static PWA |
| Local persistence | High | localStorage; capacity/browser lifecycle limits apply |
| Backup and restore | High | Versioned JSON with validation |
| Offline launch | High after first local HTTP visit | Service worker; `file://` is not supported for SW |
| Extensible plugin catalogue | High | Metadata registry only; no arbitrary plugin execution |
| Secure third-party plugin runtime | Medium | Requires sandbox, permissions, signatures and threat model |
| Local AI inference | Medium | Hardware/model dependent; intentionally deferred |
| Cross-device sync | Medium | Needs pairing/transport/conflict-resolution design |
| Multi-tenant SaaS | High as a later phase | Requires backend, auth, tenant isolation, billing/ops/security; not MVP |
| Native OS / bootable image | Low for this scope | Separate systems engineering program; this product is an OS-like workbench, not a kernel |

## Cost and hardware
- MVP: no paid service, API key, database server or build chain.
- Runs on modern mobile and desktop browsers; practical storage limits depend on browser and device.
- Offline PWA requires serving the folder over localhost or HTTPS once; a tiny local static server is sufficient.

## Go / no-go
**GO** for a local-first workbench MVP. **NO-GO** for production SaaS, arbitrary plugin execution, encrypted vault claims, or native OS claims until the corresponding security and deployment work is implemented and tested.
