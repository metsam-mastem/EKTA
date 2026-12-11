# UEIL Engineering Toolchains

## Integration strategy

UEIL coordinates mature tools; it does not rebuild every CAD package, compiler, simulator or robotics framework. Integrations are optional adapters with declared versions, license, formats, supported OS, capability and evidence output.

## Candidate toolchain matrix

| Domain | Candidate tools / standards | Workflow |
|---|---|---|
| CAD / mechanical | FreeCAD, OpenSCAD, Blender, STEP, STL, 3MF | Parametric design, geometry, export and inspection |
| EDA / PCB | KiCad, SPICE engines, Gerber, IPC-2581 where supported | Schematic, ERC, PCB, DRC, BOM and fabrication |
| Numerical computing | Python, NumPy, SciPy, Julia, GNU Octave | Analysis, optimization and data processing |
| FEM / CFD | CalculiX, OpenFOAM, Elmer, Code_Aster, OpenModelica | Model, mesh, solver, convergence and post-processing |
| GPU / HPC | CUDA, ROCm, OpenCL, Vulkan compute, MPI, OpenMP | Accelerated and parallel workloads |
| Robotics | ROS 2, Gazebo, Webots, MoveIt | Simulation, perception, planning and controlled deployment |
| Embedded | GCC/Clang, PlatformIO, Arduino CLI, Zephyr, ESP-IDF, OpenOCD | Build, static analysis, test and gated flash |
| FPGA | Verilator, Yosys, nextpnr and vendor tools | RTL simulation, synthesis and timing |
| Computer vision | OpenCV, ONNX Runtime | Capture, calibration, detection and tracking |
| XR / spatial computing | OpenXR, WebXR, Godot, Blender, glTF/USD; optional Meta Horizon SDK adapter | Spatial interfaces, immersive visualization, digital-twin review and interaction |
| Fabrication | PrusaSlicer, Cura, FreeCAD Path, LinuxCNC where supported | Prepare, preview and controlled machine handoff |
| Documentation | Markdown, Mermaid, Jupyter, Sphinx | Engineering records and reproducible reports |
| Versioning / CI | Git, Gitea, GitHub Actions, local runners | Revision, review, build and test evidence |

Candidate tools are not endorsements or confirmed compatibility. Check maintenance, supported platforms, security advisories, license and data formats before registering an adapter.

## Toolchain manifest

Record upstream URL, exact version, executable/container digest, supported OS/architecture, license, dependencies, input/output formats, capabilities, resource profile, network requirements, update policy, vulnerability status, reproducibility method and validation evidence.

## File formats

Prefer documented open interchange formats where semantics are preserved: STEP for mechanical exchange, Gerber/drill for PCB fabrication, CSV/Parquet/HDF5 for measurements and scientific data, glTF/USD for scene exchange. Native files remain necessary when interchange loses constraints, history or metadata.

## Reproducible environment

Pin tool versions and dependencies. Capture compiler, solver, model, library, configuration, non-secret environment, input hashes, command line, random seeds where relevant, numerical precision and hardware details. Containers improve repeatability but do not guarantee bit-identical GPU or physical results.
