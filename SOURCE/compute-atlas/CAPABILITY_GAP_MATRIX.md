# Capability Gap Matrix

Gaps are research hypotheses until benchmarked; commercial parity is not claimed.

| Family | Open base | Baseline | Commercial-grade gap areas | Priority | Evidence |
|---|---|---|---|---|---|
| 3D DCC | Blender | modeling, animation, rendering, scripting | CAD constraints, collaboration, large scenes, asset pipeline | P0 | scenes, USD round-trip, render/time/memory |
| CAD | FreeCAD, Open CASCADE | parametric solid modeling, BREP | assemblies, topology naming, drawings, CAM/CAE | P0 | STEP corpus, topology regression, dimensional tests |
| PCB EDA | KiCad | schematic, PCB, ERC/DRC, fab output | SI/PI, autorouting at scale, DFM, library governance | P0 | ERC/DRC, routing metrics, fabrication review |
| FPGA/RTL | Verilator, Icarus, Yosys, nextpnr | RTL simulation/synthesis | timing closure, device coverage, formal verification | P1 | RTL suite, equivalence, timing and hardware tests |
| ASIC | OpenROAD | open RTL-to-GDS for supported platforms | foundry signoff, analog/mixed signal, PDK breadth | P2 | PPA, DRC/LVS, reproducible PDK tests |
| Game | Godot, Bevy | scene, scripting, renderer, physics | high-end renderer, console pipeline, profiler | P1 | frame-time, memory, export matrix |
| Video | FFmpeg | codecs, filters, streaming | editorial UX, color, GPU parity, media management | P0 | codec conformance, A/V sync, VMAF/PSNR |
| Timeline/NLE | MLT, Kdenlive, Shotcut, OTIO | multitrack editing/interchange | collaborative editorial, proxy lifecycle, finishing | P1 | OTIO round-trip, timeline fixtures |
| VFX | Natron, Blender, OpenFX | node compositing/effects | deep compositing, EXR scale, shot pipeline | P2 | EXR stress, color-managed compositing |
| Audio | Ardour, Faust, SuperCollider | DAW, DSP, synthesis | plugin ecosystem, device support, mastering | P1 | null tests, latency, loudness, true peak |
| Vision | OpenCV, GIMP, Krita, libvips | CV, image processing/editing | professional color, GPU parity, specialist imaging | P1 | reference images, ΔE, precision/recall |
| AI inference | llama.cpp, ONNX Runtime, ExecuTorch | local CPU/accelerator inference | heterogeneous scheduling, KV cache, thermal/energy | P0 | task suite, tokens/s, RAM, energy, offline |
| AI training | PyTorch, vLLM | training and GPU serving | reproducibility, memory efficiency, isolation | P1 | reproducible runs, latency, throughput |
| Generative media | ComfyUI, Diffusers | node-based generation | model licensing, temporal coherence, resource efficiency | P1 | seed suite, temporal review, provenance |
| Speech | whisper.cpp, Whisper, Piper | offline ASR/TTS | multilingual accuracy, diarization, streaming latency | P1 | WER/CER, speaker attribution, latency |
| Simulation | OpenFOAM, FEniCSx | numerical solvers | solver validation, mesh robustness, multiphysics | P2 | reference solutions, convergence, conservation |
| Robotics | MuJoCo, Bullet, Chrono, SOFA | rigid/multibody simulation | contact fidelity, calibration, sim-to-real | P1 | benchmark scenes, trajectory error, stability |
| Scientific/data | NumPy, SciPy, JAX, Polars, Arrow, PETSc | numerical and data compute | distributed scale, domain validation, provenance | P1 | reference datasets, numerical error, throughput |
| Agents | LangGraph, MCP, Aider, OpenHands, n8n | agent/workflow orchestration | sandbox, replay, durable state, audit, approvals | P0 | threat model, sandbox, task eval, audit trace |

Cross-cutting: capability negotiation; typed result/provenance envelope; phone-to-workstation scheduler; dependency closure/offline cache; license/NOTICE/SBOM inventory; sandbox and least privilege; reproducible builds; benchmark harness; resource observability; human approval for destructive, paid, publishing and physical-control actions.

P0 = broad reuse and demonstrable workflow value; P1 = specialist capabilities; P2 = high-complexity domains requiring dedicated hardware or validation.
