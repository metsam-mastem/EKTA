# 04 — Geometry, Spatial Computing and Graphics

## 1. Spatial data model

A spatial computation is only meaningful when coordinate frames, units, handedness, axis semantics, origin and time basis are explicit. Reuse EKTA MUA coordinate-frame semantics; do not create a competing coordinate system.

Common representations:
- points, vectors, rays and planes;
- triangle/polygon meshes and half-edge structures;
- parametric curves and surfaces;
- voxels, grids and sparse volumes;
- point clouds and surfels;
- signed-distance and level-set fields;
- bounding-volume hierarchies and spatial acceleration structures;
- scene graphs and USD prims;
- camera, lens, projection and sensor models.

## 2. Transformations

A 3D point in homogeneous coordinates can be transformed by:

[
mathbf{x}'=mathbf{T}mathbf{x}, quad
mathbf{T}inmathbb{R}^{4	imes4}
]

A transform record must declare source frame, target frame, units, convention, multiplication order, handedness, whether the transform is rigid/affine/projective, and validity interval. Never assume row-major versus column-major storage determines mathematical convention.

Rigid transforms preserve distances and angles; general affine transforms may include scaling and shear. Normals do not transform like points under nonuniform scaling; use the appropriate inverse-transpose relationship and renormalize where required.

## 3. Camera and projection geometry

A pinhole camera model maps a 3D point in camera coordinates to an image plane through intrinsics and extrinsics. A simplified projection:

[
lambdaegin{bmatrix}u\v\1end{bmatrix}
= mathbf{K}[mathbf{R}midmathbf{t}]
egin{bmatrix}X\Y\Z\1end{bmatrix}
]

Record camera calibration, distortion model, image resolution, crop/resize, coordinate convention and calibration uncertainty. Sensor simulation must distinguish ideal geometry from lens, shutter, noise, exposure and material effects.

## 4. Rendering pipeline

A useful conceptual pipeline:
1. scene representation and transforms;
2. visibility and acceleration structures;
3. geometry processing;
4. material and shader evaluation;
5. light transport approximation;
6. sampling and ray traversal;
7. denoising/reconstruction;
8. tone mapping and display transform.

Rasterization, ray tracing and path tracing solve related but distinct visibility/shading problems. Path tracing estimates light transport through stochastic sampling; noise decreases with samples but cost increases. Denoising introduces reconstruction bias and must be evaluated against reference renders.

## 5. Ray geometry

A ray:

[
mathbf{r}(t)=mathbf{o}+tmathbf{d},quad tgeq0
]

Intersection routines must specify parameter range, coordinate space, numerical epsilon, back-face policy, degenerate geometry handling and precision. BVH quality trades construction/update cost against traversal efficiency.

## 6. Volumes and distance fields

A signed-distance field (d(mathbf{x})) encodes distance to a surface with a sign convention. A zero level set defines the surface. The gradient can provide a normal direction where differentiable and well-conditioned.

Sparse voxel structures reduce memory for spatially sparse data but introduce addressing, resolution, topology and interpolation tradeoffs. Volume rendering and collision queries may require different representations.

## 7. OpenUSD and scene interoperability

OpenUSD is a scene-description and interchange ecosystem. A scene may represent hierarchy, composition, transforms, geometry, materials, variants, time samples and custom schemas. It is not itself a physics solver or a guarantee of identical renderer behavior.

For every asset record:
- USD version and schema dependencies;
- units and coordinate conventions;
- asset references and resolver context;
- variant selections and layer composition;
- time sampling and simulation state;
- material/rendering dependencies;
- provenance and license of geometry, textures and scans.

## 8. NVIDIA technology map

Relevant public entry points include Omniverse libraries, OpenUSD tooling, RTX rendering, OptiX, Warp geometry kernels, PhysX scene queries and NuRec/3D Gaussian reconstruction workflows. Verify exact API and release status before implementation.

## 9. Geometry verification suite

Include analytic primitives, known transforms, mesh watertightness, degeneracy cases, ray/triangle intersection references, camera reprojection error, signed-distance consistency, volume interpolation, unit conversion and cross-renderer comparison. Use tolerances tied to scale and units, not one global epsilon.
