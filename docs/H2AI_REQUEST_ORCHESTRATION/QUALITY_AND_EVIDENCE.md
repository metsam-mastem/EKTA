# H2AI Request Orchestration — Quality and Evidence

**Document ID:** EKTA-H2AI-QA-0001  
**Version:** 0.1.0

## 1. Evidence states

Use only:
- PASS: the exact acceptance criterion was tested on the exact artifact/revision and evidence confirms success.
- FAIL: the test or operation ran and did not meet the criterion.
- NOT RUN: no execution evidence exists.
- BLOCKED: execution could not proceed because a named dependency, permission or environment requirement is missing.

Design status and implementation status are separate. A proposal can be complete as a proposal while implementation remains NOT RUN.

## 2. TEIR quality cycle

TEST → EVALUATE → IDENTIFY DEVIATION → CORRECT → RETEST → RE-EVALUATE

Each cycle records:
- criterion ID;
- test or inspection method;
- exact target revision;
- expected result;
- observed result;
- evidence reference;
- deviation;
- correction;
- retest result.

## 3. Requirement traceability

Every material requirement should map to:
1. request ID;
2. destination and deliverable;
3. design decision or implementation task;
4. source file or artifact;
5. acceptance criterion;
6. test or inspection evidence;
7. delivery reference.

A requirement without a verification method is incomplete for executable work.

## 4. Artifact verification

Depending on artifact type, verify:
- file existence and expected path;
- format and parser validity;
- schema validity;
- package contents and path safety;
- checksum and provenance;
- executable behavior;
- platform compatibility;
- installation or import behavior;
- rendering and usability;
- licensing and redistribution constraints;
- rollback or recovery path.

A generated ZIP is not proof that an application installs. A successful build is not proof of runtime behavior. A passing unit test is not proof of production readiness.

## 5. Research evidence

Separate:
- primary source or official documentation;
- standards and specifications;
- peer-reviewed research;
- reproducible tests;
- independent reports;
- community experience;
- inference and recommendation.

Record URL or file reference, version/date, access date where relevant, and the exact claim supported. Do not present an unverified claim as a fact.

## 6. Responsibility analysis

The previous conversation used approximate responsibility splits of 40/60 and 35/50/15. These values were not calculated from a complete event dataset and differ between the two reports. They are therefore historical hypotheses only, not baseline metrics.

Future responsibility attribution must be event-based:
- user-side ambiguity or scope change;
- assistant-side inference, execution or reporting error;
- tool/provider/environment limitation;
- shared or indeterminate cause.

For each incident, record evidence, causal contribution and confidence. Do not assign blame or precise percentages where the evidence does not support them. Do not infer psychological or medical diagnoses from communication patterns.

## 7. Completion contract

A delivery is complete only when:
- requested deliverables are present;
- required acceptance criteria have been tested;
- failed and unrun tests are disclosed;
- artifact links resolve to the exact created files or repository paths;
- changes are traceable;
- scope deviations are documented;
- remaining blockers are explicit.

## 8. Review checklist

- Intent preserved?
- Context source and freshness recorded?
- Destination matches the user's request?
- Scope and exclusions explicit?
- Tools actually available?
- Permissions and approvals valid?
- Dependencies ordered correctly?
- Outputs exist and are readable?
- Tests run on the exact revision?
- Hashes and provenance recorded where relevant?
- No unintended deletion, overwrite or secret exposure?
- User can access and use the delivered result?
