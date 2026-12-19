# ASEA Engineering Lifecycle

## Lifecycle model
The lifecycle is iterative and evidence-gated. Stages may overlap, repeat or be tailored; stage names do not imply completion.

1. Need and opportunity identification.
2. Mission, stakeholder and context analysis.
3. Requirements definition and validation.
4. Concept exploration and feasibility.
5. Architecture definition and trade studies.
6. Detailed design and element realization.
7. Integration and configuration baseline.
8. Verification against requirements.
9. Validation in intended operational context.
10. Deployment, transition and acceptance.
11. Operation, monitoring and support.
12. Maintenance, change, upgrade and requalification.
13. Retirement, migration, disposal and knowledge retention.

## Stage inputs and outputs
| Stage | Key inputs | Required outputs |
|---|---|---|
| Need/context | Problem, stakeholders, environment | Mission, boundary, use cases, assumptions |
| Requirements | Needs, constraints, standards | Testable requirements and traceability |
| Feasibility | Candidate concepts, resource limits | Feasibility evidence, risks, trade study |
| Architecture | Requirements, context, candidate patterns | Views, allocations, interfaces, ADRs |
| Detailed design | Architecture baseline | Element specifications, drawings, code, BOM |
| Realization | Approved design and resources | Built elements, manufacturing/build records |
| Integration | Element outputs and interface contracts | Integrated configuration and results |
| Verification | Requirements and procedures | Requirement-level verification evidence |
| Validation | Operational scenarios and users | Intended-use evidence and residual limitations |
| Operation | Accepted configuration | Monitoring, incidents, maintenance records |
| Evolution | Change requests and operational evidence | Impact analysis, revised baseline and regression evidence |
| Retirement | Asset and dependency inventory | Decommissioning, migration, disposal and archive evidence |

## Requirements engineering
Each requirement must have a unique ID and source; one unambiguous obligation; rationale and priority; measurable acceptance criterion; verification method; allocation; dependencies and assumptions; status and change history.

Separate stakeholder needs, system requirements, subsystem requirements, interface requirements and verification requirements. Avoid unverifiable words such as fast, robust, user-friendly or low-cost unless operationalized.

## Traceability
Need ↔ Requirement ↔ Architecture Element ↔ Implementation ↔ Test ↔ Evidence

A requirement without an owner, allocation or verification route is an open engineering gap. An implementation without a requirement or approved design rationale is potential scope drift.

## Configuration and integration
Record baseline identity, element versions, dependencies, environment, build inputs, test results and release artifact hashes. Assess each change for safety, security, interface compatibility, data migration, performance, lifecycle cost and regression scope.

Prefer early integration of high-risk interfaces. Define integration sequence, test doubles, hardware/software compatibility, timing, environmental assumptions, rollback and recovery. Integration success does not replace system-level verification or validation.

## TEIR quality loop
Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate.

Every run records exact configuration, procedure, expected result, observed result, evidence location, operator/tool version and disposition. Use only PASS, FAIL, NOT RUN or BLOCKED for test status.
