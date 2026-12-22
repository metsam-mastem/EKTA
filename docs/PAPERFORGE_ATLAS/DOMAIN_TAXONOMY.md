# PAPERFORGE Domain Taxonomy

**Status:** PROPOSED — domain crosswalk, not a replacement taxonomy

## 1. Hierarchical domain map

### A. Fiber, pulp and paper materials
- Cellulose and hemicellulose science
- Lignin chemistry and fiber morphology
- Wood, non-wood and agricultural-residue fibers
- Recovered fiber, deinking and recycling
- Mechanical, chemical, semi-chemical and enzymatic pulping
- Pulp preparation, screening, cleaning and refining
- Paper, paperboard, tissue, specialty and synthetic substrates
- Coated, uncoated, barrier and functional papers
- Corrugated board, cartonboard and molded fiber

### B. Papermaking and converting
- Stock preparation and wet-end chemistry
- Forming, drainage, pressing and drying
- Sizing, coating, calendering and winding
- Reel handling, slitting, sheeting and converting
- Corrugation, folding carton and molded-pulp production
- Finishing, surface treatment and conditioning

### C. Printing process engineering
- Relief: letterpress, flexography, woodcut, linocut
- Planographic: lithography, offset
- Intaglio: engraving, etching, gravure, drypoint
- Porous/stencil: screen printing, stencil and risograph
- Digital: inkjet, electrophotographic/toner, thermal
- Transfer: sublimation, DTF, DTG, transfer and pad printing
- Functional: printed electronics, sensors and additive deposition
- Hybrid: combinations of analog, digital and finishing processes

### D. Color and image reproduction
- Radiometry, photometry and colorimetry
- Color appearance and visual assessment
- RGB, CMYK, multicolor and spot-color workflows
- ICC profiles, characterization data and device calibration
- Halftoning, screening, tone reproduction and dot gain
- Spectral measurement, ΔE and process control

### E. Ink, toner and functional fluids
- Pigments, dyes, binders, vehicles and additives
- Water-based, solvent-based, oil-based and UV-curable inks
- Toners, thermal ribbons and transfer media
- Conductive, dielectric, magnetic, optical and functional inks
- Dispersion, rheology, wetting, adhesion and curing

### F. Prepress, press and postpress
- Artwork, typography, layout and imposition
- Preflight, trapping, separations, RIP and proofing
- Plate, cylinder, screen, blanket and transfer systems
- Press mechanics, web handling, registration and drying
- Cutting, creasing, folding, die cutting, embossing and binding

### G. Substrate and surface engineering
- Surface energy, wettability and contact angle
- Primers, corona, plasma and flame treatment
- Coating, lamination, varnish and barrier layers
- Adhesion, abrasion, scratch, chemical and moisture resistance
- Surface texture, gloss, roughness and dimensional stability

### H. Application and industrial printing
- Packaging, labels and security features
- Books, publishing, commercial and transactional print
- Fine-art, photographic and craft printmaking
- Textile, apparel, leather and footwear
- Glass, ceramic, tile, metal, polymer and wood
- Construction, interiors, signage and large-format
- Automotive, electronics, medical and industrial marking

### I. Emerging and functional manufacturing
- Nanocellulose and cellulose-derived materials
- Paper-based flexible electronics
- Printed sensors, antennas and energy devices
- Printed circuit substrates and functional coatings
- 2D/3D additive manufacturing and direct ink writing
- Biofabrication and hydrogel deposition (specialist safety boundary)

### J. Production systems and assurance
- Equipment design, tooling and maintenance
- Automation, robotics, machine vision and inspection
- Process capability, SPC, traceability and quality systems
- Metrology, calibration and test laboratories
- HSE, chemical management and environmental performance
- LCA, circularity, recycling and waste minimization
- Cost engineering, production planning and commercialization

## 2. EKTA classification mapping

Proposed operational domain: `paper-print-color-engineering`.

Mapped territories:
- `mechanical-materials-manufacturing`
- `applied-interdisciplinary-engineering`

Related existing operational domains:
- `materials-manufacturing`
- `media-graphics-simulation`
- `electrical-electronic`
- `control-automation`
- `testing-verification-validation-quality`
- `product-project-engineering`
- `documentation-standards-governance`

Do not create a new territory or layer for PAPERFORGE. Chemical engineering is an important knowledge area, but no `chemical-process-engineering` ID exists in the inspected registry; do not use that string as a valid domain tag until separately approved and registered.

## 3. Classification examples

| Record | Domain | Layer | Knowledge type |
|---|---|---|---|
| Cellulose fiber | paper-print-color-engineering; materials-manufacturing | physical | material |
| Offset printing | paper-print-color-engineering; media-graphics-simulation | process | process |
| ICC profile | paper-print-color-engineering; media-graphics-simulation | data/representation | standard/tool |
| UV curing unit | paper-print-color-engineering; control-automation | equipment/control | component |
| Printed strain sensor | paper-print-color-engineering; electrical-electronic | physical/device | implementation |
| Cobb water absorption test | paper-print-color-engineering; testing-verification-validation-quality | test/measurement | test |

These are mapping examples, not canonical concept records. Exact layer and knowledge-type values must be selected from the current EKTA registries.
