# Base Engine Selection

**Status:** RECOMMENDED / NOT YET BENCHMARKED

| Domain | Base engines | Complements | Main capability gaps |
|---|---|---|---|
| 3D/DCC | Blender | OpenUSD, OpenImageIO, OpenColorIO, Embree | CAD constraints, large scenes, asset collaboration, render farm |
| CAD | FreeCAD + Open CASCADE | CadQuery, OpenSCAD, Gmsh | assemblies, drawings, topology stability, CAM/CAE |
| EDA | KiCad | ngspice, Verilator, Yosys, nextpnr, OpenROAD | SI/PI, advanced autorouting, DFM/DFT, library governance |
| Game | Godot | Bevy, Three.js, Babylon.js | renderer parity, profiling, large worlds, export QA |
| Video | FFmpeg | GStreamer, MLT, OpenTimelineIO | editorial workflow, color, proxies, GPU parity |
| Animation/VFX | Blender | OpenToonz, Natron, Synfig, OpenFX | interchange, shot management, render orchestration |
| Audio | Ardour + Faust | SuperCollider, Carla, Audacity, librosa | plugin/device compatibility, latency, mastering QA |
| Local AI | llama.cpp | ONNX Runtime, ExecuTorch, Ollama | model coverage, memory scheduler, thermal/energy, quantization QA |
| GPU AI | PyTorch | vLLM, Transformers, Diffusers | reproducibility, accelerator profiles, model terms |
| Vision | OpenCV | GIMP, Krita, ImageMagick, libvips | color, GPU parity, domain datasets |
| Physics | MuJoCo | Bullet, Chrono, OpenFOAM, SOFA | calibration, solver comparison, sim-to-real |
| Scientific | NumPy/SciPy | JAX, SymPy, Polars, Arrow, PETSc, ParaView | numerical reproducibility, units, uncertainty, HPC |

## Integration rules
- Upstream projects remain independently versioned; EKTA owns adapter contracts, manifests, tests and orchestration policy.
- Prefer pinned upstream source + thin adapter + reproducible patch set over a permanent fork.
- Adapters expose typed I/O schemas, capabilities, health, progress, cancellation, resource needs, artifact refs, permissions and error taxonomy.
- Batch execution and remote interactive GUI sessions are distinct modes.
- LLMs may plan/explain; numerical solvers, geometry kernels, DRC, compilers and physical controllers remain domain authorities.
- Generative models must never enter real-time safety-control loops.

## Benchmark gates
3D: scene correctness, render quality/noise, time and memory. CAD: STEP round-trip, geometry validity, feature rebuild and tolerances. EDA: ERC/DRC, routing completion, DFM and manufacturing outputs. Video: codec conformance, frame accuracy, A/V sync, color difference and throughput. AI: task accuracy, tokens/s, first-token latency, RAM/VRAM, energy and offline reproducibility. Simulation: convergence, conservation/error, mesh sensitivity and reference deviation.

No parity/superiority claim without fixed workloads, hardware, software versions, thresholds and repeatable independent runs.
