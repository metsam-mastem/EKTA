# CAEA — Creative Engineering Workspace Profile

**Document ID:** EKTA-DOM-CAEA-WORKSPACE-0001  
**Revision:** 0.1.0  
**Status:** PROPOSED — integration profile  
**Parent:** CAEA / UKA-06  
**Host architecture:** Universal Workbench Integration Architecture (UWIA)  
**Related subsystem:** EKTA Invention Factory

## 1. Ownership and reuse decision

CAEA does not create a second workbench runtime. It contributes a domain profile to the existing UWIA profile family and uses EKTA Invention Factory for opportunity intake, experiment planning and productization.

- UWIA owns workspace composition, toolboxes, adapters, invocation envelopes, permissions and lifecycle.
- EKTA Studio owns the host interaction shell where available.
- Plugin Orchestration owns plugin/tool workflow planning and execution governance.
- Invention Factory owns opportunity triage, experiment records and product portfolio workflows.
- CAEA owns artistic context, creative briefs, media/material/technique knowledge, artistic evaluation and discipline-specific acceptance criteria.
- Specialist EKTA domains own canonical technical depth for electronics, mechanics, software, acoustics, materials, safety and manufacturing.

The profile is a composition, not a new taxonomy, plugin registry, graph predicate set or execution engine.

## 2. Profile intent

Support a creator or engineer through a traceable path from creative intent to a tested artifact or performance:

BRIEF → DISCOVER → MODEL → GENERATE → SELECT → PROTOTYPE → INTEGRATE → REVIEW → DELIVER → LEARN

The workflow supports purely artistic work as well as hybrid physical/digital systems. It must not force every artwork into an industrial product lifecycle.

## 3. Workspace modes

| Mode | Purpose | Typical outputs |
|---|---|---|
| Art Research | Explore concepts, movements, theories, sources and context | Research brief, source register, concept map |
| Visual Generative Lab | Generate deterministic 2D/3D visual systems | Sketch, SVG, PNG, parameter set, source code |
| Material & Fabrication Lab | Test materials, finishes, assembly and processes | Sample record, BOM, process plan, risk notes |
| Sonic & Media Lab | Create sound, image, video and time-based work | Audio/video assets, timeline, cue sheet |
| Interactive Systems Lab | Combine software, sensors, electronics and interaction | Interface model, interaction spec, prototype |
| Performance & Spatial Lab | Plan choreography, staging, lighting, space and audience movement | Score, stage plan, cue list, rehearsal record |
| Product Validation Lab | Evaluate demand, cost, repeatability and delivery | Cost sheet, pilot report, product decision |

## 4. Creative brief contract

A brief should capture:
- problem, intention or question;
- audience, context, site and cultural setting;
- desired experience or effect;
- medium, discipline and representation;
- constraints: time, budget, equipment, material, dimensions and environment;
- accessibility and participation requirements;
- safety, ethics, consent and rights constraints;
- references and source provenance;
- acceptance criteria separated into artistic, technical, operational and commercial dimensions.

A brief can be incomplete during discovery. Unknown values must remain explicit rather than filled with guesses.

## 5. Workflow stage contracts

| Stage | Required input | Required output | Gate |
|---|---|---|---|
| DISCOVER | Brief/question | Source set, concept candidates, context | Provenance and rights screened |
| MODEL | Candidate direction | Sketch, score, geometry, system diagram or model | Assumptions recorded |
| GENERATE | Model and parameters | Multiple candidate artifacts | Seed, tool and parameters retained |
| SELECT | Candidate set and criteria | Chosen variant and rationale | Trade-offs documented |
| PROTOTYPE | Chosen variant | Smallest informative prototype | Risk and cost bounded |
| INTEGRATE | Prototype components | Integrated artifact/system | Interface and dependency review |
| REVIEW | Acceptance criteria | Separate artistic/technical/safety review | Critical blockers resolved |
| DELIVER | Approved artifact | Export package, instructions, provenance | Rights and delivery checks |
| LEARN | Test and feedback evidence | Revision, reusable method, next action | Findings retained |

## 6. Toolbox families (catalog candidates, not installed adapters)

These are tool families for evaluation. Listing a tool here does not mean EKTA has installed, integrated, tested or approved it.

| Family | Candidate tools | Primary role | First deployment target |
|---|---|---|---|
| Browser creative coding | p5.js, native Canvas, SVG | 2D generative visuals and learning | Browser / offline static package |
| Procedural 3D | Blender Geometry Nodes | Parametric geometry, animation and rendering | Desktop |
| Vector and raster | Inkscape, Krita, GIMP | Illustration, vector editing and image processing | Desktop |
| Interactive 3D | Godot, three.js | Real-time scenes and interactive installations | Browser / desktop |
| Physical computing | Arduino toolchain, microcontrollers | Sensors, actuators and light/sound control | Desktop + controlled device adapter |
| Audio patching | Pure Data, SuperCollider | Sound synthesis and interactive audio | Desktop / local process |
| Fabrication | FreeCAD, OpenSCAD, slicers | Parametric CAD, mesh and fabrication preparation | Desktop |
| Evidence and planning | EKTA Invention Factory, Git, structured records | Experiments, revisions, costs and provenance | Git-native / local |

Selection criteria: open-source license and exact version; active maintenance; platform and hardware requirements; offline capability; export formats; accessibility; integration cost; reproducibility; and commercial redistribution obligations.

## 7. Capability and permission ceiling

Initial profile should be read-only or local-workspace editing by default:
- permitted baseline: DISCOVER, INSPECT, VIEW, IMPORT, EXPORT, EDIT;
- optional, bounded local actions: BUILD, SIMULATE, TEST;
- disabled by default: FLASH, DEVICE_CONTROL, PUBLISH.

A tool manifest cannot grant itself permissions. Physical device control, publication, paid API calls and external uploads require a separate policy decision and explicit approval. Restoring a workspace never triggers execution.

## 8. Resource strategy

Prioritize low-resource browser and local workflows:
- no mandatory cloud account;
- no external CDN dependency for the first offline prototype;
- bounded canvas resolution and object count;
- exportable source and artifact files;
- no background animation unless explicitly requested;
- no auto-save of private work to remote services;
- disclose memory, CPU, GPU and storage needs for heavyweight adapters.

## 9. Evaluation model

Keep separate records for:
- artistic intent and coherence;
- technical function and measured performance;
- structural/electrical/optical/acoustic/chemical safety as applicable;
- usability, accessibility and audience experience;
- rights, consent, attribution and cultural protocols;
- cost, time, repeatability and customer evidence.

A successful rendering is not a successful product, and technical correctness is not a substitute for artistic judgment.

## 10. First implementation slice

The first executable slice is a dependency-free browser-based generative visual lab using native Canvas and SVG export. It is intentionally narrower than the full CAEA profile.

- MVP specification: GENERATOR_MVP_SPEC.md
- Offline prototype: workbench-prototype/index.html

## 11. Acceptance criteria

1. Opens from a local file without network access.
2. Same seed and parameters reproduce the same geometry.
3. Controls are keyboard-accessible and labeled.
4. PNG and SVG exports preserve the selected design.
5. No user artifact is uploaded or persisted remotely.
6. Source, parameter values and export provenance are documented.
7. Unsupported features are not presented as implemented.

## 12. Maturity boundary

This profile and its first visual prototype do not implement a general-purpose art editor, CAD system, audio/video DAW, hardware controller, cloud collaboration, AI generation, or production-ready creative marketplace.
