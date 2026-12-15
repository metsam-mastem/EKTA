---
id: EKTA-CON-000061
canonical_name: Test-Driven Development
status: RESEARCHED
revision: 0.1.0
created: 2026-12-15
updated: 2026-12-15
domains: [software-engineering, testing-verification-validation-quality, product-project-engineering]
layers: [application-agent, workflow-orchestration]
knowledge_types: [method, technique, process]
aliases: [TDD, test-first development, red-green-refactor]
confidence: medium
sources:
  - id: FOWLER-TDD
    url: "https://martinfowler.com/bliki/TestDrivenDevelopment.html"
    title: "Martin Fowler: Test-Driven Development"
    source_type: engineering_method_reference
    accessed: 2026-12-15
    relevance: "Test-first cycle and design feedback."
  - id: GDS-TDD
    url: "https://gds-way.digital.cabinet-office.gov.uk/standards/test-driven-development.html"
    title: "Government Digital Service: Test-driven development"
    source_type: engineering_method_reference
    accessed: 2026-12-15
    relevance: "Behavior-focused red-green-refactor practice."
---
# Test-Driven Development

## Definition
Test-driven development (TDD) is an iterative software development method in which a developer writes an executable test for a small desired behavior, implements the minimum change to pass it, then refactors while preserving behavior.

## Scope and disambiguation
TDD is not simply writing many tests after implementation, nor does it mean every requirement can be reduced to a unit test. It is a development feedback method; it does not replace system testing, usability evaluation, security review or domain validation.

## Purpose
Use executable examples to clarify behavior, expose ambiguity early and provide a safety net for incremental design changes.

## Role
Tests act as a precise, repeatable feedback mechanism while implementation evolves. The developer chooses behavior slices and refines the design as evidence accumulates.

## Architecture and components
The method typically includes a behavior list, focused test, failing baseline, minimal implementation, refactoring step and regression suite.

## Mechanism
Red: add one test that fails for the intended reason. Green: implement the smallest behavior that passes. Refactor: improve structure while keeping tests green. Repeat with the next behavior and update the test list.

## Lifecycle
Clarify behavior → choose test case → observe expected failure → implement → pass → refactor → run regression suite → repeat.

## Inputs and outputs
Inputs include acceptance examples, edge cases and constraints. Outputs include executable tests, implementation increments, design feedback and a traceable regression suite.

## Interfaces and dependencies
Depends on a test framework, deterministic fixtures, controllable dependencies and fast feedback. External systems require fakes, contract tests or dedicated integration environments.

## Relationships
- USES: unit tests, property-based tests and integration tests.
- SUPPORTS: incremental refactoring and behavior specification.
- RELATED_TO: behavior-driven development and acceptance-test-driven development.

## Patterns and techniques
Test one behavior at a time, assert observable outcomes, isolate side effects, use representative boundary cases and refactor only with a passing safety net.

## Implementations
TDD can be used with any language or test framework; it is a practice, not a framework.

## Standards
No universal standard mandates TDD. Team conventions should define test scope, naming, determinism and evidence expectations.

## Trade-offs and limitations
TDD can improve feedback and design clarity but requires skill in choosing useful tests. Over-mocking, brittle tests and low-value coverage can distort design. Passing tests prove only the tested properties.

## Verification
Review whether tests fail before implementation, pass for the intended reason, cover edge cases and remain stable. Measure escaped defects and maintenance outcomes rather than treating test count as quality.

## Sources and evidence
Fowler and the UK Government Digital Service describe the red-green-refactor loop. This record distinguishes TDD from broader verification and validation.
