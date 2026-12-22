# 09 — NVIDIA Research Source Register

**Access date baseline:** 2026-12-07  
**Policy:** URLs are primary research entry points; each claim still needs exact version, scope and evidence review.

## Official NVIDIA documentation

| ID | Source | Technical coverage |
|---|---|---|
| NCEA-SRC-001 | https://developer.nvidia.com/platforms-and-tools | Developer ecosystem and technology catalog |
| NCEA-SRC-002 | https://docs.nvidia.com/cuda/doc/index.html | CUDA Toolkit, libraries, tools and release documentation |
| NCEA-SRC-003 | https://docs.nvidia.com/cuda/cuda-programming-guide/index.html | CUDA programming model, execution, memory, synchronization and features |
| NCEA-SRC-004 | https://docs.nvidia.com/cuda/ | CUDA documentation hub and versioned manuals |
| NCEA-SRC-005 | https://developer.nvidia.com/nsight-tools | Profiling, debugging and performance tooling |
| NCEA-SRC-006 | https://developer.nvidia.com/cuda-x | CUDA-X domain libraries |
| NCEA-SRC-007 | https://docs.nvidia.com/deeplearning/tensorrt/ | TensorRT inference optimization |
| NCEA-SRC-008 | https://docs.nvidia.com/deeplearning/triton-inference-server/ | Triton model serving |
| NCEA-SRC-009 | https://docs.nvidia.com/deeplearning/nccl/ | Multi-GPU collective communication |
| NCEA-SRC-010 | https://docs.nvidia.com/nvshmem/ | GPU-centric communication model |
| NCEA-SRC-011 | https://developer.nvidia.com/omniverse | Omniverse and simulation libraries |
| NCEA-SRC-012 | https://docs.omniverse.nvidia.com/ | Omniverse APIs and developer documentation |
| NCEA-SRC-013 | https://developer.nvidia.com/isaac/sim | Isaac Sim robotics simulation |
| NCEA-SRC-014 | https://developer.nvidia.com/isaac/lab | Isaac Lab robot learning framework |
| NCEA-SRC-015 | https://developer.nvidia.com/physicsnemo | PhysicsNeMo scientific AI |
| NCEA-SRC-016 | https://developer.nvidia.com/rapids | RAPIDS accelerated data science |
| NCEA-SRC-017 | https://developer.nvidia.com/optix | OptiX ray tracing API |
| NCEA-SRC-018 | https://developer.nvidia.com/jetson | Jetson embedded AI platform |

## Public source repositories

| ID | Repository | Research use |
|---|---|---|
| NCEA-GH-001 | https://github.com/NVIDIA/cuda-samples | CUDA programming examples and API usage |
| NCEA-GH-002 | https://github.com/NVIDIA/warp | GPU-accelerated simulation, robotics, geometry and differentiable computing |
| NCEA-GH-003 | https://github.com/NVIDIA-Omniverse/PhysX | Physics SDK and Omniverse PhysX integration |
| NCEA-GH-004 | https://github.com/NVIDIA-Omniverse | Omniverse libraries, OpenUSD tooling and workflow examples |
| NCEA-GH-005 | https://github.com/NVIDIA/physicsnemo | Physics-informed ML framework |
| NCEA-GH-006 | https://github.com/NVIDIA/IsaacLab | Robot learning environments and workflows |
| NCEA-GH-007 | https://github.com/NVIDIA/Kaolin | 3D deep learning and geometry research |
| NCEA-GH-008 | https://github.com/rapidsai | GPU-accelerated data science libraries |
| NCEA-GH-009 | https://github.com/NVIDIA/TensorRT-LLM | LLM inference optimization |
| NCEA-GH-010 | https://github.com/triton-inference-server | Inference serving platform |

## Standards and independent foundations

| ID | Source | Use |
|---|---|---|
| NCEA-STD-001 | https://openusd.org/ | OpenUSD specifications and ecosystem documentation |
| NCEA-STD-002 | https://www.khronos.org/vulkan/ | Graphics/compute API and ecosystem |
| NCEA-STD-003 | https://www.khronos.org/opencl/ | Open compute API |
| NCEA-STD-004 | https://mlir.llvm.org/ | Compiler IR infrastructure |
| NCEA-STD-005 | https://llvm.org/docs/ | Compiler toolchain reference |
| NCEA-STD-006 | https://onnx.ai/ | Model exchange format |
| NCEA-STD-007 | https://www.iso.org/standard/38142.html | ISO 10303-242 STEP AP242 product model exchange reference |
| NCEA-STD-008 | https://www.nist.gov/programs-projects/digital-twins | Independent digital-twin research context |

## Source handling rules

For each source snapshot, record title, author/organization, publication/revision date, exact software version, access date, relevant section, license and claim supported. For GitHub repositories, pin tag or commit SHA; do not treat mutable `main` as a release. Respect third-party licenses and do not mirror proprietary documentation.

## Initial source observations

- NVIDIA's CUDA documentation describes a full development environment including compiler, runtime, libraries, debugging and optimization tools.
- The current developer catalog groups simulation, accelerated computing, AI inference and related platform technologies.
- NVIDIA Warp's public repository describes CPU/GPU execution, simulation, robotics, geometry and differentiable workflows; package/platform requirements are version-dependent.
- Omniverse library documentation identifies OpenUSD-based workflows, RTX, PhysX, Warp and PhysicsNeMo among the simulation/physical-AI foundations.
- Public PhysX integration documentation exposes scene stepping, read/write, contacts, vehicles, cloning and profiling samples; individual API generations may deprecate older interfaces.

These observations are source-led summaries, not independent product certification.
