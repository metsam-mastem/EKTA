# ESNR GitHub Actions Pipeline Contract

## Purpose
Use GitHub Actions as a controlled automation plane for quality checks and approved infrastructure operations. It is not a VPN host or data plane.

## Implemented validation workflow
File: `.github/workflows/esnr-validate.yml`

Triggers:
- pull requests affecting ESNR project files or this workflow;
- pushes to `feature/esnr-v0.1.0` affecting those paths;
- manual `workflow_dispatch`.

Current job:
- read-only repository permission (`contents: read`);
- pinned `actions/checkout` commit SHA with persisted credentials disabled;
- required-file presence checks;
- Ruby YAML parsing and structural checks for `config.example.yaml`;
- private-key pattern rejection in tracked non-document files;
- guard against infrastructure create/apply commands and cloud credential references in the validation workflow.

The workflow contains no cloud credentials, Terraform apply, VM creation, or VPN process. It is a static validation baseline, not a cloud deployment pipeline.

## Planned workflow stages (not implemented)
1. Additional pull-request checks: application tests, dependency/license scan, and supply-chain review.
2. Infrastructure validation: Terraform fmt and validate; no cloud mutation.
3. Manual plan: read-only cloud credentials where possible, publish sanitized plan summary for review.
4. Apply: separate protected GitHub Environment, explicit human approval, short-lived credentials, exact reviewed commit and plan.
5. Post-deployment verification: endpoint reachability, UDP handshake, DNS/IPv4/IPv6 route checks, cost/quota snapshot.
6. Scheduled monitoring: bounded health checks and notifications; no self-modifying deployment loop.

## Required protections
- Apply jobs must be blocked by default until an owner configures a protected Environment with required reviewers.
- No automatic apply on push, pull_request, schedule, or workflow_dispatch without environment approval.
- No paid fallback, autoscaling, or resource resizing.
- No secret values in logs, artifacts, PR comments, or repository files.
- Concurrency group prevents overlapping infrastructure mutations.
- Destructive operations require a separate approval and reviewed plan.
- Workflow permissions use least privilege; pin third-party Actions to reviewed immutable commit SHAs.

## Acceptance checks
- PR validation cannot create or modify cloud resources.
- Plan workflow is read-only and redacts sensitive outputs.
- Apply cannot proceed without protected-environment approval.
- No job starts or maintains a VPN data-plane process.
- Failed endpoint checks mark the endpoint unhealthy but do not silently create paid resources.
- Budget/quota checks fail closed when cost status cannot be established.

## TEIR evidence
- First execution: FAIL — safe YAML parsing rejected a symbol scalar; corrected by explicitly permitting Ruby Symbol during safe parsing.
- Second execution: FAIL — the guard matched its own grep expression; corrected with anchored command matching. The private-key scan was also hardened to use explicit grep expressions and distinguish no-match from scanner errors.
- Third execution: PASS — run 8, job `Validate ESNR contracts`, all six steps completed successfully.
- Verified commit: `2ffd9e33e187e5d95b9429ff695577cfff8f7264`.
- Evidence URL: https://github.com/metsam-mastem/EKTA/actions/runs/48822096769

## Current status
- Validation workflow: IMPLEMENTED and CI-VALIDATED for the checked commit above.
- Terraform validation, cloud plan/apply, endpoint tests, and scheduled monitoring: NOT IMPLEMENTED.
- No cloud credential or provider account has been connected.
- No VPN server has been provisioned; production readiness is NOT ESTABLISHED.
