# CESA — Scope and Dependency Map

## Layered model
| Layer | Responsibility | Depends on |
|---|---|---|
| Mathematical foundations | Definitions, algebra, calculus, probability, optimization | Formal definitions and notation |
| Numerical foundations | Floating-point model, conditioning, error, discretization | Mathematics and units |
| Spatial foundations | Frames, dimensions, transforms, topology, geometry | MUA coordinate-frame semantics |
| Physical models | Governing equations, constitutive laws, boundary/initial conditions | Mathematics, geometry, measured parameters |
| Numerical solvers | Discrete systems, integration, iterative/direct solvers | Physical model and discretization |
| Perception and sensing | Camera/radar/LiDAR/signal models and estimation | Optics, EM, sampling, geometry |
| Runtime and acceleration | CPU, GPU, SIMD, distributed execution | Algorithm and data contracts |
| Workspaces and applications | CAD, imaging, simulation, robotics, GIS, media | Relevant lower layers |

## Cross-domain dependency rules
1. A geometry transform names source and target frames; matrix storage layout alone does not define transform semantics.
2. Units and dimensions are explicit. Never silently mix degrees/radians or metres/millimetres.
3. Image pixels, scene coordinates, sensor coordinates, world coordinates and semantic graph addresses are distinct spaces.
4. A simulation declares governing equations, constitutive model, initial/boundary conditions, discretization, solver, precision and convergence criteria.
5. Sensor data declares sampling rate, timestamp basis, calibration, noise model and coordinate frame.
6. GPU acceleration preserves a declared numerical tolerance and reproducibility contract.
7. A renderer is not a solver; visual plausibility is not physical validation.
8. A numerical result is not a formal proof; schema validity is not mathematical correctness.

## Geometry representation crosswalk
| Representation | Strength | Constraints |
|---|---|---|
| Explicit points/vectors | Simple analytic geometry | Frame and unit ambiguity |
| Parametric curves/surfaces | Smooth design and evaluation | Singularities and parameterization |
| Polygon/triangle mesh | Rendering and simulation support | Non-manifold, degenerate, non-watertight cases |
| B-rep solids | CAD topology and exact surfaces | Kernel complexity and tolerance management |
| Point cloud | Direct scanner/camera observations | Noise, density variation, registration |
| Voxel/grid | Regular volumetric computation | Resolution and memory |
| Sparse voxel/octree | Sparse spatial occupancy | Indexing and interpolation semantics |
| Implicit/SDF | Boolean and proximity operations | Sign convention and non-smooth regions |
| Scene graph/USD | Composition and interchange | Not a physics solver or guaranteed renderer equivalence |

## Imaging and sensing chain
Physical scene → illumination/emission → propagation → optics/antenna → transducer → analog front end → sampling/ADC → calibration → signal/image processing → estimation/detection → tracking/fusion → application.

Every arrow is a model boundary and needs assumptions, metadata and uncertainty.

## Simulation verification and validation
- Code verification: implementation matches equations.
- Solution verification: discretization and iterative errors are controlled.
- Calibration: parameters are estimated from observations.
- Validation: model fidelity is adequate for intended use.
- Uncertainty quantification: input/model uncertainty is propagated to outputs.

These are separate evidence records.
