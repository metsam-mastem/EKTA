# PMCS — Project Management and Control System

PMCS provides deterministic, read-only project-record validation and non-compensatory acceptance-gate evaluation inside EKTA.

- Project record ownership: UPDS
- Workstream coordination: orchestration
- Approval and control: YEKSOO / authorized human
- No automatic issue, pull request, baseline or release mutation.

Run:
- `python tools/validate_pmcs.py`
- `python -m unittest tests.test_pmcs_validation -v`

See [Control and Evaluation Protocol](CONTROL_AND_EVALUATION_PROTOCOL.md).
