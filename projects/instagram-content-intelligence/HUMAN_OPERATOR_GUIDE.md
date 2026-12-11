# Human Operator Guide

**System:** EKTA-DAEES  
**Audience:** clients, contractors, implementers, specialists, reviewers and project owners  
**Version:** 0.1.0  
**Status:** GUIDE SPECIFICATION

## 1. Intended users

Use this guide when a person is requesting, quoting, managing, performing, reviewing or accepting a project. It applies to internal teams and external contractors.

## 2. Standard project intake

Before accepting work, establish:

1. Objective and measurable outcome.
2. Deliverables and file formats.
3. Scope, exclusions and assumptions.
4. Source materials, ownership and usage permissions.
5. Target platform, environment and compatibility range.
6. Deadline, milestones and dependencies.
7. Budget, payment milestones and cost ceilings.
8. Required skills, tools, licenses and access.
9. Security, privacy, safety and retention requirements.
10. Acceptance criteria and approver.

Do not estimate a project as fixed-price when critical inputs or dependencies remain unknown. Mark them as assumptions or request clarification.

## 3. Contractor capability profile

A profile should describe demonstrated skills rather than self-assigned titles.

For each skill record:
- skill_id and domain;
- proficiency level (L0-L4);
- years or frequency of practice only as supporting context;
- evidence links (portfolio, repository, test report, certificate or reference);
- tools and versions used;
- delivery examples;
- limitations and work not undertaken;
- last verified date.

Suggested skill domains:
- requirements analysis and estimation;
- project planning and risk control;
- research and source evaluation;
- media formats, codecs and metadata;
- browser automation and web extraction;
- API integration and authentication;
- Python / TypeScript / CLI development;
- testing, debugging and security;
- data governance, copyright and licensing;
- documentation, handover and customer support.

## 4. Work-package execution procedure

For each assigned work package:

1. Read the brief, contract, dependencies and acceptance tests.
2. Confirm that inputs and permissions are sufficient.
3. Identify unknowns, risks and assumptions.
4. Select only approved tools and versions.
5. Produce a stepwise execution plan and estimate.
6. Obtain approval for gated actions.
7. Execute with checkpoints and preserve source materials.
8. Run the required tests and record actual results.
9. Submit artifacts and evidence against each criterion.
10. Record deviations, unresolved issues and handover notes.

Never report PASS for an unexecuted test. Use NOT_RUN or BLOCKED where appropriate.

## 5. Quality checklist

- [ ] Deliverable matches the agreed scope and format.
- [ ] Inputs and source rights are documented.
- [ ] Dependencies and tool versions are recorded.
- [ ] No secrets are included in source files or logs.
- [ ] Tests are run in the stated environment.
- [ ] Outputs are readable, complete and reproducible.
- [ ] Evidence is linked to each acceptance criterion.
- [ ] Limitations and deviations are disclosed.
- [ ] Handover instructions are complete.
- [ ] Client acceptance is recorded by an authorized person.

## 6. Sample portfolio entry

Use this template; do not fabricate results.

### Project: Authorized media archive

- Problem: collect a defined set of media files supplied by the client or available through an authorized source.
- Role: [role]
- Scope: [platforms, URL count, content types, date range]
- Method: [official API / user export / direct public URL / user-provided files]
- Tools and versions: [exact versions]
- Rights basis: [documented basis]
- Deliverables: [archive, manifest, report, scripts]
- Verification: [tests and evidence references]
- Outcome: [measured result]
- Limitations: [known gaps]
- Client approval: [reference or NOT_RECORDED]

## 7. Commercial and operational controls

Track:
- estimated versus actual hours;
- direct costs and tool/API fees;
- license and hosting costs;
- rework and defect rate;
- delivery lead time;
- gross margin where commercially relevant.

Do not include personal data or confidential client artifacts in a public portfolio without written permission.
