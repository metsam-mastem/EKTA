---
id: EKTA-CON-000063
canonical_name: SOLID Object-Oriented Design Principles
status: RESEARCHED
revision: 0.1.0
created: 2026-12-15
updated: 2026-12-15
domains: [software-engineering]
layers: [application-agent]
knowledge_types: [principle, method, technique]
aliases: [SOLID, SRP OCP LSP ISP DIP]
confidence: medium
sources:
  - id: SOLID-ROBERT-MARTIN
    url: "https://www.bmc.com/resources/topics/solid-design-principles.html"
    title: "SOLID Design Principles"
    source_type: engineering_reference
    accessed: 2026-12-15
    relevance: "Summary of the five principles attributed to Robert C. Martin."
  - id: SOLID-UNIVERSITY
    url: "https://www.cs.toronto.edu/~wei/assets/pdf/CSC207.pdf"
    title: "University of Toronto CSC207 course material"
    source_type: educational_reference
    accessed: 2026-12-15
    relevance: "Concise formulations of SRP, OCP, LSP, ISP and DIP."
---
# SOLID Object-Oriented Design Principles

## Definition
SOLID is a mnemonic for five object-oriented design principles intended to help manage dependencies, responsibilities and change: Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation and Dependency Inversion.

## Scope and disambiguation
SOLID is a design heuristic set, not a formal standard, proof of quality or requirement to use inheritance and interfaces everywhere. The principles must be interpreted in the context of language, architecture and change patterns.

## Purpose
Reduce avoidable coupling and make software components easier to understand, test and evolve.

## Role
The principles guide responsibility boundaries, extension points, substitutability, interface size and dependency direction.

## Architecture and components
- Single Responsibility Principle (SRP): a module should have one coherent reason to change.
- Open/Closed Principle (OCP): software entities should support extension without repeated modification of stable core behavior.
- Liskov Substitution Principle (LSP): subtypes must preserve behavioral expectations of their abstractions.
- Interface Segregation Principle (ISP): clients should not depend on methods they do not use.
- Dependency Inversion Principle (DIP): high-level and low-level policy should depend on abstractions, with details depending on those abstractions.

## Mechanism
A designer identifies change boundaries and contracts, then structures components so responsibilities are cohesive and dependencies point toward stable abstractions. Tests verify behavioral substitutability and contract compliance.

## Lifecycle
Identify change drivers → define responsibilities and contracts → design dependency direction → implement → test substitution and extension → refactor when change reveals poor boundaries.

## Inputs and outputs
Inputs include change scenarios, domain responsibilities, dependency graphs and quality requirements. Outputs include cohesive modules, smaller interfaces and explicit abstraction boundaries.

## Interfaces and dependencies
SOLID applies most directly to object-oriented and modular designs but can inform other paradigms. It does not dictate one programming language or framework.

## Relationships
- RELATED_TO: design patterns, dependency injection, modularity and clean architecture.
- SUPPORTS: testability and maintainability.
- TRADE_OFF_WITH: abstraction cost and implementation complexity.

## Patterns and techniques
Use composition where it improves clarity, prefer explicit contracts, test invariants and avoid speculative abstraction. A principle should be applied to a demonstrated source of change or coupling.

## Implementations
SOLID can be applied in C++, C#, Java, Python and other languages with different language idioms. It is not a runtime library.

## Standards
No formal ISO/IEC or language standard defines SOLID as a conformance requirement.

## Trade-offs and limitations
Rigid application can create excessive interfaces, layers and indirection. The principles are heuristics, not laws; local simplicity and measured change cost remain important.

## Verification
Use contract tests, substitution tests, dependency analysis, change-impact review and maintainability evidence. Do not claim a codebase is SOLID-compliant based only on class names or interface count.

## Sources and evidence
The cited educational and industry summaries are secondary explanations. The five principles are treated as design heuristics and are not represented as a formal standard.
