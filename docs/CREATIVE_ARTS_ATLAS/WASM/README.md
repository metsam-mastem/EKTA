# WASM — Wire Art & Schematic Modeling

**Document ID:** EKTA-CAEA-WASM-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — domain extension and design specification  
**Owner:** Creative Arts & Engineering Atlas (CAEA)  
**Execution composition:** Universal Workbench Integration Architecture (UWIA)  
**Scope:** Wire-based visual art, schematic interpretation, spatial wire construction, fabrication planning and productization.

## 1. Purpose

WASM treats wire as both an engineering material and a visual/structural medium. It organizes methods for translating electrical schematics, geometric constructions, natural forms, graphs and visual briefs into fabricated wire artifacts.

The scope includes flat wire drawings, relief panels, spatial sculptures, kinetic assemblies and low-voltage illuminated works. It also includes a future digital workflow that derives fabrication paths, material estimates, assembly instructions and evidence records from a design.

WASM is a CAEA specialist practice package, not a new EKTA runtime, taxonomy authority, CAD kernel, electronics design system, inventory service or manufacturing execution system.

## 2. Ownership and integration boundaries

| Concern | Canonical owner | WASM responsibility |
|---|---|---|
| Artistic intent, style, critique and practice | CAEA | Wire-art brief, visual language and evaluation criteria |
| Workspace composition and tool adapters | UWIA | Declare a wire-art workspace profile and tool requirements |
| Workflow orchestration and approvals | Plugin Orchestration | Reuse existing governed workflow mechanisms |
| Geometry, visual generation and 3D assets | Existing visual/CAD domains | Define wire-specific geometry constraints and exchange requirements |
| Electrical circuit correctness | Electronics / embedded systems domains | Reference verified circuit designs; do not infer electrical correctness from appearance |
| Materials, joining and fabrication | Materials/manufacturing domains | Wire-specific process planning and material selection |
| Safety and verification | Existing safety, test and metrology domains | Define hazards, inspection evidence and acceptance gates |
| Product costing and commercialization | Existing commercialization domains | Provide bill-of-material inputs and product validation criteria |

Do not create a parallel asset store, graph, identity system, tool registry, workflow engine, CAD kernel, electronics authority or customer database.

## 3. Design-to-artifact pipeline

`DESIGN_INPUT ightarrow GEOMETRY_MODEL ightarrow WIRE_PATH_PLAN ightarrow FABRICATION_PLAN ightarrow ASSEMBLY ightarrow INSPECTION ightarrow ARTIFACT_PACKAGE`

1. **Design input:** image, drawing, schematic, vector path, graph, geometric rule set or written brief.
2. **Geometry model:** normalized coordinate system, curves, nodes, planes, layers, dimensions and tolerances.
3. **Wire path plan:** material/diameter assignment, bend sequence, bend radius, cut lengths, crossings, joints and support points.
4. **Fabrication plan:** tools, fixtures, forming order, joining method, finish, estimated quantities and safety controls.
5. **Assembly:** physical construction with revision-aware deviations recorded.
6. **Inspection:** dimensional, mechanical, visual, electrical (only when applicable) and safety checks.
7. **Artifact package:** design source, fabrication drawing, BOM, process record, photographs, test results, provenance and revision manifest.

The pipeline is a proposed model. No automated geometry-to-fabrication runtime is claimed by this document.

## 4. Representation model

A design may contain the following entities:

- **Path:** ordered geometric segments assigned to a wire/material profile.
- **Node:** intentional endpoint, junction, crossing, anchor or terminal.
- **Segment:** line, arc, spline or helix between path control points.
- **Layer:** 2D/3D grouping used for depth, assembly order or visual hierarchy.
- **Joint:** mechanical or electrical connection with an explicit joint type.
- **Support:** fixture, substrate, spacer, standoff or structural anchor.
- **Component:** non-wire element such as transformer core, bobbin, LED, resistor or reclaimed hardware.
- **Material profile:** conductor/base material, coating, nominal diameter, finish, stiffness class and provenance.
- **Process step:** forming, cutting, stripping, joining, fastening, finishing or inspection operation.
- **Evidence record:** source design, material batch, measurement, test, deviation or review.

A visual crossing is not an electrical connection. Every junction must explicitly declare whether paths are electrically connected, mechanically joined, visually overlapping or separated by an insulating spacer.

## 5. Design families

- **Geometric wire construction:** polygons, polyhedra, radial systems, symmetry, tessellations and parametric forms.
- **Circuit and schematic art:** circuit symbols, component layouts, trace-like routes and functional or nonfunctional circuit representations.
- **Topographic wire relief:** contour layers, elevation profiles, terrain and wave fields.
- **Fractal and recursive structures:** branching, self-similar patterns and bounded iterative geometry.
- **Portrait and continuous-line work:** contour abstraction, silhouette and multi-path line composition.
- **Kinetic wire structures:** articulated forms, springs, pivots, counterweights and motion studies.
- **Illuminated wire art:** low-voltage LED integration, light guides and controlled optical effects.
- **Network and graph sculpture:** nodes, edges, clusters, hierarchies and data-driven spatial layouts.
- **Assemblage and material reuse:** reclaimed transformer wire, electronic components, fasteners, wood and sheet materials.

These are overlapping design families, not mutually exclusive taxonomy classes.

## 6. Material families

| Material | Typical role | Main design consideration |
|---|---|---|
| Enamelled copper winding wire | Fine paths, coils, dense loops | Brittle enamel, springback, coating removal at intended joints |
| Bare copper wire | Formed paths, joints and structural details | Oxidation, work hardening and mechanical support |
| Aluminium craft wire | Larger formed contours and lightweight frames | Lower joining compatibility; avoid assuming solderability |
| Steel / stainless wire | Tension members and rigid frames | Springback, cutting effort and corrosion grade |
| Stranded insulated cable | Flexible bundled paths and texture | Bend radius, insulation condition and termination |
| Springs and reclaimed coils | Repeating mechanical texture and motion | Stored mechanical energy and fatigue |
| Reclaimed electronic components | Visual nodes and functional low-voltage elements | Unknown condition, provenance and electrical isolation |

Material choice must be based on measured dimensions and actual condition, not appearance alone.

## 7. Geometry and fabrication parameters

Every manufacturable path should define, where relevant:

- coordinate frame, units and scale;
- wire material and nominal diameter;
- minimum bend radius and bend direction;
- cut length including process allowance;
- bend sequence and access constraints;
- springback compensation, initially treated as an experimentally calibrated value;
- joint type and location;
- support spacing and allowable deflection;
- layer/depth ordering and crossing clearance;
- surface finish and corrosion protection;
- inspection dimensions and tolerances.

Do not assume a universal minimum bend radius, springback coefficient, current capacity or structural load rating. Obtain values from material data or controlled coupon tests.

## 8. Output artifacts

A completed design package should include:

1. source design (SVG/DXF/3D source or documented parametric definition);
2. rendered preview and dimensioned fabrication drawing;
3. path schedule with path IDs, material, diameter, cut length and bend sequence;
4. BOM with quantity, unit, source/reuse status and cost fields;
5. assembly sequence and fixture requirements;
6. safety and risk checklist;
7. inspection plan and measured results;
8. revision manifest and provenance references;
9. product photographs and commercialization notes when applicable.

## 9. Quality gates

| Gate | Required evidence |
|---|---|
| Design definition | Brief, geometry source, units and revision |
| Material suitability | Identified material, measured diameter and condition |
| Path feasibility | Bend radius, access, intersections and support review |
| Fabrication readiness | BOM, tool list, process sequence and safety review |
| Assembly conformance | Actual-versus-planned deviations and joint inspection |
| Visual quality | Silhouette, spacing, symmetry, finish and presentation review |
| Electrical safety (if energized) | Reviewed low-voltage design, isolation and applicable electrical tests |
| Release readiness | Complete artifact package, rights/provenance and cost record |

Statuses must be evidence-based: PASS, FAIL, NOT RUN or BLOCKED. A proposed design is not a verified artifact; a rendered preview is not fabrication evidence.

## 10. Digital implementation direction

A future WASM software capability may compose existing EKTA geometry and visual tools:

- import: SVG, DXF, image, schematic export, graph JSON and structured brief;
- normalize: units, coordinate frame, scale and path topology;
- model: path graph, material profile and component references;
- plan: cut list, bend list, BOM, assembly order and collision checks;
- preview: 2D/3D rendering and layer inspection;
- export: SVG/DXF/JSON/CSV/PDF-compatible fabrication package;
- verify: schema validation, geometric constraints, link/provenance checks and reproducible test fixtures.

Prefer open, documented interchange formats and dependency-light local-first execution. Existing CAEA Generative Visual Lab and UWIA composition are integration points; neither is replaced.

## 11. Initial implementation work packages

| ID | Deliverable | Acceptance condition |
|---|---|---|
| WASM-01 | Wire-art practice and material map | Families, use cases and limits documented |
| WASM-02 | Path and material data contract | Explicit units, junction semantics and validation rules |
| WASM-03 | Fabrication planning template | Cut/bend/joint/support schedule is reproducible |
| WASM-04 | Safety and inspection checklist | Electrical, mechanical and process hazards separated |
| WASM-05 | WIRE-SCHEMATIC-001 prototype | Physical artifact inspected against a recorded plan |
| WASM-06 | Digital path generator prototype | Deterministic input/output and geometry tests |
| WASM-07 | UWIA profile integration | Reuses existing workspace, tools and workflow governance |
| WASM-08 | Product feasibility study | Cost, time, repeatability, demand and rights assessed |

## 12. Maturity and limitations

This v0.1.0 package records a proposed engineering-art domain and one prototype direction. It does not claim an implemented path generator, tested material database, certified electrical design, qualified fabrication process, measured product economics or commercial demand. All physical prototypes require their own inspection and evidence records.

## 13. Navigation

- [Design methods and geometry](DESIGN_METHODS.md)
- [Materials, fabrication and safety](MATERIALS_FABRICATION_SAFETY.md)
- [WIRE-SCHEMATIC-001 prototype specification](WIRE_SCHEMATIC_001.md)
