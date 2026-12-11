# REA Assessment Protocol

## 1. Assessment unit

Assess one bounded subject at a time: one source, one claim, one dataset release, one calculation, one design revision, one procedure, or one implementation revision. Do not assign a single quality label to an entire domain or repository.

## 2. Required sequence

1. **Define use:** record the intended decision/use, users, environment, operating envelope and consequence of error.
2. **Identify subject:** use an existing canonical EKTA identifier and pin its exact revision.
3. **Establish authority:** classify the source or evidence by its role for this claim; inspect issuer, mandate, publication state and conflicts.
4. **Inspect integrity:** record canonical location, version/edition, access date, immutable revision/checksum where available, and asset-level license status.
5. **Decompose claims:** split compound statements; map each material proposition to precise source locators and evidence.
6. **Assess data:** select applicable quality dimensions; define measurable metrics and thresholds before interpreting results.
7. **Assess method:** inspect assumptions, controls, sampling, instrumentation, calibration, uncertainty and analysis.
8. **Assess engineering:** trace requirements to analysis, design outputs, tests, validation and safety constraints appropriate to the consequence.
9. **Corroborate:** search for independent sources or reproductions; identify shared upstream evidence so repeated citations are not mistaken for independent support.
10. **Resolve conflicts:** record contradictory results, compare scope and conditions, and preserve unresolved disagreements.
11. **Set status:** apply mandatory gates; use NOT_RUN or BLOCKED where evidence is absent.
12. **Schedule review:** set a review date based on source volatility, risk and rate of change.

## 3. Metric design

Every quantitative quality result must define:
- the measured property and intended interpretation;
- population and sampling method;
- numerator and denominator, where a ratio is used;
- unit, threshold and acceptance rule;
- collection method, tool/version and observation time;
- exclusions, missingness and known measurement error.

Do not label schema conformance, parse success, link reachability or metadata completeness as factual accuracy. Each is a distinct check.

## 4. Engineering verification selection

Choose verification methods based on failure modes and physical/software domain. Examples:
- Software: unit, property, integration, security, performance and end-to-end tests against explicit requirements.
- Electronics: schematic review, component ratings, derating, tolerance analysis, electrical measurement, thermal tests and protection/fault tests.
- Mechanical: load cases, material properties, tolerance stack-up, fatigue, factor of safety, inspection and physical proof tests where required.
- Control/robotics: stability and controllability analysis, sensor/actuator limits, simulation validity, fault injection and controlled field tests.
- Data/AI: dataset lineage, leakage checks, representativeness, bias, calibration, robustness, drift and task-specific validation.
- Scientific computation: dimensional analysis, conservation/invariant checks, numerical convergence, sensitivity analysis and independent calculations.

These are method families, not universal checklists. Domain experts must select applicable methods and acceptance criteria.

## 5. Risk-based rigor

Set review depth from consequence, exposure and reversibility:
- Low consequence / reversible: documented desk review and basic reproducibility may suffice.
- Moderate consequence: primary-source review, independent calculation or test, and peer review.
- High consequence / safety-critical / regulated: competent independent review, formal hazard analysis, calibrated measurements, controlled verification and intended-use validation; legal/regulatory requirements take precedence.

No numeric aggregate score overrides a mandatory gate.

## 6. Interpretation rules

- 0 means unknown, not false.
- NOT_ASSESSED is not a zero and is not a pass.
- A high score is not a probability of truth.
- A source may be authoritative for its own specification but not for comparative claims about competitors.
- A result is valid only for the tested revision, environment, sample and operating conditions.
- A current citation does not imply a current implementation.
- Independent corroboration requires independent evidence lineage, not merely multiple URLs.
- A reviewer must disclose relevant competence boundaries and conflicts of interest.

## 7. Minimum publication record

Before publishing an assurance result, ensure:
- schema-valid assessment record;
- canonical subject/source/claim/evidence IDs;
- exact source locators and revisions;
- applicable metrics and gates;
- uncertainty, conflicts and limitations;
- reviewer and date;
- status consistent with the evidence;
- review interval and supersession link when applicable.

## 8. Non-conformance handling

When an assessment fails:
1. create a traceable finding with severity, affected IDs and evidence;
2. distinguish source defect, data defect, method defect, engineering defect and documentation defect;
3. assign a corrective action and owner;
4. preserve the failed result;
5. rerun only after the correction is recorded;
6. publish the new result without erasing the prior state.

A corrected document does not retroactively convert earlier failed evidence into a pass.
