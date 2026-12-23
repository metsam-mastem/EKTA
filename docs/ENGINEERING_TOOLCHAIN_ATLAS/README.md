# EKTA Engineering Toolchain Atlas (EETA)

**Atlas ID:** EKTA-ATL-000014 (proposed registry allocation)  
**Version:** 0.1.0  
**Status:** IMPLEMENTED (catalog and workflow specification); tool installation and adapters: NOT_RUN  
**Scope:** CAD, CAE, CAM, drafting, metrology, reverse engineering, fabrication, Linux CLI and Kali Linux security tooling.

## Purpose

Provide one source-traceable inventory and orchestration model for engineering software and command-line tools. EKTA coordinates external engines; it does not reimplement their kernels or redistribute their binaries.

## Canonical boundaries

- HES remains authoritative for electronics, PCB, firmware and embedded systems.
- CESA remains authoritative for computational geometry, numerical methods, imaging and simulation foundations.
- EID remains authoritative for electronic component identity and evidence.
- ESIA remains the shared software-intelligence catalog; EETA records engineering-specific profiles and workflow roles and must cross-link rather than fork ESIA identities.
- EKTA taxonomy, source registry, evidence model, asset registry and approval governance remain authoritative.
- External software identity does not imply verified version, license compatibility, API availability, installation or successful execution.

## Capability domains

| Domain | Coverage | Candidate engines |
|---|---|---|
| CAD | Parametric, direct, solid, surface and scripted geometry | FreeCAD, OpenSCAD, SolveSpace |
| Drafting | 2D drafting, technical illustration, vector documentation | LibreCAD, QCAD, Inkscape |
| CAE | FEM, CFD, multiphysics, meshing and numerical solvers | CalculiX, Elmer, OpenFOAM, Gmsh, SALOME |
| CAM | Toolpaths, post-processors, CNC control and fabrication preparation | FreeCAD Path, LinuxCNC, FlatCAM |
| PCB/EDA | Schematic, PCB layout, ERC/DRC and fabrication output | KiCad |
| Reverse engineering | Point clouds, photogrammetry, mesh inspection, scan-to-CAD | MeshLab, CloudCompare, Open3D, COLMAP |
| Additive manufacturing | Slicing, build preparation and printer profiles | PrusaSlicer, OrcaSlicer, Cura |
| 3D visualization | Mesh editing, rendering, animation and geometry inspection | Blender |
| Linux engineering | Shell, build systems, debugging, tracing, containers and automation | Bash, Git, GCC/Clang, CMake, Ninja, GDB, strace, Podman |
| Security assessment | Authorized asset discovery, traffic analysis, web/app testing, forensics and reverse engineering | Nmap, Wireshark, OWASP ZAP, Burp Suite Community, Ghidra, radare2, Binwalk |

## Lifecycle and pipelines

1. **Discover:** identify task, requirements, constraints, tool capability, version, platform and license.
2. **Acquire:** resolve trusted upstream release, verify signature/checksum where published, capture source and license metadata.
3. **Prepare:** create isolated workspace, lock dependencies, validate inputs and define units/coordinate frames.
4. **Design:** create native CAD/EDA/project files; preserve source and parameter history.
5. **Analyze:** mesh, simulate, inspect, calculate and record solver settings and convergence evidence.
6. **Manufacture:** generate CAM/toolpaths, validate machine envelope, stock, fixtures, postprocessor and DFM constraints.
7. **Inspect:** compare as-designed and as-built measurements; record calibration, uncertainty and deviations.
8. **Release:** package source, neutral exports, BOM, drawings, test reports, hashes and provenance.
9. **Learn:** link defects, measurements and decisions back to concepts, sources and design revisions.

## Pipeline contracts

- CAD pipeline: requirements → parameter model → native CAD → STEP/3MF/STL/DXF export → geometry checks → review.
- CAE pipeline: geometry → defeaturing → mesh → material/boundary conditions → solver → convergence/residual review → report.
- CAM pipeline: approved geometry → stock/fixture/machine profile → toolpath → postprocessor → simulation/backplot → operator approval → machine execution.
- Reverse-engineering pipeline: capture → calibration → point cloud → registration → denoise/segmentation → mesh → dimensional comparison → parametric reconstruction → validation.
- Linux build pipeline: source → dependency lock → configure → build → unit tests → static analysis → artifact hash → signed/attested release.
- Kali assessment pipeline: written authorization and scope → isolated lab → passive discovery → bounded active testing → evidence capture → cleanup → report. No public-target scanning, exploitation, credential attacks or persistence without explicit authorization and a controlled environment.

## Integration architecture

Tool adapters expose: `tool_id`, executable or API locator, version probe, platform constraints, license metadata, capability list, input/output formats, workspace policy, timeout/cancellation, resource limits, network policy, permission class, provenance manifest and health result. Adapter absence is represented as `NOT_IMPLEMENTED`, never simulated as a successful run.

The orchestrator uses declarative DAGs with typed artifacts. Nodes are idempotent where possible; retries are bounded; outputs are immutable and content-addressed. Physical machine control, firmware flashing, privileged host changes, network scanning, exploit execution and destructive file operations require explicit approval gates.

## Artifact and evidence model

Every run records task ID, pipeline/version, tool/version, host/platform, input hashes, configuration hash, start/end timestamps, exit status, stdout/stderr references, output hashes, license/source references, approvals and validation results. Units, tolerances, coordinate frames and calibration references are mandatory for metrology and simulation artifacts.

## Safety and deployment profiles

- **Local workstation:** preferred for CAD/CAE and large data; GPU and memory constraints declared.
- **Termux/Android:** discovery, documentation, Git, lightweight Python, file conversion and remote job dispatch; desktop CAD/CAE and Kali desktop suites are not assumed available.
- **Container/VM:** preferred for reproducible CLI and security labs; hardware access is explicit.
- **Kali:** isolated, authorized security assessment only; never the default execution environment for general engineering.
- **Offline:** cache source/docs/packages only when license and integrity allow; no automatic execution of downloaded scripts.

## Maturity

Catalog presence means `DISCOVERED`; primary URL is a discovery reference. Per-tool version/license/capability verification is pending unless an evidence record says otherwise. No package is declared installed.

## Acceptance

- Catalog validates against the JSON schema and duplicate IDs are rejected.
- Every tool has a source URL, domain, platform profile, license state and maturity.
- Pipelines define inputs, outputs, gates and evidence.
- Existing HES, CESA, EID, ESIA, taxonomy and registry identifiers remain unchanged.
- No machine, host, network or device action is executed by documentation/catalog ingestion.
