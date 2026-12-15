# EKTA Texture, Structure & Pattern Atlas (TSPA)

**Document ID:** EKTA-DOM-TSPA-0001  
**Revision:** 0.1.0  
**Status:** PROPOSED — initial domain architecture and research baseline  
**Parent fields:** UKA-06 Arts; UKA-07 Engineering; UKA-14 Trades and crafts  
**Related domains:** CAEA, PAPERFORGE, materials/manufacturing, textile/fashion, architecture, product design, computational geometry, imaging and surface engineering.

## 1. Purpose and scope

TSPA is a cross-disciplinary atlas for describing, analyzing, designing, measuring, fabricating and applying texture, structure, pattern, motif, weave, grain, morphology, relief and spatial repetition. It covers natural and biological surfaces, material microstructure, textile construction, decorative and functional patterns, architectural surfaces, printed graphics, digital materials, procedural generation and inspection.

This is an additive specialist domain. It does not replace EKTA canonical taxonomy, USDO facets, CAEA, PAPERFORGE or materials/manufacturing. It links to those domains through stable identifiers and governed typed relations.

## 2. Core distinctions

| Term | Operational meaning |
|---|---|
| Texture | Perceived or measured surface character arising from geometry, material, optics and interaction |
| Surface topography | Geometric height/shape distribution at a stated scale and measurement bandwidth |
| Microstructure | Internal material arrangement at micro/meso scales |
| Macrostructure | Organization of visible or functional components at larger scale |
| Pattern | Rule-governed spatial, temporal, chromatic or symbolic arrangement |
| Motif | Recognizable repeatable unit or visual/structural element |
| Grain | Directional or statistical structure in a material |
| Weave | Interlacement topology of yarns/fibers or equivalent elements |
| Relief | Surface height variation intentionally or naturally expressed |
| Finish | Process-induced final surface state and appearance |

**Critical distinction:** Texture is not synonymous with pattern. A random rough surface may have texture without a designed motif; a flat printed pattern may have strong repetition without measurable relief. One artifact can contain all these dimensions.

## 3. Multiaxial classification

Classify records independently across these axes:
1. Entity: surface, bulk material, fiber, yarn, sheet, coating, object, image, volume, field or process.
2. Origin: natural, biological, geological, manufactured, computational, artistic or hybrid.
3. Scale: nano, micro, meso, macro and architectural/landscape; state units and observation method.
4. Dimensionality: point distribution, line/strand, 2D surface, 2.5D height field, 3D volume or time-varying.
5. Organization: ordered, periodic, quasi-periodic, hierarchical, stochastic, correlated, graded, anisotropic, isotropic or hybrid.
6. Representation: tactile, visual, geometric, spectral, statistical, symbolic, semantic, topological or procedural.
7. Mechanism: growth, deposition, fracture, erosion, deformation, assembly, weaving, printing, machining, coating, molding or computation.
8. Function: aesthetic, tactile, optical, acoustic, thermal, fluidic, structural, tribological, biological, grip, adhesion or information encoding.
9. State: raw, processed, finished, aged, damaged, repaired or simulated.
10. Evidence: observed, measured, inferred, simulated, artist-described or hypothesized.

## 4. Domain map

- TSPA-01 Texture science and perception: tactile/visual texture, scale, spatial frequency, contrast, roughness perception.
- TSPA-02 Surface topography and metrology: profile, areal topography, roughness, waviness, lay and defects.
- TSPA-03 Natural and biological textures: wood, stone, mineral, soil, water, ice, skin, leaf, bark, shell, feather, fur and cellular patterns.
- TSPA-04 Material microstructures: grains, phases, precipitates, pores, fibers, inclusions, lattices, composites and fracture morphology.
- TSPA-05 Fibers, yarns and textile structures: fiber morphology, yarn construction, weave, knit, braid, nonwoven, felt, embroidery and finishing.
- TSPA-06 Pattern geometry and mathematics: symmetry, tilings, tessellations, ornament, grids, spirals, fractals, quasi-crystals, graph and grammar systems.
- TSPA-07 Decorative and visual pattern: motif, repeat, rapport, colorway, border, all-over, placement print and camouflage.
- TSPA-08 Functional and engineered surfaces: grip, drag, wettability, anti-fouling, optical control, heat transfer and acoustic absorption.
- TSPA-09 Surface processes and fabrication: embossing, engraving, etching, texturing, machining, molding, additive manufacturing, coating and printing.
- TSPA-10 Digital texture and material pipelines: image maps, procedural shaders, PBR materials, displacement, normal/bump maps, scanning and asset interchange.
- TSPA-11 Inspection and quality: imaging, segmentation, defect detection, classification, repeatability, sampling and acceptance criteria.
- TSPA-12 Applications and product systems: fashion, interiors, architecture, packaging, art, product design, automotive, electronics and manufacturing.

## 5. Canonical record families

Texture; surface; topography; profile; material microstructure; grain; fiber; yarn; weave; knit; braid; nonwoven; motif; pattern; repeat; tiling; tessellation; texture map; shader; surface treatment; coating; process; instrument; measurement; defect; specimen; reference image; dataset; standard; test method; application; design study; manufacturing case.

Record identity must be stable and separate from labels, translations, images and file paths. Reuse EKTA record contracts and propose new prefixes only through schema governance.

## 6. Interoperability boundaries

- UKA owns the universal field map and epistemic distinctions.
- CAEA owns artistic theory, visual language, craft and creative practice.
- PAPERFORGE owns paper, fiber, printing, ink, color, coating and print production details.
- Materials/manufacturing owns material composition, processing, mechanical behavior and industrial production.
- USDO provides orthogonal descriptive facets such as form, structure, topology, scale and dimensionality.
- Computational geometry and imaging own mathematical, image-processing and spatial-computing methods.

TSPA provides cross-domain navigation and focused texture/pattern knowledge; it must not duplicate specialist technical records.

## 7. Evidence and maturity

A visual resemblance is not proof of shared origin, material, biological function or manufacturing process. Scientific and engineering claims should state specimen/context, scale, method, units, uncertainty, source and limitations. Separate measured data from visual interpretation, cultural meaning, design intent and generated hypotheses.

**Initial maturity:** PROPOSED. This package establishes a domain model and research plan. It does not claim exhaustive corpus coverage, validated recipes, instrument calibration, runtime integration or industrial qualification.

## 8. Navigation

- [Domain taxonomy](DOMAIN_TAXONOMY.md)
- [Texture and surface science](TEXTURE_AND_SURFACE_SCIENCE.md)
- [Textile and fiber structures](TEXTILE_AND_FIBER_STRUCTURES.md)
- [Pattern geometry and systems](PATTERN_GEOMETRY_AND_SYSTEMS.md)
- [Processes and applications](PROCESSES_AND_APPLICATIONS.md)
- [Measurement and inspection](MEASUREMENT_AND_INSPECTION.md)
- [Digital texture pipelines](DIGITAL_TEXTURE_PIPELINES.md)
- [Research register](RESEARCH_REGISTER.md)
- [Workplan and acceptance gates](WORKPLAN.md)
- [Architecture decision](ADR-TSPA-0001-DOMAIN-BOUNDARY.md)


## Visual assets and structured records

- [Visual specimen library](VISUAL_SPECIMEN_LIBRARY.md) — original SVG plates with captions and usage limits.
- [Offline HTML gallery](gallery.html) — self-contained gallery page with relative local asset paths.
- [Asset validation utility](../../tools/tspa/validate_tspa_assets.py) — standard-library checks for SVG/XML, JSON and catalogue references.
- [Visual asset index](visual-asset-index.json) — machine-readable asset manifest and provenance.
- [Pattern catalogue](PATTERN_CATALOG.csv) — starter pattern records and geometric descriptors.
- [Pattern record schema](schemas/pattern-record.schema.json) — proposed JSON Schema for pattern records.
- [Surface specimen template](templates/surface-specimen.template.json) — capture and metrology metadata template.

The included SVGs are explanatory schematics, not measured sample images. Photographic and microscopic datasets require separate rights and provenance checks.
