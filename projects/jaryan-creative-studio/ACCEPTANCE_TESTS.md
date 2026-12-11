# JARYAN Creative Studio — Acceptance and Verification Plan

**Revision:** 0.1.0  
**Status:** test specification; execution evidence pending

Use EKTA status values and TEIR: Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate. Report PASS, FAIL, NOT RUN or BLOCKED only.

| ID | Test | Expected result | Current status |
|---|---|---|---|
| CS-001 | Validate project manifest schema | valid project accepted; unknown/missing fields rejected | NOT RUN |
| CS-002 | Validate model descriptor | invalid license/availability/capability values rejected | NOT RUN |
| CS-003 | Load model registry | deterministic ordering and duplicate ID rejection | NOT RUN |
| CS-004 | Unknown model version | no implicit execution or download | NOT RUN |
| CS-005 | Agent self-grant attempt | denied; profile cannot grant capability | NOT RUN |
| CS-006 | Workflow cycle/missing dependency | planner blocks invalid DAG | NOT RUN |
| CS-007 | Missing human approval | EDIT/BUILD/PUBLISH job remains blocked | NOT RUN |
| CS-008 | Source asset immutability | edits create new asset; source hash unchanged | NOT RUN |
| CS-009 | Path traversal/symlink escape | rejected before filesystem write | NOT RUN |
| CS-010 | Output integrity | SHA-256, MIME and media probe match manifest | NOT RUN |
| CS-011 | Storage quota exceeded | job fails safely; no partial promotion | NOT RUN |
| CS-012 | Provider unavailable | bounded retry/fallback; no unapproved egress | NOT RUN |
| CS-013 | Cost ceiling exceeded | remote task blocked before submission | NOT RUN |
| CS-014 | Cancellation | worker stops; state and partial artifacts recorded | NOT RUN |
| CS-015 | Export reproducibility | same inputs/profile produce deterministic manifest | NOT RUN |
| CS-016 | Rights unknown | publishing denied | NOT RUN |
| CS-017 | Multi-shot continuity review | character/style/scene criteria recorded per shot | NOT RUN |
| CS-018 | Persian/English captions | encoding, timing and RTL/LTR checks pass | NOT RUN |
| CS-019 | Crash recovery | interrupted job resumes or fails closed without duplicate charge | NOT RUN |
| CS-020 | No side effects on setup | no installation, purchase, payment or publication occurs | NOT RUN |

## Required test layers

- Unit: schemas, registry parsing, IDs, policy evaluation, state machine and cost estimator.
- Integration: mock ComfyUI/provider/FFmpeg adapters; no live provider call required.
- Security: traversal, symlink, untrusted manifest, prompt injection, secret redaction, sandbox and capability denial.
- Media QA: ffprobe metadata, frame count, codec, dimensions, audio channels, duration and checksum.
- E2E: project → storyboard → generation plan → approval → mock execution → QA → export manifest.
- Hardware: GPU/VRAM, mobile controller and remote worker smoke tests; run only on explicitly selected hardware.

## Evidence format

Each result must record test ID, exact command, commit SHA, environment, fixture hashes, start/end timestamps, exit code, logs/artifact references, reviewer and deviations. Documentation review is not a substitute for runtime tests.


| CS-028 | Loopback API create/read/update | schema-validated create/read and revision-checked update | IMPLEMENTED — exact-head CI pending |
| CS-029 | API origin enforcement | cross-origin and non-loopback requests rejected | IMPLEMENTED — exact-head CI pending |
| CS-030 | API error mapping | missing/conflict/invalid requests map to 404/409/422 | IMPLEMENTED — exact-head CI pending |
