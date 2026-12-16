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

## EKTA Forge — task planning runtime

Forge is the evidence-aware, read-only workstream planner. It complements PMCS and UPDS; it does not replace project records or human approval.

- [Persian operating book](EKTA_FORGE_OPERATING_BOOK_FA.md)
- [Forge runtime quickstart](../../tools/forge/README.md)
- [Task registry](../../config/project_control/forge-workstreams.json)

Run from the repository root: `python tools/forge/forge.py validate`, `python tools/forge/forge.py plan --limit 5`, and `python tools/forge/forge.py status`. Version 1 does not execute commands or mutate the registry.
