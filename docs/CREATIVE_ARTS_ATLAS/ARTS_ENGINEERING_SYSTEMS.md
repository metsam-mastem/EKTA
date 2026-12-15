# Arts Engineering Systems — Technical Domain Map

**Document ID:** EKTA-DOM-CAEA-ENG-0001  
**Revision:** 0.1.0  
**Status:** PROPOSED — architecture and research map  
**Parent:** CAEA / UKA-06  
**Scope:** Engineering principles, methods, technologies and lifecycle systems used to conceive, design, fabricate, operate, preserve and evaluate artistic works and creative environments.

## 1. Terminology and directionality

The following directions are related but not interchangeable:

- **Art Engineering:** applying engineering knowledge to artistic intent, media, artifacts, instruments, installations, venues and production systems.
- **Engineering Through Art:** using artistic inquiry, visualization, embodied experimentation, narrative, interaction and aesthetic exploration to investigate or communicate engineering problems.
- **Engineering of Creative Tools:** designing software, hardware, instruments, machines, interfaces and production infrastructure used by creators.
- **Creative Engineering:** an interdisciplinary process that combines artistic exploration with engineering constraints, experimentation and verification.

A project may occupy several directions. Each record must state which direction is being described.

## 2. Engineering subdomains

### 2.1 Creative systems and requirements engineering
Creative brief analysis; stakeholder and audience research; intent-to-requirement translation; functional and non-functional requirements; experiential requirements; constraints; acceptance criteria; traceability; risk and uncertainty analysis.

### 2.2 Materials and fabrication engineering
Material selection; material characterization; surface engineering; joining; forming; casting; machining; additive manufacturing; textile processes; ceramics and glass processes; conservation-compatible fabrication; tolerances; fixtures; jigs; assembly; finishing; repairability; lifecycle assessment.

### 2.3 Optical, lighting and imaging engineering
Illumination; optics; lenses; projection; camera systems; color management; spectral measurement; display technologies; spatial mapping; photometry; visual ergonomics; glare and flicker assessment.

### 2.4 Acoustics and sonic systems
Room acoustics; electroacoustics; transducers; instrument acoustics; sound reinforcement; spatial audio; audio signal chains; noise control; measurement; synchronization; loudness and accessibility.

### 2.5 Electronics, sensing and embedded interaction
Sensors; actuators; microcontrollers; power systems; signal conditioning; control loops; embedded firmware; lighting control; haptics; interactive surfaces; networked installations; fault handling and safe shutdown.

### 2.6 Mechanical, kinetic and robotic systems
Kinematics; mechanisms; motion control; structural dynamics; load analysis; bearings and transmissions; robotic choreography; cable management; guarding; emergency stop; human proximity; reliability and maintainability.

### 2.7 Software, computational and data-driven art systems
Creative coding; procedural modeling; graphics pipelines; simulation; rendering; real-time engines; generative systems; computer vision; audio processing; interactive narrative; data visualization; version control; reproducibility; digital preservation.

### 2.8 Spatial, architectural and environmental systems
Spatial programming; human factors; circulation; accessibility; temporary structures; exhibition systems; environmental controls; acoustic and lighting integration; installation logistics; site constraints and emergency egress.

### 2.9 Production and operations engineering
Production planning; process routing; capability assessment; work instructions; resource scheduling; quality assurance; metrology; maintenance; inventory; documentation; packaging; transport; installation and de-installation.

### 2.10 Conservation and digital continuity engineering
Condition assessment; environmental monitoring; preventive conservation; reversible intervention; materials compatibility; digital asset preservation; format migration; emulation; provenance; version and dependency capture.

## 3. Creative system reference architecture

A creative artifact or installation can be modeled as a system with the following layers:

1. **Intent layer:** artistic objective, meaning, context, audience and experience.
2. **Specification layer:** measurable requirements, constraints, acceptance criteria and rights.
3. **Representation layer:** sketches, scores, diagrams, models, geometry, storyboards and digital twins.
4. **Material/media layer:** physical materials, sound, light, image, text, motion, data and interaction.
5. **Implementation layer:** fabrication, coding, assembly, recording, rehearsal and integration.
6. **Control/runtime layer:** power, sensing, actuation, software, operators, schedules and environmental conditions.
7. **Verification layer:** functional tests, safety checks, measurements, usability and artistic review.
8. **Lifecycle layer:** transport, installation, operation, maintenance, conservation, reuse and retirement.
9. **Evidence layer:** requirements traceability, source provenance, test records, media rights and revision history.

Not every artwork requires every layer. The model is a diagnostic framework, not a mandatory industrialization of artistic practice.

## 4. Engineering workflow

`INTENT → DISCOVERY → REQUIREMENTS → CONCEPTS → REPRESENTATION → PROTOTYPE → INTEGRATION → VERIFICATION → INSTALLATION → OPERATION → EVALUATION → PRESERVATION`

At each stage record:
- inputs and assumptions;
- decisions and alternatives;
- responsible discipline and practitioner;
- tools, material and software versions;
- cost, time, energy and resource use;
- safety and rights constraints;
- acceptance evidence and unresolved deviations.

## 5. Verification dimensions

Separate the following assessment dimensions:

| Dimension | Example evidence |
|---|---|
| Artistic intent | Curatorial rationale, creator review, audience interpretation |
| Functional performance | Test cases, operating envelope, interaction logs |
| Structural/mechanical | Load calculations, inspection, fatigue and stability tests |
| Electrical/thermal | Schematics, protection checks, temperature and power measurements |
| Optical/color | Luminance, illuminance, colorimetric measurements, viewing conditions |
| Acoustic | SPL, frequency response, intelligibility, reverberation and noise |
| Software/digital | Reproducible builds, test suites, latency, compatibility and recovery |
| Human factors | Accessibility review, usability studies, ergonomics and participant feedback |
| Safety | Hazard analysis, risk controls, emergency procedures and competent review |
| Lifecycle | Repairability, maintenance plan, material traceability and preservation plan |

Passing a technical test does not prove artistic quality; artistic approval does not establish safety or engineering reliability.

## 6. Cross-domain interfaces

CAEA owns artistic intent, media selection, creative requirements and context. Technical depth remains in existing specialist EKTA domains:

- materials/manufacturing and PAPERFORGE;
- mechanical engineering, robotics and control;
- electrical/electronic, semiconductor and embedded systems;
- software, graphics, AI and data engineering;
- acoustics, signal processing and measurement;
- building systems, accessibility, safety and reliability;
- product engineering, operations and commercialization.

Use explicit typed links and source ownership. Do not copy specialist taxonomies into CAEA.

## 7. High-value application classes

Interactive installations; kinetic sculpture; responsive architecture; projection mapping; immersive theatre; digital musical instruments; accessible performance systems; generative fabrication; robotic performance; computational textiles; sensor-driven public art; scientific visualization; digital heritage; adaptive game environments; low-cost creative production equipment.

## 8. Safety and governance boundary

Engineering involvement introduces real hazards. Structural, electrical, thermal, optical/laser, acoustic, chemical, biological, mechanical and public-installation risks require domain-specific assessment, applicable standards and competent review. This map is not a construction approval, electrical design sign-off, structural certification or permission to operate hazardous equipment.

## 9. Implementation work packages

| ID | Work package | Deliverable |
|---|---|---|
| CAEA-ENG-01 | Creative requirements engineering | Brief-to-requirement method and traceability template |
| CAEA-ENG-02 | Creative system architecture | Layered reference model and interface map |
| CAEA-ENG-03 | Material/process selection | Evidence-based selector with safety and lifecycle facets |
| CAEA-ENG-04 | Interactive and kinetic systems | Sensor/actuator/control patterns and hazard checklist |
| CAEA-ENG-05 | Digital and computational production | Reproducible creative pipeline patterns |
| CAEA-ENG-06 | Verification and evaluation | Multi-dimensional acceptance matrix |
| CAEA-ENG-07 | Installation and operations | Site, commissioning, maintenance and de-installation playbooks |
| CAEA-ENG-08 | Conservation and continuity | Physical/digital preservation records |

## 10. Maturity boundary

This document defines a technical map and proposed work packages. It does not claim that all subdomains are populated, that any specific installation is certified, or that a complete creative-engineering runtime exists.
