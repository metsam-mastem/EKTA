---
id: EKTA-CON-000062
canonical_name: Software Design Pattern
status: RESEARCHED
revision: 0.1.0
created: 2026-12-15
updated: 2026-12-15
domains: [software-engineering, systems-engineering]
layers: [application-agent, service-data]
knowledge_types: [concept, pattern, method]
aliases: [design pattern, software pattern, GoF pattern]
confidence: medium
sources:
  - id: GOF-DESIGN-PATTERNS
    url: "https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780201633610"
    title: "Design Patterns: Elements of Reusable Object-Oriented Software"
    source_type: book
    accessed: 2026-12-15
    relevance: "Original catalog of 23 object-oriented design patterns."
  - id: REFACTORING-GURU-PATTERNS
    url: "https://refactoring.guru/design-patterns"
    title: "Refactoring.Guru: Design Patterns"
    source_type: technical_reference
    accessed: 2026-12-15
    relevance: "Accessible descriptions and pattern categories."
---
# Software Design Pattern

## Definition
A software design pattern is a named, reusable description of a recurring design problem, its context, forces and a family of solution structures.

## Scope and disambiguation
A pattern is not a code snippet, framework, standard or universally optimal recipe. It describes a design choice that may be adapted to a context. Architectural patterns, design patterns and idioms operate at different levels of scope.

## Purpose
Provide a shared vocabulary and proven design options so teams can reason about recurring structures without rediscovering every solution.

## Role
A pattern communicates the problem context, participating roles, collaborations, consequences and alternatives. It should make trade-offs explicit rather than prescribe blind reuse.

## Architecture and components
A pattern description typically records name, intent, context, problem, forces, structure, participants, interactions, consequences, implementation notes and known alternatives.

## Mechanism
A designer recognizes a recurring force, selects a candidate pattern, adapts it to local constraints and verifies that the resulting design improves the intended quality attributes.

## Lifecycle
Identify problem → evaluate context and forces → compare patterns → adapt → implement → test → document consequences → revise or remove if unsuitable.

## Inputs and outputs
Inputs include requirements, constraints, quality goals and existing architecture. Outputs include a documented design decision, roles/interfaces and implementation consequences.

## Interfaces and dependencies
Patterns interact with language features, concurrency models, persistence and system boundaries. A pattern's implementation varies by language and runtime.

## Relationships
- RELATED_TO: architecture style, refactoring and software principles.
- IMPLEMENTED_BY: language-specific structures and components.
- ALTERNATIVE_TO: other patterns addressing similar forces.

## Patterns and techniques
The classic GoF catalog groups patterns into creational, structural and behavioral families. Other catalogs address enterprise, concurrency, distributed systems and domain modeling.

## Implementations
Examples include Strategy, Adapter, Observer, Factory Method, Decorator and State. Names do not guarantee faithful implementation; document the actual participants and behavior.

## Standards
No universal standard defines the complete software design-pattern catalog. Pattern catalogs are references and may differ in terminology and scope.

## Trade-offs and limitations
Patterns can improve clarity but also add indirection, abstraction and maintenance cost. Overuse creates pattern-shaped complexity. Prefer the simplest design that meets the actual constraints.

## Verification
Check that the pattern solves the stated problem, respects invariants, improves the intended quality attribute and does not introduce unnecessary coupling or performance cost.

## Sources and evidence
The Gang of Four book is the primary historical catalog; Refactoring.Guru is a secondary explanatory index. No copyrighted pattern text or code has been reproduced.
