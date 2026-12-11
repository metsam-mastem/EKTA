# Scientific and Engineering Discipline Coverage

**Atlas ID:** EKTA-SEA-0001  
**Status:** PROPOSED coverage taxonomy; reconcile mappings before canonical domain registration.

This is a navigation and gap-analysis matrix. It deliberately does not mint domain IDs or change the canonical taxonomy.

| ID | Discipline family | Included subjects and subdisciplines | Primary outputs |
|---|---|---|---|
| SEA-01 | Mathematics and mathematical sciences | Logic, set theory, discrete mathematics, algebra, number theory, geometry, topology, calculus, differential equations, linear algebra, tensor analysis, optimization, probability, statistics, numerical analysis, operations research, information theory, cryptography mathematics | Formal models, proofs, equations, numerical methods |
| SEA-02 | Physics and physical sciences | Classical mechanics, analytical mechanics, thermodynamics, statistical mechanics, electromagnetism, optics, photonics, acoustics, fluid mechanics, plasma, quantum physics, condensed matter, nuclear and particle physics, relativity, geophysics | Physical models, laws, measurements, simulations |
| SEA-03 | Chemistry and chemical engineering | General, organic, inorganic, physical, analytical, electrochemistry, spectroscopy, catalysis, reaction kinetics, process chemistry, chemical process design, separation, formulation | Molecular models, reaction networks, process flows, analytical results |
| SEA-04 | Materials and surface engineering | Metals, polymers, ceramics, composites, semiconductors, biomaterials, nanomaterials, corrosion, coatings, tribology, fracture, fatigue, phase diagrams, heat treatment, material characterization | Material specifications, process windows, test reports |
| SEA-05 | Earth, environment and climate | Geology, mineralogy, hydrology, oceanography, meteorology, climatology, remote sensing, environmental chemistry, ecology, geospatial analysis, resource systems | Geospatial datasets, environmental models, monitoring |
| SEA-06 | Life sciences and biotechnology | Biology, microbiology, genetics, molecular biology, biochemistry, bioinformatics, systems biology, biotechnology, bioprocessing, biomedical instrumentation | Biological models, assays, omics data, validated protocols |
| SEA-07 | Electrical and electronic engineering | Circuit theory, analog/digital electronics, power electronics, PCB, RF/microwave, antennas, sensors, instrumentation, EMC/EMI, signal conditioning, power systems | Schematics, PCB, firmware interfaces, measurement evidence |
| SEA-08 | Semiconductor and integrated circuits | Semiconductor physics, device models, process technology, IC design, analog/mixed-signal, digital design, verification, physical design, packaging, test, reliability | RTL, netlists, layouts, characterization, test vectors |
| SEA-09 | Computer science and architecture | Algorithms, data structures, automata, complexity, compilers, programming languages, operating systems, computer architecture, processors, memory, accelerators, parallel and distributed computing | Software artifacts, architecture models, benchmarks |
| SEA-10 | Software and platform engineering | Requirements, architecture, API, backend, frontend, mobile, desktop, embedded software, databases, testing, CI/CD, DevOps, SRE, observability, security engineering | Applications, services, packages, tests, release evidence |
| SEA-11 | Data and information systems | Data modeling, database systems, storage, ETL/ELT, streaming, metadata, data quality, governance, knowledge graphs, vector retrieval, search, analytics, visualization | Governed datasets, pipelines, indexes, analytical products |
| SEA-12 | AI and computational intelligence | ML, deep learning, reinforcement learning, optimization, NLP, speech, computer vision, multimodal systems, agents, retrieval-augmented generation, evaluation and interpretability | Models, datasets, evaluations, inference workflows |
| SEA-13 | Networking and telecommunications | Network architecture, Ethernet, IP, routing, switching, wireless, cellular, Wi-Fi, optical networks, RF links, network security, QoS, SDR, protocol engineering | Network designs, protocol implementations, coverage and performance reports |
| SEA-14 | Satellite, space and aerospace systems | Orbital mechanics, satellite buses, payloads, TT&C, ground stations, link budgets, navigation, GNSS, remote sensing, launch systems, avionics, aerospace structures, mission systems | Mission models, link budgets, telemetry, geospatial products |
| SEA-15 | Mechanical and mechatronic engineering | Statics, dynamics, machine design, mechanisms, kinematics, vibrations, fluid power, thermal design, tolerancing, CAD/CAE, mechatronics | CAD assemblies, engineering drawings, simulations |
| SEA-16 | Robotics and autonomous systems | Robot kinematics/dynamics, manipulators, mobile robots, drones, perception, localization, SLAM, planning, actuation, ROS, safety and verification | Robot models, plans, simulations, controlled test results |
| SEA-17 | Control and automation | Classical/modern control, system identification, estimation, PLC, SCADA, DCS, industrial networks, process control, instrumentation, functional safety | Control models, logic, HMI, commissioning records |
| SEA-18 | Energy and power systems | Generation, transmission, distribution, renewables, storage, batteries, hydrogen, power electronics, grids, protection, energy management, thermal systems | Energy models, sizing, protection studies, efficiency reports |
| SEA-19 | Civil, construction and infrastructure | Structural, geotechnical, transportation, water, building services, BIM, surveying, GIS, construction materials, infrastructure asset management | Structural models, drawings, BIM/GIS, inspection evidence |
| SEA-20 | Manufacturing and fabrication | CNC, additive manufacturing, subtractive processes, welding, casting, forming, machining, metrology, process planning, CAM, quality control, industrial maintenance | Process plans, toolpaths, parts, inspection reports |
| SEA-21 | Chemical, industrial and process systems | Process engineering, plant design, piping, instrumentation, process safety, optimization, batch systems, industrial chemistry, manufacturing systems | PFD/P&ID, process models, operating envelopes |
| SEA-22 | Security, safety and reliability | Threat modeling, secure design, privacy, functional safety, hazard analysis, FMEA/FMECA, fault trees, reliability, resilience, incident analysis | Risk registers, safety cases, controls, audit evidence |
| SEA-23 | Measurement and laboratory science | Metrology, calibration, uncertainty, test methods, sensor characterization, data acquisition, reference standards, laboratory quality systems | Calibrated measurements, uncertainty budgets, test procedures |
| SEA-24 | Design, human factors and product engineering | Industrial design, UX/UI, HMI, ergonomics, accessibility, product architecture, service design, requirements and lifecycle | Prototypes, interaction specs, product requirements |
| SEA-25 | Media, graphics and content production | Photography, imaging, video, audio, acoustics, animation, 2D/3D graphics, rendering, compositing, typography, color science, print, publishing, game development, streaming and encoding | Media assets, production pipelines, masters, delivery packages |
| SEA-26 | Economics, operations and decision sciences | Engineering economics, cost modeling, supply chains, logistics, project controls, scheduling, operations research, lifecycle cost, sustainability assessment | Cost models, schedules, decision records |
| SEA-27 | Agriculture, food and bioresource systems | Agronomy, soil science, irrigation, food chemistry, food processing, packaging, cold chains, agricultural machinery, controlled environments | Production protocols, quality and traceability records |
| SEA-28 | Interdisciplinary and emerging systems | Quantum information, cyber-physical systems, digital twins, synthetic biology, smart cities, edge/IoT, human-machine teaming, computational design | Cross-domain system models and evidence |

## Cross-cutting engineering dimensions

These apply to every family rather than becoming duplicate disciplines:

- Mathematical foundations, dimensional analysis, units and uncertainty.
- Scientific method, experimental design, reproducibility and falsifiability.
- Requirements, architecture, interfaces, lifecycle and configuration management.
- Computation, simulation, optimization and sensitivity analysis.
- Data quality, provenance, licensing, privacy and retention.
- Safety, security, reliability, maintainability and environmental impact.
- Verification, validation, calibration, benchmarking and independent review.
- Cost, energy, resource limits, manufacturability and operational feasibility.

## Mapping policy

Each row must be mapped to existing `taxonomy/domains.yml` and `taxonomy/territories.yml` only after a gap analysis. A row can map to multiple existing domains. Add a new canonical domain only through a reviewed taxonomy change with collision checks, definitions, aliases, territory mapping and migration impact assessment.

## Coverage metrics

Track separately:
- discipline rows inventoried;
- subdisciplines with reviewed concept records;
- claims with primary-source evidence;
- tools with version/license/maintenance metadata;
- engines with validated contracts and implementation evidence;
- laboratories with defined interfaces and safety controls;
- procedures with reproducible test evidence.

Do not compress these into one misleading completeness percentage.
