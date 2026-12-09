# YEKSOO Engineering Enablement — Workflow Specifications
**Document ID:** YEE-WF-0001 · **Status:** PROPOSED

## WF-01 Repository intelligence
`Select revision → Inventory → Classify roots → Resolve ownership → Analyze references/dependencies → Measure coverage → Compare baseline → Produce report → Review`
Controls: read-only Git inspection; explicit include/exclude rules; generated/binary/secret-bearing content exclusion; exact revision/tool version; deterministic report; no auto-delete, rename, ID reassignment or canonical rewrite.
Outputs: repository manifest, coverage matrix, dependency graph, unresolved-reference list, change-impact report and evidence record.

## WF-02 Knowledge ingestion
`Register source → Capture metadata → Quarantine → Extract → Normalize → Classify → Match taxonomy → Check duplicates/conflicts → Check rights → Human review → Stage candidate → Canonical promotion`
Preserve original source and digest; record edition/version and retrieval date; distinguish quotation, paraphrase, interpretation and inference; retain license/redistribution restrictions; no automatic canonical promotion.

## WF-03 Engineering decision
`Define problem → Capture requirements → Retrieve evidence → Generate alternatives → Evaluate constraints/cost/risk → Record decision → Approve → Link implementation and verification`
Use EKTA Decision Lab and UPDS decision records. Do not create a second authoritative decision registry.

## WF-04 Governed execution
`Draft workflow → Validate DAG → Resolve capability manifests → Evaluate policy → Dry-run plan → Approval → Execute in isolated worker → Capture result → Verify → Audit → Close or compensate`
Mainline contains the plan-only Plugin Orchestration foundation merged via PR #70: registry validation, deny-by-default capability checks, DAG validation, deterministic plan preview and read-only API. It does not execute external code. Extend this control plane only after threat model, approval service, durable job ledger, worker isolation and tests are accepted. PR #64 remains an open draft for separate documentation reconciliation.

## WF-05 Project federation
`Discover project → Read manifest → Validate identity/schema → Negotiate versions → Evaluate permissions → Health check → Establish scoped adapter → Monitor → Revoke/retire`
Projects remain independently deployable and recoverable. Federation does not imply shared ownership or redistribution rights.

## WF-06 Release and recovery
`Freeze candidate → Validate schemas/IDs/links → Run tests → Scan dependencies/licenses → Build SBOM → Clean-clone test → Backup → Restore drill → Review release notes → Approve → Publish → Verify rollback`
Release is blocked by unresolved license, security or recovery gates.
