# GSA — Reference Model: Resilient Public Infrastructure Service

**Status:** PROPOSED | **Type:** illustrative, non-operational

## System of interest
A hypothetical municipal water service demonstrates traceability across law, institutions, public service, infrastructure and engineering. It is not a real facility map.

## Stakeholders
Residents; municipal authority and elected oversight; utility operator; public-health/environmental regulators; electricity/communications providers; laboratories and maintenance suppliers; emergency-management and audit bodies.

## Capability map
| Capability | Outcome | Example evidence |
|---|---|---|
| Safe water provision | Quality meets applicable rules | Accredited laboratory and regulator evidence |
| Service continuity | Essential service remains available | Availability/outage records |
| Asset stewardship | Equipment remains fit for service | Inspection, maintenance and calibration records |
| Public transparency | Users receive accurate information | Notices and complaint closure |
| Environmental compliance | Obligations are met | Monitoring and permit evidence |
| Emergency recovery | Service restored safely | Exercised continuity and recovery evidence |

## Engineering decomposition
Physical: treatment, storage, pumping and distribution asset classes. Electrical: supply interfaces, power quality, protection and backup-power engineering. Instrumentation: process measurement, calibration and sensor lifecycle. Embedded/control: industrial control components and safe change management. Communications: secure, resilient telemetry at an abstract level. Software/data: asset, maintenance, laboratory, billing and public-notification systems. Organization: operator roles, regulator duties, emergency coordination and audit. Governance: mandates, budgets, procurement, reporting and accountability.

This model intentionally omits site layouts, network topology, control logic, security configurations, vulnerabilities and operational parameters.

## Illustrative traceability
| ID | Layer | Statement | Verification |
|---|---|---|---|
| GSA-EX-001 | Public outcome | Provide safe water under applicable rules | Regulator/laboratory evidence |
| GSA-EX-002 | Service | Maintain approved service continuity | Service-level measurement |
| GSA-EX-003 | Asset | Assets have maintenance ownership | Asset register/work-order audit |
| GSA-EX-004 | Data | Measurements preserve time, unit, calibration and provenance | Data-quality/audit tests |
| GSA-EX-005 | Assurance | Changes are reviewed and verified before adoption | Change records/test evidence |

These are examples, not jurisdiction-specific legal requirements or numeric specifications.

## Non-sensitive disruption exercise
A regional power interruption affects a public utility. Evaluate public communication and authority, service prioritization under approved policy, staff/supplier coordination, safe continuity arrangements, data integrity, restoration validation, public-health/environmental reporting and lessons learned. Do not model how to cause disruption or expose facility-specific weaknesses.
