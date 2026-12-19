# Geometry Engine Adapter Contract

**Document ID:** EKTA-SF-ENG-0001  
**Status:** PROPOSED

Every engine adapter must expose:
- `capabilities()`: supported geometry types, formats, units and feature limits.
- `validate(manifest)`: deterministic preflight validation.
- `build(manifest, workspace)`: build into a job-scoped workspace.
- `export(model, formats, workspace)`: explicit format export.
- `inspect(model, outputs)`: engine-native validity and dimensional checks.
- `version_info()`: engine, kernel and adapter versions.

## Candidate engines
| Engine | Primary responsibility | Important boundary |
|---|---|---|
| build123d | Python parametric CAD and B-Rep | CAD kernel availability and version pinning |
| CadQuery | Scriptable parametric CAD | OpenCascade dependency and environment reproducibility |
| OpenSCAD | CSG and code-defined geometry | Not a general B-Rep feature-history system |
| Blender | Mesh editing, scene and rendering | Not a substitute for precise mechanical CAD |
| trimesh | Mesh analysis and transformations | Not a general STEP/B-Rep kernel |
| PyMeshLab | Mesh filtering and repair | Validate each operation for topology loss |
| External image-to-3D | Initial visual reconstruction | Scale, hidden geometry and dimensional accuracy remain uncertain |

## Routing rules
Prefer deterministic parametric CAD when dimensions, interfaces or tolerances are known. Use mesh tools for scan-derived or sculptural geometry. Use heightfield/relief generation for suitable 2.5D imagery. Use image-to-3D inference only when a visual approximation is acceptable or sufficient reference measurements are available.

Engine selection must be explainable and recorded in the job report.
