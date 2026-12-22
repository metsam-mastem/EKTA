# Computational Engineering & Spatial Sciences Atlas

**EKTA workstream:** CESA · **Version:** 0.1.0 · **Status:** PROPOSED / initial implementation slice

## Mission
A source-traceable, implementation-oriented atlas connecting mathematical foundations to executable geometry, simulation and perception systems. This extends the existing Mathematical Universe Architecture (MUA); it does not replace MUA, EKTA taxonomy, UMSF, VEL, VES or the NVIDIA Computational & Engineering Atlas (NCEA).

## Canonical boundaries
- MUA owns mathematical entities, coordinate-frame semantics, representations and computation trust boundaries.
- UMSF semantic addresses remain distinct from physical Cartesian coordinates.
- NCEA remains the vendor-specific NVIDIA deep dive; CESA is vendor-neutral.
- Existing EKTA territory, domain, layer, relation and source registries remain authoritative.
- Runtime implementations are adapters and executable examples, not definitions of mathematical truth.

## Scope
| Work package | Coverage |
|---|---|
| CESA-01 Mathematics | Algebra, calculus, linear algebra, tensors, probability, statistics, optimization, numerical analysis, information theory |
| CESA-02 Geometry | 2D/3D/ND, coordinate frames, transformations, curves, surfaces, meshes, solids, point clouds, voxels, SDFs, topology |
| CESA-03 Physics | Mechanics, continuum mechanics, fluids, heat, optics, electromagnetics, acoustics, waves, materials |
| CESA-04 Numerical simulation | ODE/PDE, FEM, FDM, FVM, BEM, SPH, DEM, MPM, LBM, convergence and uncertainty |
| CESA-05 Graphics and spatial computing | CAD/CAE/BIM/GIS, scene graphs, rendering, ray tracing, path tracing, volume rendering, VR/AR/XR |
| CESA-06 Imaging | Optics, cameras, calibration, computational photography, photogrammetry, SfM, MVS, reconstruction, HDR, thermal and spectral imaging |
| CESA-07 Video | Temporal sampling, frame models, shutter, motion estimation, tracking, stabilization, encoding, compositing, volumetric video |
| CESA-08 Signals and waves | Sampling, Fourier analysis, filtering, convolution, time-frequency analysis, modulation, acoustics and RF |
| CESA-09 Radar and sensing | FMCW/pulse/Doppler/SAR radar, antennas, beamforming, LiDAR, ToF, IMU, GNSS, sensor fusion |
| CESA-10 Perception and AI | Computer vision, SLAM, depth, detection, segmentation, tracking, NeRF, Gaussian splatting, spatial AI |
| CESA-11 Computing | Python, Rust, C/C++, Julia, Fortran, CUDA, OpenCL, Vulkan, WebGPU, shaders, SIMD/SIMT, HPC |
| CESA-12 Interchange and standards | USD, glTF, OBJ, STL, PLY, STEP, IFC, GeoTIFF, LAS/LAZ, HDF5, NetCDF, OGC, IEEE, ISO, ASAM |

## Initial executable slice
The first runtime slice provides immutable 2D/3D vectors, explicit 4x4 homogeneous transforms, Bézier evaluation and ray/plane intersection. It is dependency-free. It is not a full CAD kernel, robust exact-predicate geometry package, physics solver, camera calibration system or radar simulator.

## Acceptance and evidence
Each topic must record definition, assumptions, dimensions, units, coordinate conventions, I/O types, complexity, numerical behavior, degeneracies, reference cases, implementation version and sources. A successful parser or unit test does not establish physical validity.

Statuses are independent: DISCOVERED, RESEARCHED, IMPLEMENTED and VALIDATED. Do not promote status without evidence.

## Navigation
- [Interactive CESA Workbench](../../runtime/web/cesa.html) (when EKTA Runtime is running)
- Scope and dependencies: SCOPE_AND_DEPENDENCIES.md
- Research and standards: RESEARCH_REGISTER.md
- Implementation plan: IMPLEMENTATION_PLAN.md
- Python runtime: ../../runtime/ekta_runtime/geometry.py
- Python tests: ../../tests/test_geometry.py
- Rust crate: ../../rust/crates/ekta-geometry/

Full numerical solvers, coordinate-frame schema integration, GPU backends, CAD/mesh kernels, image pipelines, radar processing and domain-specific physical validation remain future work.
