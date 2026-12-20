# Antenna Art & Electromagnetic Sculpture

**Document ID:** EKTA-DOM-CAEA-ANTART-0001  
**Revision:** 0.1.0  
**Status:** PROPOSED — concept and engineering research map  
**Parent:** CAEA / UKA-06  
**Technical authorities:** Electronics, Digital Logic & Processor Engineering Atlas (EDPA); Hardware & Embedded Systems Engineering (HES); specialist RF/electromagnetics sources  
**Scope:** Artistic works that use antenna geometry, electromagnetic interaction, radio-frequency (RF) systems, sensing and signal visualization as material, subject or functional subsystem.

## 1. Purpose and terminology

Antenna Art combines artistic composition and engineering design of antennas or electromagnetic systems. It includes both functional antennas integrated into artworks and artworks that represent, visualize or respond to electromagnetic phenomena without themselves operating as antennas.

Keep these categories distinct:

- **Functional antenna artwork:** a designed antenna is integrated into a sculpture, installation, object or architectural element and is intended to transmit or receive within a specified band and operating envelope.
- **Antenna-inspired sculpture:** antenna forms and RF motifs are used as visual or spatial language; no RF performance is claimed.
- **Electromagnetic visualization:** measured or simulated signals are mapped to light, sound, motion, color or geometry.
- **Electromagnetically interactive artwork:** an RF receiver, sensor or other measurement subsystem drives an artistic response.
- **RF instrument / educational artwork:** a demonstrator exposes antenna behavior, resonance, directionality, coupling or propagation for learning and controlled experimentation.

The word *antenna* must not be used as a functional claim unless the design has a defined frequency range, feed/interface, intended polarization, impedance environment and test evidence.

## 2. Scope and classification

Classify records along independent dimensions rather than forcing each work into one style category.

| Dimension | Example values |
|---|---|
| Artistic form | Sculpture, wall work, kinetic installation, light installation, sound work, architectural installation, wearable or tabletop object |
| Engineering function | Receive, transmit, passive resonator, near-field coupling, sensing, signal display, non-functional representation |
| Antenna family | Dipole, monopole, loop, helical, Yagi-Uda, patch, slot, array, fractal or other sourced design |
| Geometry | Linear, planar, volumetric, spiral, radial, symmetric, recursive, fractal, parametric |
| Material | Copper, enamelled copper wire, brass, aluminium, steel, conductive textile, PCB copper, conductive polymer |
| Interaction | Static, responsive, kinetic, sonified, illuminated, networked, data-driven |
| Operating context | Receive-only, licensed transmission, unlicensed band, shielded laboratory, simulation-only, non-RF |
| Evidence state | Concept, calculated, simulated, fabricated, measured, reviewed, validated |

Antenna families are engineering classifications, not aesthetic styles. Fractal geometry is a design approach and does not by itself establish wideband or multiband performance.

## 3. Cross-domain architecture

A functional antenna artwork can be decomposed into the following layers:

1. **Artistic intent:** composition, meaning, context, audience, spatial placement and desired experience.
2. **RF requirements:** frequency/band, receive/transmit role, bandwidth, polarization, pattern, gain/directivity target, impedance and environment.
3. **Electromagnetic geometry:** conductor dimensions, topology, feed point, ground/reference structure, matching and mechanical supports.
4. **Material and fabrication:** conductor type, diameter, insulation, joints, supports, corrosion protection, tolerances and repair.
5. **RF interface:** feed line, connector, balun or matching network where required, receiver/transceiver interface and enclosure.
6. **Control and interaction:** microcontroller or computer, signal acquisition, filtering, event detection, mapping and fail-safe behavior.
7. **Visualization:** LED, display, projection, sound, motion, haptics or generative graphics.
8. **Verification:** calculation, simulation, impedance measurement, reception tests, pattern assessment where applicable, safety and artistic review.
9. **Lifecycle and evidence:** maintenance, revision, calibration, source provenance, test records, rights and installation documentation.

CAEA owns artistic intent, creative requirements and presentation. EDPA/HES and RF-specialist records own circuit, electromagnetic, embedded and measurement detail. Reuse those authorities rather than duplicating their taxonomies.

## 4. Antenna and form-factor exploration

The following are candidate families for artistic exploration. A selected design must be calculated and verified for its actual frequency and environment.

| Antenna family | Geometric affordance | Engineering considerations |
|---|---|---|
| Dipole | Linear pair, bilateral symmetry, folded or sculptural arms | Overall electrical length, feed balance, orientation and nearby objects |
| Monopole | Vertical stem, radial or branching base | Ground plane/counterpoise and installation surface |
| Loop | Closed ring, polygon, spiral or nested contours | Loop dimensions, tuning, conductor loss and coupling |
| Helical | Three-dimensional spiral or spring | Axial/normal modes, pitch, diameter, turns and ground plane |
| Yagi-Uda | Repeated parallel rods and directional rhythm | Element lengths/spacing, boom, feed and orientation |
| Patch / slot | Flat geometric panels, cut-outs and layered surfaces | Substrate permittivity/loss, ground plane, dimensions and feed |
| Array | Repeated elements, grids and modular panels | Element spacing, phase/amplitude feed, coupling and calibration |
| Fractal / space-filling | Recursive branching, self-similar outlines | Current distribution, feed placement, losses and measured bandwidth |

A visually complex or fractal outline is not inherently a better antenna. Performance depends on current distribution, electrical dimensions, materials, feed, ground/reference structure and surrounding environment.

## 5. Material and fabrication engineering

### 5.1 Reclaimed transformer wire

Reclaimed copper wire can be a useful prototyping material, but the source component does not determine antenna suitability.

Before use, record:

- conductor material and approximate diameter;
- solid or stranded construction;
- enamel/insulation type and condition;
- continuity and visible corrosion or mechanical damage;
- length available and winding history where known;
- whether the wire is from a transformer primary or secondary, if known.

Enamelled winding wire may require controlled removal of insulation at electrical joints. Avoid scraping or heating unknown coatings without suitable ventilation and material-safety review. Do not infer the original transformer's winding voltage, insulation rating or safety condition from wire appearance.

### 5.2 Other reclaimed materials

- **Wood/MDF:** useful for non-conductive fixtures and display bases; moisture, fasteners, coatings and nearby conductive parts can affect RF behavior.
- **PET sheet/bottle material:** useful for lightweight non-conductive forms and diffusers; characterize geometry and mechanical stability.
- **Copper/brass/aluminium:** conductive elements; account for joining method, oxidation, mechanical stiffness and surface finish.
- **Steel and mixed scrap:** can alter tuning, pattern and loss; do not place near an RF element without including it in the design and test configuration.
- **LEDs, wiring and controllers:** treat as potential RF noise sources; separate, filter or reposition based on measurement.

Reclaimed material is a cost and design input, not a substitute for electrical characterization.

## 6. Candidate prototypes

### P-01 — Geometric dipole wall sculpture
A symmetric two-arm copper-wire composition on an insulating support. First build a non-transmitting receive-only demonstrator. Define the target band before dimensioning; document feed geometry, orientation and nearby conductive structures.

### P-02 — Loop and spiral sculpture
A copper-wire loop or planar spiral supported by wood or PET. Compare multiple geometries only after selecting the operating band and measurement method. Distinguish an electrically small tuned loop from a decorative coil.

### P-03 — Fractal branching sculpture
A recursive branching conductor integrated into a sculptural tree or radial composition. Treat fractal geometry as a hypothesis to test, not a performance guarantee. Compare against a simple reference antenna using the same feed, receiver, position and environment.

### P-04 — Signal-responsive light sculpture
A receive-only antenna and suitable receiver provide a measured signal metric to a controller. Map a clearly defined measurement (for example, receiver-reported signal strength) to LED intensity, color, animation or sound. The visual output must not imply that it is a direct visualization of the electromagnetic field.

### P-05 — Modular antenna-art kit
Interchangeable antenna geometries, supports, feed fixtures and visualization modules. Each module has a versioned geometry record, target band, connection contract, safety notes and test report.

### P-06 — Architectural antenna installation
A larger installation in which conductive elements serve a verified RF role or are explicitly decorative. Structural loads, weathering, lightning exposure, electrical bonding, public access and local radio regulations require competent specialist review.

## 7. Interactive signal-visualization pipeline

ANTENNA → RF FRONT END / RECEIVER → MEASUREMENT DATA → FILTER / EVENT LOGIC → MAPPING → LED / AUDIO / MOTION / GRAPHICS

The measurement interface should identify what the receiver actually reports: RSSI, S-meter value, packet reception, frequency offset, spectrum samples or another documented quantity. These metrics are not interchangeable.

A visualization mapping should define:
- input quantity, unit, range and update rate;
- smoothing, thresholds, clipping and missing-data behavior;
- mapping to brightness, hue, sound, movement or geometry;
- calibration and latency expectations;
- behavior when no signal is present or the receiver disconnects;
- whether values are raw, normalized, estimated or simulated.

Avoid representing a single RSSI reading as absolute field strength unless the complete measurement chain is calibrated for that purpose.

## 8. Requirements and design workflow

1. Define whether the object is functional, interactive or purely representational.
2. Select receive-only or transmit/receive operation. Prefer receive-only for initial prototypes.
3. Define the target frequency or band and operating jurisdiction.
4. Specify installation environment, orientation, dimensions and nearby materials.
5. Select an antenna family using established RF references.
6. Calculate initial dimensions and document assumptions; do not rely on visual proportions alone.
7. Model or simulate where suitable tools and validated material parameters are available.
8. Fabricate a controlled prototype with documented material and geometry.
9. Measure with appropriate equipment and a repeatable setup.
10. Iterate geometry/feed/matching and record each revision.
11. Integrate the receiver/controller and visualization pipeline.
12. Complete electrical, mechanical, RF-regulatory and artistic reviews appropriate to the intended use.

## 9. Verification and evidence

Separate design stages and evidence. Do not label a concept or an untested build as validated.

| Stage | Required evidence | Status vocabulary |
|---|---|---|
| Concept | Intent, sketches, intended function and constraints | PROPOSED |
| Calculation | Equations, units, assumptions, dimensions and source | CALCULATED |
| Simulation | Model, solver/version, material parameters, boundary conditions and outputs | SIMULATED |
| Fabrication | As-built dimensions, material record, photographs and revision | FABRICATED |
| RF measurement | Instrument, calibration state, setup, frequency, environment, uncertainty and raw results | MEASURED |
| Functional evaluation | Receiver/visualization tests, repeatability and failure behavior | TESTED |
| Independent review | Specialist review and unresolved deviations | REVIEWED |
| Validation | Requirements traceability and acceptance evidence | VALIDATED |

Suggested measurements depend on the antenna and purpose: impedance/return loss or VSWR, resonance, bandwidth, received-signal comparison, radiation pattern and gain/directivity. Not every prototype needs every measurement; the selected test must support the stated claim.

Use a controlled comparison: same receiver, frequency, feedline, location, orientation, polarization, height, time window and nearby objects. Record environmental and interference conditions. A phone's signal indicator alone is not a calibrated antenna test instrument.

## 10. Safety and regulatory boundaries

- Never connect an artwork or reclaimed wire directly to mains electricity as an antenna experiment.
- Do not connect a homemade antenna to a transmitter or power amplifier until the RF design, matching, power handling, exposure and regulatory requirements have been reviewed.
- Initial prototypes should be receive-only and low-risk.
- Transmitting requires compliance with the applicable national radio spectrum rules, permitted bands, power limits, equipment requirements and licensing conditions.
- Outdoor or tall conductive installations require assessment of lightning, grounding/bonding, weather, structural stability and public-access risks.
- Avoid exposed sharp wire ends, unstable supports and accessible energized conductors.
- RF exposure, EMC and interference risks must be assessed for the actual frequency, power, duty cycle and installation.
- Do not claim regulatory compliance or safety certification without competent assessment and evidence.

## 11. Productization pathways

Potential product classes:
- tabletop and wall-mounted antenna sculptures;
- receive-only radio-art objects;
- signal-responsive lamps and installations;
- modular educational antenna-art kits;
- workshop kits for geometry, RF and measurement learning;
- commissioned architectural and exhibition installations;
- digital geometry libraries and fabrication templates.

Commercial validation should start with low-cost non-transmitting or receive-only prototypes. Evaluate bill of materials, build time, repeatability, installation complexity, durability, support burden, rights and customer demand before expanding the product range.

## 12. Initial bill-of-materials template

No fixed dimensions or quantities are specified until the target band and prototype are selected.

| Item | Candidate material/component | Selection data |
|---|---|---|
| Radiating element | Reclaimed enamelled copper wire or new conductor | Material, diameter, length, insulation |
| Support | Wood, MDF, PET or other suitable dielectric | Dimensions, stability, moisture and finish |
| Feed/interface | Coaxial cable and suitable connector | Impedance, frequency range, loss and strain relief |
| Matching/balun | Only if required by selected design | Circuit/topology, component ratings and measurement |
| Receiver | Band-compatible receive-only module or SDR | Supported band, sensitivity, interface and power |
| Controller | Microcontroller or computer | I/O, update rate, power and software |
| Visualization | LEDs, display, audio transducer or motion actuator | Electrical load, control interface and enclosure |
| Measurement | Appropriate RF instrument / analyzer / calibrated setup | Frequency range, calibration and uncertainty |
| Mechanical hardware | Insulators, fasteners, enclosure and cable relief | Material compatibility and safe assembly |

## 13. Research and toolchain work packages

- **ANTART-01 — RF fundamentals:** antenna parameters, propagation, impedance, polarization, feed systems and measurement.
- **ANTART-02 — Geometry catalogue:** parametric records for dipole, loop, helical, Yagi-Uda, patch, array and fractal candidates.
- **ANTART-03 — Material characterization:** reclaimed wire, conductor loss, insulation, support materials and fabrication tolerances.
- **ANTART-04 — Simulation workflow:** identify and evaluate open-source and commercial electromagnetic solvers; record licenses, supported methods and reproducibility.
- **ANTART-05 — Measurement workflow:** safe receive-only bench setup, calibration, comparison protocol and uncertainty.
- **ANTART-06 — Interactive visualization:** receiver data contracts, controller interface, mapping and failure behavior.
- **ANTART-07 — Product prototypes:** P-01 through P-06 with cost, build time and acceptance criteria.
- **ANTART-08 — Source and standards review:** exact RF references, local regulations, EMC, exposure, lightning and installation standards.

## 14. Source and maturity policy

This document records the concept architecture and candidate prototypes derived from ideation. It is not a reviewed RF design, a set of calculated antenna dimensions, a simulation result, a measured prototype, or a compliance assessment.

Before promoting a technical claim, attach an exact source and the relevant edition/section, record assumptions and limitations, and obtain specialist review where required. Candidate tool and standards lists belong in a separately maintained source register after version, license and applicability checks.

## 15. EKTA integration

- CAEA owns artistic form, intent, creative requirements, practice and presentation.
- EDPA owns scientific and electronic foundations, including electromagnetism and RF theory.
- HES owns hardware integration, embedded systems, test and lifecycle engineering.
- Existing materials, manufacturing, safety, measurement and software domains remain authoritative for their technical scope.
- Reuse EKTA identity, provenance, source, claim, evidence and revision conventions.
- Do not introduce a parallel canonical taxonomy, component registry or RF runtime as part of this document.
