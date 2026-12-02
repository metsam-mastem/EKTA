# Package Identification and Component Taxonomy

**ID:** EKTA-EID-METHOD-0002 · **Revision:** 0.1.0 · **Status:** PROPOSED

## Independent axes
- Physical package: construction, material, outline, mounting, terminals, dimensions, thermal interface and insulation.
- Device class: resistor, capacitor, diode, BJT, MOSFET, IGBT, SCR, TRIAC, IC, sensor, relay, connector, module, etc.
- Product identity: manufacturer, exact MPN, suffix, package option, grade and lifecycle.

Do not infer one axis from another.

## Package observations
Record mounting method; body material; length/width/height; terminal count, pitch, spacing, width, thickness, form and plating; mounting-hole diameter/location; exposed or insulated tab; thermal pad; insulation layer; polarity/pin-one indicators; measurement method and uncertainty.

## Standards and drawings
Use applicable current editions of JEDEC JESD30 for descriptive semiconductor package designation, JEDEC JEP95 for registered outlines, IEC 60191 series where applicable, and manufacturer package drawings for exact dimensions and terminal numbering. Verify the official edition and scope. A similar outline does not prove a manufacturer's package code or tab connection.

## TO-220 caution
“TO-220-like” is only a visual family description. Variants may differ in tab insulation, body dimensions, terminal form, creepage/clearance, thermal resistance and pin assignment. Do not call a part TO-220AB or TO-220F verified until manufacturer drawing and physical measurements agree.

## EKTA taxonomy integration
Reuse existing EKTA domains and knowledge types. Potential domains include Electrical and Electronic Engineering; Semiconductor and Integrated Circuit Engineering; Embedded Systems and Firmware; Energy and Power Systems; Testing, Verification, Validation, and Quality Engineering; Documentation, Standards, and Engineering Governance. Select canonical IDs from existing registries; do not add parallel values here.

## Package decision output
Observed family (provisional); exact designation status; manufacturer package code; standard outline/revision; dimensions and uncertainty; terminal numbering/view direction; tab/case connection source; isolation evidence; unresolved differences.