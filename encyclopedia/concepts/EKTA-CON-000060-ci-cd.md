---
id: EKTA-CON-000060
canonical_name: Continuous Integration and Continuous Delivery or Deployment
status: RESEARCHED
revision: 0.1.0
created: 2026-12-15
updated: 2026-12-15
domains: [devops-sre, software-engineering, testing-verification-validation-quality]
layers: [workflow-orchestration, platform-runtime]
knowledge_types: [concept, process, workflow, technique]
aliases: [CI/CD, continuous integration, continuous delivery, continuous deployment]
confidence: medium
sources:
  - id: GITHUB-CI
    url: "https://docs.github.com/en/actions/get-started/continuous-integration"
    title: "GitHub Docs: Continuous Integration"
    source_type: technical_documentation
    accessed: 2026-12-15
    relevance: "Automated build, test and feedback workflows on repository changes."
  - id: DORA-CAPABILITIES
    url: "https://dora.dev/capabilities/"
    title: "DORA Capabilities"
    source_type: research_framework
    accessed: 2026-12-15
    relevance: "Broader software delivery capabilities and performance context."
---
# Continuous Integration and Continuous Delivery or Deployment

## Definition
Continuous integration (CI) is the practice of frequently integrating small changes into a shared codebase and validating them automatically. Continuous delivery keeps changes in a releasable state through automated build, test and packaging stages. Continuous deployment automatically releases qualifying changes to production.

## Scope and disambiguation
Continuous delivery does not require automatic production deployment; continuous deployment does. A green CI workflow validates only the checks it actually runs on the exact commit. It does not prove production readiness, security or user acceptance by itself.

## Purpose
Shorten feedback loops, reduce integration risk and make release processes repeatable and observable.

## Role
A delivery pipeline automates checks and evidence collection from source change through build, test, artifact creation and optionally release.

## Architecture and components
Common stages include source control, dependency resolution, static checks, unit/integration tests, security and license scans, build/package, artifact signing, staging, deployment gates, monitoring and rollback.

## Mechanism
A repository event or scheduled trigger starts a workflow. Runners execute declared steps, collect logs and statuses, publish artifacts and report a result tied to a revision.

## Lifecycle
Commit → integrate → build → test → review → package → stage → release/deploy → observe → recover. Manual approvals and deployment gates may remain intentional.

## Inputs and outputs
Inputs include source revisions, dependency locks, secrets supplied through secure contexts, build configuration and test data. Outputs include test results, logs, packages, attestations and deployment records.

## Interfaces and dependencies
Depends on source control, runner infrastructure, package registries, credentials management and deployment environments.

## Relationships
- USES: automated tests, code review and build tooling.
- PRODUCES: revision-bound evidence and release artifacts.
- DEPENDS_ON: reproducible dependencies and trusted runners.
- RELATED_TO: DevOps, SRE and release engineering.

## Patterns and techniques
Fast feedback, pipeline as code, immutable artifacts, test pyramids, cache discipline, provenance attestations, progressive delivery and automated rollback are common techniques.

## Implementations
GitHub Actions, GitLab CI, Jenkins and other systems implement pipeline orchestration. Their security and reproducibility depend on configuration.

## Standards
Supply-chain frameworks and artifact-attestation standards may complement CI/CD; no single CI/CD workflow guarantees conformance or safety.

## Trade-offs and limitations
Automation improves repeatability but can amplify a faulty test, compromised dependency or unsafe deployment. Flaky tests, unpinned dependencies and mutable artifacts weaken confidence.

## Verification
Test clean-run reproducibility, exact-SHA status, dependency integrity, secret exposure, least-privilege runner permissions, artifact provenance, deployment gates and rollback behavior.

## Sources and evidence
GitHub documentation describes CI workflows; DORA provides a broader capability framework. This concept does not equate pipeline success with product verification.
