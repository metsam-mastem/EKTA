# EKTA Engineering Toolchain Integration Crosswalk

| Existing authority | Reused responsibility | EETA integration |
|---|---|---|
| EKTA master taxonomy | Canonical domains and concepts | Tool records reference canonical concepts; no parallel taxonomy |
| ESIA / software catalog | Shared software identity | EETA stores engineering role and permission profile; reconcile identities before duplicate entries |
| HES | Electronics, EDA, firmware and embedded systems | KiCad and hardware-facing tools cross-link to HES |
| CESA | Geometry, imaging, simulation and computational methods | CAD/CAE/photogrammetry/point-cloud workflows consume CESA methods |
| EID | Component identity and evidence | Reverse-engineering of electronic parts routes findings to EID |
| Asset registry | File/artifact identity, provenance and change history | Native files, exports, scans, meshes and run outputs are registered as assets |
| Source registry | Source provenance and review | Upstream project docs, releases, licenses and standards are recorded there |
| EKTA Studio adapters | Workbench integration | Tool descriptors are exposed as replaceable adapter capabilities |
| Orchestration/DAG | Scheduling, dependency and execution policy | EETA pipeline catalog defines typed DAG stages and gates |
| Evidence model | Claims, tests, measurements and decisions | Every run links inputs, versions, logs, hashes and verification records |

## Registry note

This atlas is an additive engineering specialization. The atlas registry allocation and graph relations must be validated against current registry state before a canonical registry update. This slice intentionally does not rewrite existing registry files.
