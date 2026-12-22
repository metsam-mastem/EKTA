# EKTA Studio — Tool and Engine Adapter Strategy

**Status:** PROPOSED / candidate ecosystem  
**Rule:** Integrate mature tools; do not reimplement entire mature products inside EKTA.

## 1. Adapter contract

Every adapter must declare:
- stable adapter ID, version, maintainer and license;
- supported operating systems and architectures;
- capabilities and unsupported operations;
- input/output formats and artifact locations;
- execution model (embedded, local process, container, remote worker);
- resource requirements and isolation guarantees;
- permissions (filesystem, network, shell, device, GPU);
- health check, cancellation, timeout and error contract;
- evidence outputs and reproducibility metadata.

Adapter capability classes: `VIEW`, `EDIT`, `EXECUTE`, `BUILD`, `SIMULATE`, `EXPORT`, `PUBLISH`. A tool must not receive capabilities it does not need.

## 2. Candidate tool matrix

The entries below are candidates for evaluation, not installed or approved dependencies.

| Capability | Candidate | Potential role | Integration approach |
|---|---|---|---|
| Code editor | VS Code / Code - OSS | Full editor, language services, extensions | Workspace launch or editor embedding; verify license and distribution constraints |
| Python | Python + JupyterLab | Scripts, notebooks, scientific computing | Managed venv/conda/uv environment; kernel adapter |
| Android | Android SDK + Gradle + Kotlin; Android Studio | Build, debug, emulator and device workflow | CLI build adapter first; IDE handoff for advanced debugging |
| Web frontend | Vite / React / TypeScript | EKTA Studio UI | Native frontend build |
| 2D vector | Inkscape | SVG and vector illustration | File-open/export adapter |
| 2D CAD | LibreCAD / FreeCAD Draft | Technical drawing | DXF/SVG exchange and launch adapter |
| 3D CAD | FreeCAD | Parametric mechanical CAD | Native document + STEP/IGES/STL exchange |
| 3D modeling | Blender | Mesh, scene, rendering and geometry | .blend project adapter and headless render jobs |
| Visual programming | Node-RED / Blender Geometry Nodes | Workflow and procedural graphs | Import/export and graph execution adapters |
| Electronics | KiCad | Schematic and PCB design | Project adapter, ERC/DRC evidence and Gerber outputs |
| Simulation | OpenModelica / Scilab / GNU Octave | Mathematical and system simulation | Script/job adapter and result ingestion |
| Containers | Podman / Docker | Reproducible isolated execution | Execution broker; rootless mode preferred where feasible |
| Version control | Git | Canonical history and branches | Native Git/worktree adapter |
| Knowledge graph | RDF/JSON-LD tooling; graph libraries | Semantic export and graph projection | Standards-based export; no mandatory graph DB initially |
| Search | SQLite FTS5; later optional vector index | Offline full-text and semantic retrieval | Rebuildable index adapter |

## 3. Priority order

1. Git and file inventory; preserve current repository workflows.
2. Python runtime and tests; low-friction local automation.
3. Code editor integration; reuse existing language servers and extensions.
4. Markdown/YAML/JSON editing with schema validation.
5. Diagram and 2D preview.
6. FreeCAD and Blender handoff.
7. KiCad project navigation and validation.
8. Android CLI build pipeline.
9. Simulation and notebook execution.
10. Remote workers and advanced agent orchestration.

## 4. Selection criteria

Score candidates on: open-source license, platform coverage, local/offline behavior, automation/API maturity, file-format openness, extension ecosystem, resource cost, security isolation, maintainability, commercial redistribution constraints and exit cost.

Do not bundle or redistribute a tool until its license, trademarks, extension marketplace terms, dependencies and packaging constraints are reviewed.

## 5. Avoiding vendor lock-in

- Use standard project files and open exchange formats where practical.
- Keep adapter contracts independent from the selected engine.
- Store configuration and recipes as versioned text.
- Make indexes and generated previews rebuildable.
- Keep source and outputs accessible outside the Studio UI.
- Provide CLI and documented API equivalents for core workflows.


## 6. Plugin orchestration integration

The adapter catalog is consumed by the additive Plugin Orchestration control plane. Plugin descriptors are registered in `orchestration/plugins.yml` and validated against `schemas/plugin-manifest.schema.json`. The current runtime supports inventory and deterministic DAG plan preview only; it does not dynamically load or execute third-party code.

HES adapters are registered as research-only until exact version/edition support, licenses, supported interfaces, sandbox boundaries and acceptance tests have been verified. See [Plugin Orchestration](../PLUGIN_ORCHESTRATION/README.md) and [HES architecture](../HARDWARE_ENGINEERING/ARCHITECTURE.md).
