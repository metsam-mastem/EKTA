# SHEED-FORGE Architecture

**Document ID:** EKTA-SF-ARCH-0001  
**Status:** PROPOSED — architecture baseline  
**Version:** 0.1.0

## 1. System boundary
SHEED-FORGE owns geometry-job contracts, engine selection, deterministic build orchestration, geometric QA, artifact packaging and delivery metadata. It does not own general-purpose AI agent runtime, canonical engineering taxonomy, or third-party model hosting.

## 2. Logical architecture

```mermaid
flowchart TD
  U[Mobile / Web / CLI / AI Agent] --> IG[Input Gateway]
  IG --> JM[Job Manifest + Schema Validation]
  JM --> JC[Job Controller]
  JC --> ER[Engine Registry]
  ER --> CAD[Parametric CAD Adapter]
  ER --> CSG[CSG Adapter]
  ER --> MESH[Mesh Processing Adapter]
  ER --> IMG[Image-derived Geometry Adapter]
  CAD --> QA[Geometry QA Gates]
  CSG --> QA
  MESH --> QA
  IMG --> QA
  QA --> PKG[Artifact Packaging]
  PKG --> REG[Artifact Registry]
  REG --> UI[Preview / Download / Job Report]
  H2H[Optional Agent / Flow Runtime] -. orchestration .-> IG
  H2H -. tool invocation .-> JC
```

## 3. Planes
- **Experience plane:** mobile-first UI, CLI, API and AI-assisted intake.
- **Control plane:** manifest validation, job identity, routing, scheduling, policy and state.
- **Execution plane:** isolated cloud or local runners.
- **Geometry plane:** B-Rep solids, CSG models, triangle meshes, heightfields and voxel/SDF representations.
- **Quality plane:** topology, dimensions, tolerances, file integrity and manufacturability checks.
- **Artifact plane:** immutable files, hashes, reports, previews and download metadata.

## 4. Geometry representation boundary
B-Rep CAD solids and triangle meshes are different representations. Preserve exact CAD geometry for engineering parts and export meshes only as downstream representations. A mesh repair operation must not silently claim to recover original parametric design intent. STEP is a CAD exchange format; STL is a tessellated surface format; 3MF is a manufacturing package format; GLB is primarily a visualization/interchange format.

## 5. Execution profiles
- **Local:** local runner executes without network after dependencies and assets are available.
- **Cloud:** GitHub Actions or another hosted runner executes bounded deterministic jobs.
- **Hybrid:** scheduler selects a runner based on engine availability, resources, data locality and policy.
- **External AI:** image-to-3D or model inference may be called through a replaceable provider adapter. It is not a prerequisite for deterministic CAD.

## 6. GitHub role
GitHub is the source-control, workflow-control and lightweight artifact-discovery layer. It is not the geometry kernel, durable database, queue service or secure public upload gateway. Use Actions artifacts for temporary CI results and a versioned artifact store/Release policy for durable delivery. Never publish from untrusted pull-request code with write credentials.

## 7. Existing EKTA reuse
- UWIA defines workbench, tool, adapter and workflow composition.
- Plugin Orchestration owns cross-project tool capability and permission policy.
- AI Systems Engineering Atlas owns agent/runtime concepts.
- Computational Engineering Atlas and hardware/manufacturing atlases own domain knowledge.
- EKTA source/evidence and validation conventions govern claims and provenance.

No duplicate taxonomy, tool registry or universal job registry is introduced.
