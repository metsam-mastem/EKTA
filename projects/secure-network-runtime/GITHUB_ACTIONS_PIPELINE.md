# ESNR GitHub Actions Pipeline Contract

## Purpose
Use GitHub Actions as a controlled automation plane for quality checks and approved infrastructure operations. It is not a VPN host or data plane.

## Workflow stages
1. Pull request: formatting, static checks, unit tests, dependency/license scan, secret scan.
2. Infrastructure validation: Terraform fmt and validate; no cloud mutation.
3. Manual plan: workflow_dispatch, read-only cloud credentials where possible, publish sanitized plan summary for review.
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
- PR workflow cannot create or modify cloud resources.
- Plan workflow is read-only and redacts sensitive outputs.
- Apply cannot proceed without protected-environment approval.
- No job starts or maintains a VPN data-plane process.
- Failed endpoint checks mark the endpoint unhealthy but do not silently create paid resources.
- Budget/quota checks fail closed when cost status cannot be established.

## Current status
This document specifies the pipeline. No workflow or cloud credential has been activated by this change.
