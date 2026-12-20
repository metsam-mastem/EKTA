# Transformer Copper Winding Recovery and Reuse

**Document ID:** EKTA-HES-MAT-TR-0001  
**Revision:** 0.1.0  
**Status:** PROPOSED — initial engineering note; source verification and physical validation pending  
**Owner:** Hardware & Embedded Systems Engineering (HES)  
**Cross-domain:** CAEA / Materials, Tools and Workshop; EDPA; PESA; UEIL  
**Created:** 2026-12-20

## 1. Purpose and scope

This note records a small-scale material-recovery case involving cut transformer windings and a second, apparently intact transformer shown in user-supplied photographs. It defines candidate reuse paths, a conservative disassembly workflow, material classification fields, safety boundaries and follow-up verification.

This is a knowledge and workshop-planning record. It is not a transformer repair procedure, a mains-work authorization, a winding design, or evidence that the pictured parts have been electrically characterized.

## 2. Input evidence and observation limits

### 2.1 User-supplied visual evidence

- **Image A:** several copper-colored winding bundles and cut winding ends are visible. Some sections appear to be fine insulated winding wire; other sections appear to be bundled or stranded copper. The image is not sufficiently clear to establish conductor construction, exact alloy, wire gauge, enamel chemistry, thermal class, winding identity or insulation condition.
- **Image B:** a small transformer-like assembly is visible with a bobbin, winding pack, metal bracket/core parts and a red plastic component. The image does not establish the core geometry, primary/secondary identification, input voltage, output ratings, construction method, potting/adhesive, or whether the assembly is safe to dismantle.

### 2.2 Evidence classification

| Item | Current interpretation | Evidence state |
|---|---|---|
| Copper-colored winding material | Copper winding is plausible; composition and construction unverified | VISUAL / UNVERIFIED |
| Fine wire with surface insulation | Magnet wire / enamelled copper is a candidate identification | PROVISIONAL |
| Cut winding bundles | Suitable for sorting and non-powered material/art experiments after inspection | PROPOSED |
| Second transformer assembly | Transformer-like assembly; topology and ratings unknown | UNIDENTIFIED |
| Electrical usability | Not established by appearance or continuity alone | NOT TESTED |

Do not convert visual resemblance into a confirmed component identity. Use EID when markings or component identity need formal resolution.

## 3. Material classification and intake

Separate recovered material before assigning a reuse route.

| Material class | Recognition cues | Intake action | Candidate use |
|---|---|---|---|
| Enamelled magnet wire | Usually a single round conductor with thin bonded insulation; enamel may be transparent, amber, red or dark | Measure conductor diameter on a clean sample; inspect coating; record continuity and spool length | Low-voltage coils, inductors, educational experiments, sculpture |
| Stranded insulated copper | Multiple fine strands under an outer insulation layer | Identify strand count, approximate cross-section and jacket condition | Low-voltage wiring only after rating and condition checks; sculpture |
| Solid insulated copper | One conductor with a separate polymer insulation layer | Record conductor size and insulation condition | Prototyping and art; electrical use only after rating verification |
| Litz wire | Multiple individually insulated strands bundled together | Preserve strand bundle; do not strip or separate without a defined process | Specialized high-frequency winding research |
| Steel laminations / ferrite | Magnetic core pieces associated with the bobbin | Identify core material and geometry; protect brittle parts | Magnetic experiments and low-voltage prototypes |
| Bobbin, clips and brackets | Polymer former and mechanical retention parts | Record material/condition; inspect cracks and heat damage | Fixtures, winding forms and workshop reuse |

### 3.1 Minimum material record

For each recovered batch, record:

- material_id, source transformer/case ID and recovery date;
- conductor type: solid / stranded / litz / unknown;
- conductor material: copper / copper-clad / unknown;
- bare conductor diameter or cross-section, measurement method and uncertainty;
- insulation type and visible condition; do not infer thermal class from color;
- measured continuous length, mass and winding count where available;
- continuity/resistance measurement, instrument and test conditions;
- contamination, corrosion, kinks, cuts, solder joints and mechanical damage;
- intended reuse class, restrictions, reviewer and evidence references.

## 4. Reuse pathways

### 4.1 Electronics and experimental engineering

| Recovered material | Candidate experiment or component | Conditions and limitations |
|---|---|---|
| Continuous fine magnet wire | Solenoid / electromagnet | Low-voltage, current-limited experiment; calculate coil resistance and heating; secure the winding mechanically |
| Continuous fine magnet wire | Inductor or LC experiment | Measure inductance and resistance; document core geometry, frequency and measurement method |
| Fine wire and suitable bobbin | Educational transformer winding study | Use only as a non-mains educational exercise; winding ratio alone does not establish safe isolation |
| Winding and magnetic core | Induction demonstration | Keep source energy limited; measure induced voltage; prevent exposed conductive parts from becoming hazardous |
| Short wire fragments | Simple continuity, resistance and field demonstrations | Suitable for learning and fixtures; not suitable for precision winding |
| Core pieces | Magnetic material comparison | Identify material before drawing conclusions; ferrite and laminated steel behave differently with frequency |

### 4.2 Art, craft and product design

- **Wire-form sculpture:** line, contour, volume, radial structures and suspended forms.
- **Geometric construction:** spirals, lattices, polyhedra, symmetry systems and parametric wire forms.
- **Kinetic and light-responsive objects:** copper wire as a visible structural or decorative element; any powered lighting or motion system must use separately verified low-voltage electronics.
- **Material contrast:** combine copper with reclaimed wood, PET, paper, textiles or metal while keeping incompatible fabrication processes separated.
- **Jewelry and small objects:** use only inspected, deburred wire; assess skin contact, sharp ends, coatings and corrosion before product use.
- **Educational display:** expose a cutaway coil/core assembly as a non-powered demonstrator, with all sharp edges enclosed.

Do not describe a decorative copper winding as an electrically functional coil unless it has been measured and tested for that stated function.

### 4.3 Reuse suitability by wire condition

- **Long, continuous, undamaged wire:** preserve on a spool; highest potential for controlled winding experiments.
- **Short but continuous segments:** use for small non-critical coils, demonstrations and sculpture.
- **Kinked, cracked, oxidized or heavily abraded wire:** restrict to non-electrical art/material study or metal recycling.
- **Unknown mixed bundles:** quarantine and classify before use.

## 5. Conservative transformer disassembly workflow

### 5.1 Pre-disassembly gate

1. Identify the source equipment and obtain its label, model, input/output ratings and service information where available.
2. Disconnect all power sources. A transformer removed from a device may still be connected to capacitors or other energy-storage components.
3. Treat unknown equipment as potentially mains-connected. Verify de-energized condition using a suitable instrument and a competent procedure; do not rely on a switch position or visual inspection.
4. If the assembly is potted, resin-filled, burned, corroded, contaminated, or has unknown hazardous construction, stop and route it to a qualified repair/recycling service.
5. Photograph the assembly from all sides and record wire exits, labels, fasteners, core seams and bobbin geometry before disassembly.

### 5.2 Identify the core construction before selecting a method

| Construction candidate | Typical visual feature | Conservative approach |
|---|---|---|
| Laminated EI steel core | Stacked thin E- and I-shaped steel sheets | Inspect for clips, bands or accessible retaining features. Remove retention hardware without bending laminations; separate sheets only where they are designed to separate. |
| Ferrite core | One or more brittle dark ceramic-like core pieces around/inside a bobbin | Identify clamps or fasteners first. Do not hammer, twist aggressively, heat, grind or lever against the ferrite. If bonded and no safe release method is known, stop. |
| Toroidal core | Ring-shaped core with winding passing through its center | Do not assume the winding can be removed intact; assess whether cutting the winding is acceptable for the recovery objective. |
| Potted or encapsulated assembly | Resin or compound fills the winding/core area | Do not burn, heat or mechanically pulverize the encapsulant; stop pending material identification and qualified handling. |
| Unknown construction | Geometry or retention method cannot be identified | Do not improvise a disassembly method. Obtain clearer images and equipment data first. |

### 5.3 Winding recovery

If the unit has passed the pre-disassembly gate and its construction is understood:

1. Label the transformer and each winding before disturbing connections. Preserve the primary/secondary distinction as an **unverified label** unless confirmed from reliable documentation or tracing.
2. Photograph and record wire routing, taps, joints, insulation barriers and winding order.
3. Release the core retention method appropriate to the identified construction. Avoid impact or force that can fracture ferrite, deform laminations or damage the bobbin.
4. Expose the bobbin without cutting the wire if intact recovery is the goal.
5. Locate the outer winding end and unwind slowly under controlled tension onto a suitable spool. Stop if the wire binds, tears, flakes or becomes sharply kinked.
6. Keep separate windings and wire gauges separate. Do not combine primary and secondary material into one untraceable batch.
7. Inspect the bobbin, inter-layer barriers, tapes and insulation materials. Retain them as evidence; do not assume they are reusable electrical insulation.
8. Record recovered length, approximate mass, conductor diameter, damage and photographs.

If intact recovery is not possible, destructive separation may be considered only for material recycling, after electrical and material hazards have been assessed. Do not burn enamel or insulation to remove it; thermal decomposition can generate harmful fumes.

## 6. Electrical verification boundary

A multimeter continuity or resistance reading is only a basic screening result. It does not certify insulation strength, dielectric withstand, creepage/clearance, thermal class, current rating, transformer isolation or suitability for mains service.

Before any low-voltage experimental reuse:

- measure conductor diameter and DC resistance;
- estimate winding resistance against length and conductor size, documenting uncertainty;
- inspect the entire insulation coating and all termination points;
- measure inductance only with a documented instrument, frequency and fixture;
- use a current-limited, isolated low-voltage source for initial experiments;
- monitor temperature and stop on unexpected heating, odor, smoke, noise or insulation change;
- document the exact test circuit, supply limit, ambient conditions and result.

**Prohibited reuse based on this record:** mains wiring, mains transformer rewinding, high-voltage winding, safety isolation transformers, medical equipment, protective devices, or any safety-critical application. Recovered winding wire has unknown insulation system, thermal rating, history and mechanical integrity until independently qualified.

## 7. Safety and environmental controls

- No live disassembly. No mains energization as an identification technique.
- Stored-energy components in the source device require separate assessment and safe discharge by a competent person.
- Do not burn, flame-strip, solder-burn or chemically strip unknown insulation.
- Avoid uncontrolled cutting, grinding or hammering that creates sharp fragments, dust or ceramic-core debris.
- Wear eye protection and suitable cut protection during mechanical handling; collect wire ends and fragments in a closed container.
- Keep fine copper wire away from children and pets; thin wire can puncture or entangle.
- Separate copper, steel laminations, ferrite, polymers, tapes, resin and electronic waste into appropriate local waste streams.
- Follow applicable local electrical safety, occupational safety and waste rules. This note does not establish legal compliance.

## 8. Suggested workshop inventory and storage

Use separate labeled containers or spools:

- CU-MW-FINE — fine enamelled magnet wire, gauge measured or unknown;
- CU-MW-HEAVY — larger magnet wire;
- CU-STRANDED — stranded insulated copper;
- CU-SHORTS — short copper segments for art/education;
- CORE-STEEL-LAM — laminated steel;
- CORE-FERRITE — ferrite pieces;
- BOBBIN-POLYMER — recovered bobbins and formers;
- TRANSFORMER-UNKNOWN — unclassified assemblies awaiting inspection.

These are proposed local inventory labels, not new canonical EKTA taxonomy values. Use existing material identity and provenance contracts if the records are promoted into a shared registry.

## 9. Photo-based case record

| Case | Visible evidence | Initial disposition |
|---|---|---|
| TR-CASE-2026-12-20-A | Cut copper-colored winding bundles; fine wire and larger bundles are visible; image focus and lighting limit identification | Sort, inspect, measure; preserve any continuous lengths |
| TR-CASE-2026-12-20-B | Transformer-like assembly with bobbin/winding and metal parts; full construction and label are not visible | Do not prescribe a specific extraction sequence until full views and ratings are available |

The images are conversation evidence, not proof of material composition, electrical condition or safe reuse. Original image files remain in the conversation; this document does not claim that they were copied into the repository.

## 10. Acceptance and verification plan

| Check | Acceptance evidence | Current state |
|---|---|---|
| Visual classification | Clear multi-angle images and component label | NOT RUN — incomplete views |
| Conductor identification | Measured diameter, construction and inspection record | NOT RUN |
| Winding continuity/resistance | Instrument, range, conditions and readings | NOT RUN |
| Core identification | Geometry/material evidence | NOT RUN |
| Disassembly safety review | Source-device isolation and stored-energy assessment | NOT RUN |
| Recovery yield | Input/output mass and length record | NOT RUN |
| Low-voltage experiment | Circuit, current limit, temperature and measurement log | NOT RUN |
| Art prototype | Design record, sharp-edge/finish inspection | NOT RUN |

Use TEIR: Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate. Record PASS, FAIL, NOT RUN or BLOCKED only when the corresponding evidence exists.

## 11. Integration with existing EKTA authorities

- **HES:** transformer lifecycle, electrical characterization, safe recovery workflow and hardware evidence.
- **PESA:** magnetics, power conversion and supply-engineering boundaries; recovered windings are not presumed suitable for power equipment.
- **EDPA:** electromagnetism, circuit theory, inductance, resistance and measurement foundations.
- **EID:** visual identification and evidence-led component identity; this record does not assign an unverified transformer identity.
- **UEIL:** laboratory equipment, execution environment and physical-test controls.
- **CAEA:** artistic material use, wire-form sculpture, geometric construction, workshop process and material traceability.
- **Existing EKTA evidence/provenance systems:** source, image, measurement, revision and claim lineage.

No new top-level taxonomy, component registry, graph, electrical test runtime or material database is introduced.

## 12. Maturity and limitations

This revision is an initial documentation record based on user-supplied photographs and a bounded engineering interpretation. External standards research, source-backed material identification, exact transformer identification, physical disassembly, electrical tests, art prototypes, cost analysis and recycling-yield measurements are NOT RUN.

Promotion beyond PROPOSED requires primary-source review, exact equipment identification, measured material records, task-specific safety review and reproducible evidence.

## 13. Related documentation

- [HES domain index](README.md)
- [Hardware electronics workflow atlas](HARDWARE_ELECTRONICS_WORKFLOW_ATLAS.md)
- [PESA domain index](POWER_SUPPLY/README.md)
- [CAEA materials, tools and workshop atlas](../CREATIVE_ARTS_ATLAS/MATERIALS_TOOLS_AND_WORKSHOP_ATLAS.md)
- [CAEA domain index](../CREATIVE_ARTS_ATLAS/README.md)
- [EKTA Agent Operating Contract](../../AGENTS.md)
