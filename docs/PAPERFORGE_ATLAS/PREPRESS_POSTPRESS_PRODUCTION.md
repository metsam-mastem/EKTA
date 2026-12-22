# Prepress, Press, Postpress and Production Engineering

## 1. Prepress pipeline

Brief/specification → artwork → page geometry → font/image preflight → color management → trapping/separations → imposition → RIP → proof → approved production file.

Check page size, bleed, trim, safe area, resolution at final scale, fonts, overprint, transparency, spot colors, black generation, total area coverage, PDF standard/profile, image links, dielines and finishing marks. Requirements must be agreed with the actual print provider and process.

## 2. Digital file and interchange formats

- PDF/X family for defined print exchange use cases; select the appropriate part and conformance level.
- ICC profiles and characterization data for color workflows.
- SVG/PDF for vector artwork and cut paths, subject to downstream compatibility.
- TIFF/PNG/JPEG for raster assets, with format choice based on transparency, compression and workflow.
- CSV/JSON/XML for job tickets, variable data and production metadata.
- DXF and other CAD exchange formats for tooling/dielines only after unit, scale and geometry validation.

Never assume file extension alone proves conformance. Validate with the intended RIP and production system.

## 3. Press engineering

Press families include sheet-fed and web-fed offset, flexographic, gravure, screen, digital inkjet, electrophotographic, thermal, pad and specialty machines. Document feeder, transport, registration, impression, ink delivery, drying/curing, waste handling, sensors, control system, maintenance points and safety interlocks.

## 4. Postpress and converting

Cutting, slitting, sheeting, creasing, folding, perforating, die cutting, stripping, embossing, debossing, foil stamping, varnishing, spot UV, lamination, coating, binding, stitching, gluing, case making, edge finishing and packaging.

## 5. Production job record

Minimum fields: job ID/revision, customer specification, artwork revision/hash, substrate grade/lot, ink/coating lot, machine and tooling IDs, operator/workcell, process route, setup values, environment, production quantity, waste/rework, samples, inspection results, deviations, approval and delivery disposition.

## 6. Cost model

Estimate material consumption, setup waste, run waste, ink/toner, plates/screens/cylinders, tooling, labor, machine time, energy, finishing, maintenance allocation, packaging, logistics, quality cost, overhead and margin. Separate quoted price, estimated cost, actual cost and variance. Record currency, tax treatment, quote date, supplier and uncertainty.

## 7. Production readiness gate

No production recipe is approved until the substrate, ink, equipment, process window, measurement method, acceptance limits, safety review, waste route, operator instruction and repeatability evidence are recorded.
