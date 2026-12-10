# YEKSOO Engineering Enablement — Operations and Recovery
**Document ID:** YEE-OPS-0001 · **Status:** PROPOSED RUNBOOK

## Local validation
```bash
python -m pip install -e ".[dev]"
python tools/validate_enablement.py
python tools/engineering_enablement_inventory.py --format markdown
python -m unittest discover -s tests -p 'test_enablement_registry.py' -v
python -m unittest discover -s tests -p 'test_repository_inventory.py' -v
python -m unittest discover -s tests -v
```
The validators do not install dependencies; use the repository's existing environment and dependency policy.

## Read-only rules
Run reports against a named Git revision. The repository inventory reads committed Git tree metadata only. Keep generated outputs outside canonical source paths unless reviewed policy permits otherwise. Record command, tool version, environment, revision and exit code. Never mutate source documents or registries from report generation. Redact credentials and personal data.

## Failure handling
| Failure | Response |
|---|---|
| Invalid registry/schema | Stop; report JSON Pointer and validation message |
| Missing canonical path | Reject registry; reconcile with canonical owner |
| Evidence revision mismatch | Reject maturity promotion |
| Unknown capability/permission | Deny action |
| Adapter timeout | Record timeout and preserve partial evidence |
| Worker failure | Isolate worker; preserve logs; do not retry unsafe operations automatically |
| Index corruption | Rebuild from canonical Git sources |
| Restore failure | Stop release; preserve source backup and investigate |
| License ambiguity | Block redistribution and commercial release |

## Backup and recovery
Git history is canonical. Derived indexes and generated reports must be rebuildable. A backup/restore drill targets a separate clean environment and records source revision, backup digest, restore command, verification result and elapsed time. RPO/RTO targets are NOT SET; measure a baseline first.

## Incident record
Record incident ID, detection time, affected revision/project, impact, containment, evidence, recovery, root cause, corrective action, owner and closure review.

## Limitations
This package does not implement a job queue, remote worker, sandbox, backup scheduler, monitoring service or incident-management system. The registry validator and repository inventory are read-only local utilities; repository inventory does not parse content or infer dependencies.
