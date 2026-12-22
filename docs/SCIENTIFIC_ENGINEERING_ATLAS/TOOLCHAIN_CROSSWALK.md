# Scientific and Engineering Toolchain Crosswalk

**Atlas ID:** EKTA-SEA-0001  
**Status:** PROPOSED discovery map; not an installation manifest.

## 1. Tool classification

A tool record should identify its role, discipline, provider, upstream repository or official documentation, version, license, platform, maintenance state, dependencies, input/output formats, data handling, security posture, offline capability, resource profile, adapter contract and validation evidence.

Distinguish:
- **Tool:** user-facing application or command-line utility.
- **Library:** reusable software component.
- **Engine:** bounded processing capability with input/output contract.
- **Runtime:** environment that hosts execution.
- **Instrument:** physical measurement/acquisition device.
- **Adapter:** controlled interface between EKTA and an external tool/device.
- **Workflow:** ordered composition of capabilities.
- **Laboratory profile:** governed collection of tools, instruments, datasets and procedures.

## 2. Toolchain families

| Family | Tool classes and examples of open ecosystems | Inputs/outputs | Main integration boundary |
|---|---|---|---|
| Mathematics/CAS | SymPy, SageMath, Maxima, GNU Octave, Julia | Expressions, matrices, proofs, numeric results | Symbolic/numeric adapters; exactness and precision |
| Scientific Python/data | NumPy, SciPy, pandas, Polars, Jupyter, R | Arrays, tables, notebooks, statistics | Reproducible environments and dataset provenance |
| Physics/simulation | OpenModelica, Elmer FEM, CalculiX, OpenFOAM, LAMMPS | Geometry, meshes, material models, fields | Solver-specific input decks and convergence evidence |
| Chemistry/materials | RDKit, ASE, Open Babel, Avogadro, CP2K | Molecular structures, reactions, spectra, trajectories | Units, chemical identifiers, model assumptions |
| CAD/CAE/CAM | FreeCAD, OpenSCAD, KiCad 3D, SolveSpace, OpenFOAM | CAD geometry, meshes, toolpaths | File formats, tolerances, solver and manufacturing constraints |
| Electronics/EDA | KiCad, ngspice, Verilator, GHDL, OpenROAD | Schematics, PCB, netlists, HDL, waveforms | ERC/DRC, simulation, timing and fabrication evidence |
| Embedded/firmware | GCC, LLVM/Clang, PlatformIO, Zephyr, ESP-IDF, OpenOCD | Source, binaries, maps, debug traces | Target profiles, reproducible builds, flashing approval |
| Computer systems | QEMU, Renode, gem5, LLVM, GDB, perf | Images, traces, binaries, performance data | Emulation vs real hardware distinction |
| Network/telecom | Wireshark, tcpdump, Zeek, ns-3, GNU Radio, Open5GS | PCAP, signals, protocol traces, network models | Capture permission, RF legality, privacy |
| Satellite/geospatial | Orekit, GMAT, Basilisk, QGIS, GDAL, PROJ | Orbit data, rasters, vectors, telemetry | Coordinate reference systems and source licensing |
| Robotics/control | ROS 2, Gazebo, Webots, OpenPLC, Scilab/Xcos | Robot models, trajectories, control logic | SIL/HIL boundaries and physical actuation gates |
| AI/vision/audio | PyTorch, JAX, scikit-learn, OpenCV, FFmpeg, Whisper ecosystems | Models, images, video, audio, embeddings | Model/data licenses, benchmark and privacy |
| Graphics/content | Blender, Krita, GIMP, Inkscape, Kdenlive, Audacity, Ardour | Scene files, images, vector, audio/video | Color profiles, codecs, provenance and export quality |
| Manufacturing | FreeCAD Path, PrusaSlicer, Cura, OpenCAMLib, OpenPnP | Toolpaths, G-code, job packages | Preview before machine execution; machine-specific safety |
| Security/quality | Semgrep, Gitleaks, Trivy, OWASP ZAP, pytest, Hypothesis | Source, SBOM, findings, test evidence | Authorized scope, false-positive review, reproducibility |
| Documentation/knowledge | MkDocs, Sphinx, Pandoc, Mermaid, Docusaurus | Markdown, schemas, diagrams, generated sites | Canonical-source links and build reproducibility |

Examples are discovery candidates, not endorsement, installation or verified compatibility. Before adoption, check upstream maintenance, exact release, license, security advisories, platform support, offline behavior and resource needs.

## 3. Processing engine families

Use the merged processing-engine contract and registry established in PR #99. This crosswalk must not create another registry.

| Family | Candidate engine responsibilities | Domain examples |
|---|---|---|
| Mathematical | Symbolic, numeric, geometry, optimization, statistics | Algebra, FEM preprocessing, uncertainty |
| Scientific data | Parse, normalize, validate, transform, aggregate | CSV, HDF5, NetCDF, telemetry |
| Signal | Sampling, filtering, FFT, demodulation, feature extraction | Audio, RF, radar, vibration |
| Simulation | Model assembly, solve, convergence, sensitivity, post-process | SPICE, FEM, CFD, orbit, control |
| Design automation | CAD/EDA transformations, rule checks, export | PCB, mechanical, IC |
| Perception | Decode, calibrate, detect, segment, track, reconstruct | Vision, satellite imagery, microscopy |
| AI/ML | Train, infer, evaluate, explain, retrieve | Local models, multimodal, RAG |
| Network | Parse traces, model traffic, inspect topology, test protocols | IP, wireless, telecom |
| Hardware interface | Discover, identify, acquire, control under policy | USB, serial, SCPI, JTAG |
| Manufacturing | Validate geometry, slice, generate toolpath, inspect output | Additive, CNC, PCB assembly |
| Content production | Transcode, render, compose, color-manage, package | Audio, video, image, 3D |
| Assurance | Schema, static analysis, tests, calibration, evidence aggregation | Software, hardware, scientific results |

## 4. Engine contract requirements

At minimum: stable engine ID/version; purpose; domains; input/output schemas; units and coordinate conventions; deterministic behavior where expected; dependencies; resource profile; execution mode; risk class; permissions; side effects; timeout/cancellation; failure modes; provenance; validation procedure; maturity; implementation path and exact version.

## 5. Runtime boundaries

- A declared engine is not necessarily implemented.
- A planned pipeline is not an executed pipeline.
- A process exit code is not engineering acceptance.
- A local sandbox is not automatically safe for arbitrary code.
- A device adapter must not bypass OS permissions, hardware interlocks or operator supervision.
- Cloud, paid API and external data transfer require explicit approval.
- Tool installation and version changes require dependency and license review.

## 6. Adoption gate

For every candidate: source review → license review → maintenance/security review → platform/resource test → adapter contract → sandbox test → benchmark → evidence review → approved registration. Until these steps pass, status remains DISCOVERED or PROPOSED.
