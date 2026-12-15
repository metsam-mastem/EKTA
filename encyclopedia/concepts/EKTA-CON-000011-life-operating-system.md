---
id: EKTA-CON-000011
canonical_name: Life Operating System
status: PROPOSED
revision: 0.1.0
created: 2026-12-15
updated: 2026-12-15
domains: [systems-engineering, workflow-process-engineering, human-factors-ux, safety-reliability, product-project-engineering]
layers: [mission-requirements, human-experience, application-agent, workflow-orchestration, service-data, platform-runtime]
knowledge_types: [concept, architecture, method, process, metric, playbook]
aliases: [Life OS, Personal Operating System, سامانه‌عامل زندگی, سیستم‌عامل زندگی]
confidence: medium
sources:
  - id: WHO-LIFE-COURSE-2025
    url: https://www.who.int/publications/i/item/9789240112575
    title: Framework to implement a life course approach in practice
    source_type: normative_public_health_framework
    accessed: 2026-12-15
    relevance: Evidence-informed lifecycle and person-centred health trajectory model; does not define Life OS.
  - id: WHO-HEALTH-DETERMINANTS
    url: https://www.who.int/news-room/questions-and-answers/item/determinants-of-health
    title: Determinants of health
    source_type: public_health_reference
    accessed: 2026-12-15
    relevance: Social, economic, physical and individual determinants; contextual limitations on individual agency.
---
# Life Operating System

## Definition
A Life Operating System (Life OS) is a proposed human-centred reference architecture for coordinating a person's chosen goals, values, commitments, resources, routines, learning, relationships, and feedback processes across changing life contexts and life stages.

The term has no single authoritative scientific or industrial standard. It is an architectural metaphor and design pattern, not a literal operating system, medical intervention, psychological diagnosis, or universal prescription.

## Scope and disambiguation
Life OS concerns the coordination layer between personal intentions and real-world action. It may use software, paper, routines, services, and human support. It is not equivalent to biological life or a nervous system; a productivity application; a clinical care plan; a religious doctrine; or a definition of Hayat Tayyibah.

## Purpose
Reduce avoidable coordination friction while protecting autonomy, health, relationships, dignity, privacy, and recovery capacity.

## Role
Life OS connects long-horizon direction with short-horizon decisions and actions. It must remain subordinate to human judgement and context.

## Architecture and components
- Purpose and values registry
- Life-context and constraints model
- Health and functional-capacity support
- Cognition and learning support
- Relationship and social-support context
- Work, livelihood and financial-resource planning
- Time, commitments and calendar coordination
- Environment, assets and resource management
- Digital information and privacy controls
- Execution, habits and routines
- Observation, reflection and feedback
- Risk, recovery and resilience planning

## Mechanism
Observe → Interpret → Choose → Plan → Act → Recover → Review → Adapt.

The cycle is a proposed workflow. It should not be presented as a validated psychological intervention without outcome studies.

## Lifecycle
The architecture must adapt to life stages, transitions, changing capacities, resource constraints, crises, and end-of-life preferences. It should support interruption, pause, revision, and graceful failure.

## Inputs and outputs
Inputs may include user-defined values, goals, constraints, commitments, optional self-reported observations, and explicitly connected data. Outputs may include plans, reminders, summaries, decision records, and review prompts. Sensitive data should be minimized.

## Interfaces and dependencies
Potential interfaces include calendar, task manager, local knowledge base, budgeting tools, learning systems, and optional health-data connectors. Integrations require explicit consent, access boundaries, and revocation.

## Relationships
- PART_OF: Life Systems and Human Flourishing Atlas
- RELATED_TO: Personal Knowledge Management
- RELATED_TO: Behaviour Change
- RELATED_TO: Systems Thinking
- RELATED_TO: Life-Course Approach
- DISTINCT_FROM: Clinical Care Plan
- DISTINCT_FROM: Religious Doctrine

## Patterns and techniques
Life-course mapping, implementation intentions, goal decomposition, feedback loops, periodic review, resource budgeting, habit design, and risk registers. Each technique requires its own evidence and limitations record.

## Implementations
No software implementation is claimed by this concept record. A privacy-preserving local-first prototype is a future option.

## Standards
No dedicated Life OS standard identified. Reuse relevant standards for privacy, accessibility, information security, safety, and data interoperability only where applicable.

## Trade-offs and limitations
Potential benefits include reduced cognitive overhead and improved continuity. Risks include over-quantification, surveillance, notification burden, automation bias, privacy leakage, rigid routines, and treating productivity as the purpose of life.

## Verification
Evaluate usability, user autonomy, privacy, accessibility, failure recovery, data portability, and unintended consequences. Clinical efficacy claims require appropriate study design and professional review.

## Sources and evidence
WHO's life-course framework informs lifecycle and contextual design; it does not validate the Life OS concept. See the Life Systems research register for source assessments.

## Open questions
- Which data must remain local by default?
- What minimum viable feature set reduces rather than increases cognitive load?
- How should user-defined values be represented without imposing a normative scoring system?
- Which integrations are optional and revocable?
- How can the system support users with limited time, money, energy, or connectivity?

## Change history
- 2026-12-15: Initial proposed concept.
