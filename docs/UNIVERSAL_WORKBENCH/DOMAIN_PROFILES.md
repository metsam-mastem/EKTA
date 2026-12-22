# UWIA — Cross-Domain Profile Catalog

**Status:** PROPOSED / profile taxonomy, not canonical EKTA taxonomy

## 1. Profile rules

Profiles are reusable compositions of workspace templates, toolbox references, workflow templates, context requirements and acceptance controls. They are not new Engineering Territory or Engineering Domain identifiers.

Profile names below are functional groupings. Canonical classification must continue to use the existing EKTA taxonomy registries and approved UKA crosswalks.

## 2. Initial profile families

| Profile ID | Work area | Workspace composition | Candidate toolbox families |
|---|---|---|---|
| UWIA-PROF-RESEARCH | Research and discovery | Research workspace, source register, claim review | Search, reference manager, PDF/document analysis, notebooks |
| UWIA-PROF-SOFTWARE | Software and systems | Repository, code, terminal, tests, issue/workflow | Git, IDE, language runtimes, debugger, CI |
| UWIA-PROF-HARDWARE | Electronics and embedded | Schematic, PCB, firmware, device lab | KiCad, compiler, programmer, logic analyzer, UDDF adapters |
| UWIA-PROF-AI | AI and agent engineering | Model catalog, datasets, evaluation, agent workflow | Ollama/llama.cpp adapters, RAG, MCP, eval harness |
| UWIA-PROF-DATA | Data and analytics | Dataset, query, notebook, visualization | SQL, Python, ETL, graph, statistics and charts |
| UWIA-PROF-SCIENCE | Scientific computing | Notebook, simulation, measurement and reproducibility | Python, Octave, Scilab, OpenModelica and domain solvers |
| UWIA-PROF-DESIGN | UX, visual and product design | Design canvas, assets, review and prototype | Figma handoff, Inkscape, image tools, diagramming |
| UWIA-PROF-CAD3D | Mechanical and 3D | CAD, mesh, assembly, simulation handoff | FreeCAD, Blender, STEP/IGES/STL utilities |
| UWIA-PROF-MANUFACTURING | Fabrication and production | Process plan, machine setup, quality and traceability | CAM, slicers, CNC interfaces, metrology and maintenance |
| UWIA-PROF-AUTOMATION | Industrial and workflow automation | Flow editor, device map, monitoring and simulation | Node-RED, PLC/SCADA adapters, MQTT and protocol analyzers |
| UWIA-PROF-CREATIVE | Arts, media and content production | Brief, assets, timeline, review and export | Vector/raster tools, audio/video editors, 3D and publishing adapters |
| UWIA-PROF-WIRE-ART | Wire art and schematic fabrication | CAEA design brief, geometry/path plan, material profiles, fabrication record and inspection | SVG/DXF tools, FreeCAD/Blender, hand-forming tools, measurement and evidence capture |
| UWIA-PROF-BUSINESS | Product, operations and commerce | Opportunity, customer evidence, unit economics and delivery | CRM, spreadsheets, analytics, inventory and proposal tools |
| UWIA-PROF-FIELD | Field service and maintenance | Asset registry, work order, checklist and measurement | Mobile capture, diagnostics, device interfaces and reporting |
| UWIA-PROF-LEARNING | Education and skills | Curriculum, lab, exercises and assessment | Documentation, simulators, notebooks and quiz/assessment tools |

## 3. Profile composition model

A profile references, but does not copy:
- workspace template ID and version;
- one or more toolbox IDs and version constraints;
- workflow template IDs;
- relevant canonical taxonomy IDs;
- required context fields;
- capability ceiling and approval rules;
- output artifact types and acceptance tests.

## 4. Cross-domain workflows

Examples of valid multi-profile compositions:
- Product development: Research → Design → Software/HW → Manufacturing → Quality → Commercialization.
- Smart device: Hardware → Embedded Software → Automation → Data → Operations.
- Creative product: Research → Creative → CAD/Fabrication → Commerce.
- Scientific instrument: Science → Hardware → Firmware → Data → Verification.
- AI-assisted engineering: Research → AI → Software → Verification → Evidence.
- Wire-art product: Research → Creative → Wire Art → CAD/Fabrication → Quality → Commercialization.

A cross-domain workflow retains the ownership and validation rules of every participating profile. A single overall PASS cannot conceal a failed critical domain gate.

## 5. Coverage policy

The initial catalog is a starter set, not an exhaustive map of all human knowledge or industry. New profiles require:
1. a real user task and bounded outcome;
2. mapping to existing canonical taxonomy;
3. reuse analysis of current EKTA projects and tools;
4. resource, platform, safety and licensing review;
5. measurable acceptance criteria.
