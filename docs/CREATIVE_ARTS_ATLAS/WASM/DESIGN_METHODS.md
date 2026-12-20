# WASM — Design Methods and Geometry

**Document ID:** EKTA-CAEA-WASM-0002  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Visual-to-geometric translation

The input must be classified before path generation:

| Input class | Normalization | Candidate representation |
|---|---|---|
| Raster image | Crop, scale, threshold/edge extraction, coordinate calibration | Contours and centerlines |
| Vector drawing | Parse units, transforms, groups and path commands | Lines, arcs and Bézier curves |
| Electrical schematic | Parse symbols, pins, nets and layout separately | Component graph plus visual paths |
| Geometric rule set | Declare parameters and coordinate frame | Parametric curves, surfaces and solids |
| Network/graph | Stable node and edge identifiers, layout constraints | Spatial graph |
| Written brief | Human-reviewed subject, style and constraints | Structured design specification |

Automatic extraction is a proposal until evaluated against reference examples. Image tracing can produce noisy, self-intersecting or unmanufacturable paths; it must not be treated as a fabrication plan without review.

## 2. Geometry primitives

- line segment: two endpoints and an explicit length;
- circular arc: center, radius, start/end angles and plane;
- Bézier curve: control points and approximation tolerance;
- polyline: ordered vertices and closure flag;
- helix: axis, radius, pitch, turns and start phase;
- planar contour: closed boundary with winding convention;
- graph edge: source/target node IDs and spatial route;
- 3D path: ordered points/curves in a declared coordinate frame.

Use millimetres for fabrication dimensions unless a target process requires another unit. Store units explicitly; never rely on implicit unit assumptions.

## 3. Geometry families and construction methods

### 3.1 Geometric and symmetric forms
Use regular polygons, radial arrays, rotational/reflection symmetry, grids, tilings and polyhedral edge networks. For symmetric designs, define a master segment or sector and derive copies through explicit transformations. Preserve intentional asymmetry as authored geometry.

### 3.2 Fractal and recursive forms
Use bounded recursion with explicit iteration count, scale factor, branching angle and termination length. Bound total path count, total wire length and minimum feature size to prevent unbuildable output.

### 3.3 Topographic relief
Represent contours as ordered closed or open paths assigned to discrete height layers. Define layer spacing, base-plane registration, support locations and viewing direction. Check minimum spacing and avoid accidental path overlap.

### 3.4 Circuit-inspired compositions
Separate the electrical netlist from the visual layout. A circuit-like graphic may be purely representational. If a design is intended to function electrically, require a reviewed schematic, component ratings, insulation strategy, supply limits and electrical tests. A visual crossing is not a net junction unless explicitly declared.

### 3.5 Kinetic and articulated structures
Model pivots, bearings, spring elements, moving envelopes, stops and attachment points. Check pinch points, fatigue, balance, stability and stored energy. A static render does not prove safe motion.

## 4. Wire path schedule

Recommended row fields:

| Field | Meaning |
|---|---|
| path_id | Stable path identifier within the design revision |
| material_profile_id | Reference to material specification |
| diameter_mm | Measured or specified nominal diameter |
| geometry_ref | Source geometry element |
| cut_length_mm | Calculated length plus documented process allowance |
| bend_sequence | Ordered bend operations and directions |
| min_bend_radius_mm | Process constraint from material evidence/test |
| start_node / end_node | Explicit path endpoints |
| joint_type | None, mechanical, soldered, crimped or other reviewed type |
| support_refs | Fixture/substrate/support identifiers |
| inspection_refs | Required dimensional or joint checks |

Calculated cut length should be derived from the final centerline geometry and validated against a physical forming coupon. Do not silently include arbitrary waste factors.

## 5. Material calibration

Before production, create representative coupons for each material/diameter combination. Record:

- supplier or recovered source and batch;
- conductor/base material where known;
- coating and insulation type where known;
- measured diameter and measurement method;
- bend radius and forming tool;
- springback after release;
- cracking, kinking, flattening or coating damage;
- joining compatibility and surface preparation;
- repeatability across multiple samples.

Unknown reclaimed wire must be classified as unknown until inspected. Color or magnetic response alone is not sufficient to establish alloy or grade.

## 6. Design validation rules

A candidate path plan should fail validation when any of the following occurs:

- missing units or coordinate frame;
- invalid or duplicate path/node identifiers;
- unresolved material profile;
- non-finite coordinates or unsupported geometry;
- path length below process minimum;
- bend radius below the qualified process limit;
- unintended self-intersection or collision;
- unclassified crossing/junction;
- unsupported joint/material combination;
- missing support or unstable free span;
- unbounded recursion or resource consumption.

Geometry validation is not structural, electrical or safety certification. Those require separate specialist gates.

## 7. Digital toolchain candidates

Tool selection is a research and integration decision, not a claim that a package is installed or connected.

- **SVG:** lightweight 2D vector interchange and browser preview.
- **DXF:** 2D/3D CAD interchange for paths and fabrication drawings; validate entity support in each target tool.
- **FreeCAD:** parametric CAD and geometry inspection for fixtures and spatial assemblies.
- **Blender:** 3D visualization, procedural geometry and presentation rendering.
- **Inkscape:** vector editing and path cleanup.
- **KiCad:** authoritative electrical schematic/PCB workflows where an actual circuit is designed; not a substitute for wire-art geometry planning.
- **Python:** candidate local geometry, cut-list, validation and report generation runtime.

Prefer adapters and documented formats over embedding or forking complete external applications. Check each project's current license, version, maintenance and platform compatibility before adoption.

## 8. Test fixtures and metrics

Build a fixture corpus covering a straight path, closed contour, acute and obtuse bends, symmetric radial pattern, helix, crossing without connection, explicit junction, multi-layer relief and 3D branching form.

Candidate metrics:
- geometry validity rate;
- path length calculation error against reference geometry;
- minimum bend-radius violation count;
- collision/self-intersection count;
- material estimate error against measured prototype;
- assembly deviation count;
- repeatability across repeated builds;
- fabrication time and rework rate.

No benchmark values are established in this specification.
