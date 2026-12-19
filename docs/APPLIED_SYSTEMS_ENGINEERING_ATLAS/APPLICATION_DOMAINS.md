# ASEA Application Domains and System Composition

## Purpose
This catalogue organizes application families and recurring system concerns. It is a navigation and composition guide, not a claim that one architecture or design is valid across all industries.

## Application families
| Family | Typical system elements | Critical engineering concerns | EKTA specialist links |
|---|---|---|---|
| Energy and power | Sources, conversion, storage, protection, loads, monitoring | Efficiency, thermal limits, protection, grid/interface constraints | HES, PESA, CESA |
| Electronics and embedded | Sensors, MCU/SoC, PCB, firmware, enclosure, power | Signal integrity, timing, power, EMC, lifecycle | HES, EID, PESA |
| Computing and digital services | Compute, storage, network, runtime, applications, identity | Performance, availability, security, data integrity | AI Systems Atlas, Runtime Modes, EKTA Studio |
| AI-enabled systems | Model, inference runtime, data, tools, human control, evaluation | Reliability, privacy, model drift, authorization, fallback | AI Systems Atlas, Knowledge Intelligence |
| IoT and edge systems | Sensor/actuator nodes, gateway, local processing, cloud connector | Connectivity loss, device identity, energy, OTA updates, safety | HES, Systems Graph/Vector/Signal |
| Robotics and automation | Mechanics, drives, sensors, controller, safety system, operator interface | Motion safety, latency, calibration, fault handling | HES, CESA, Robotics Manufacturing Factory |
| Manufacturing and production | Design, machines, material flow, quality control, logistics | Process capability, traceability, yield, maintenance | HES, PAPERFORGE, RIMF |
| Repair and circular systems | Intake, identification, diagnosis, parts recovery, testing, resale | Provenance, test coverage, safety, parts quality, waste handling | EID, HES, Universal Materials candidate |
| Built environment and infrastructure | Structures, utilities, control, communications, operators | Safety, maintainability, environmental conditions, resilience | Relevant EKTA domains by project |
| Mobility and transport | Vehicle/platform, energy, sensing, control, communications, service | Functional safety, reliability, cybersecurity, environmental qualification | HES, CESA |
| Health and laboratory systems | Instruments, sample/data workflow, users, facilities, software | Accuracy, calibration, traceability, privacy, regulation | Domain-specific research required |
| Commercial and service systems | Customer interface, operations, data, workforce, suppliers, finance | Unit economics, service levels, privacy, continuity | EKTA product/commercialization workstreams |

## Reference composition patterns

### Local-first intelligent workstation
Local compute and storage; model/runtime adapter; tool and permission broker; knowledge store and retrieval; user interface and approval controls; audit log, backup and recovery; optional remote model or synchronization adapter.
Key tests: offline behavior, data isolation, permission boundaries, provider fallback, resource consumption and reproducible restore.

### Recovered hardware node
Intake and asset identity; visual and marking evidence; component/module identification; electrical safety screening; controlled functional tests; firmware/software provisioning; network identity and isolation; monitoring, maintenance and end-of-life process.
Do not power unknown boards or connect recovered devices to production networks without appropriate inspection and controlled test procedures.

### Smart workbench
Work surface, fixtures and ESD controls; measurement instruments and tool inventory; device-under-test interface; capture and evidence storage; local knowledge and work instructions; operator controls and safety interlocks; optional automation and AI assistance.
Key tests: calibration status, measurement uncertainty, electrical isolation, repeatability and operator workflow.

### Edge sensing and automation node
Sensor and signal conditioning; embedded controller and runtime; local control loop and safe state; data logging and time synchronization; gateway/network interface; remote management with least privilege; update, rollback and recovery mechanism.
Key tests: sensor calibration, latency/jitter, communication loss, power interruption, fault injection and secure update.

### Modular low-volume manufacturing cell
Product definition and revision; process plan and work instructions; machine/tool interfaces; material and inventory control; quality inspection and traceability; production scheduling and maintenance; cost and yield analytics.
Key tests: process capability, repeatability, quality escape rate, changeover time and unit economics.

## Composition procedure
Start from an operational need; select boundary and context; identify capabilities; reuse existing EKTA specialist knowledge by reference; define interface contracts and trust boundaries; identify critical risks; build the smallest representative vertical slice; verify interfaces and core behavior; validate with real users/environment; evaluate operating cost and commercial viability.

## Commercial viability
Estimate target customer and costly problem; measurable value and competing alternatives; bill of materials and manufacturing/service cost; setup, support, warranty and replacement cost; pricing, gross margin and cash conversion cycle; regulatory, liability and certification costs; distribution, acquisition and retention; serviceability, supply continuity and end-of-life obligations. Use customer evidence and paid pilots before claiming market validation.
