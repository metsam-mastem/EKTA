# SONORA MetaFactory

## Purpose
A factory that creates and validates other factories: engine definitions, agent profiles, character blueprints, workflow templates, evaluation suites and product starters.

## Factory pipeline
1. Intake: problem, audience, use context and constraints.
2. Ontology mapping: domain, subdomain, artifact types and relationships.
3. Blueprint: capability, inputs, outputs, dependencies and risk.
4. Generation: create manifest, docs, schema instance, tests and UI scaffold.
5. Validation: schema, policy, rights, quality, security and resource checks.
6. Human approval: accept, revise, reject or quarantine.
7. Registry: publish versioned blueprint and compatibility metadata.
8. Evolution: monitor outcomes; propose changes, never silently mutate approved artifacts.

## Generator classes
- Persona/character generator
- Agent profile and workflow generator
- Genre and style research dossier generator
- Lyric and rhyme-structure generator
- Rhythm, meter and groove study generator
- Composition/arrangement planner
- Instrument and performance learning generator
- Sound-design recipe generator
- Studio session and production template generator
- Release, metadata and campaign package generator
- Learning path and practice exercise generator
- Product/service prototype generator

## Contracts
Every generator declares: purpose, allowed inputs, prohibited inputs, output schema, engine dependencies, licensing constraints, resource profile, evaluation rubric, failure modes, provenance fields and approval requirement.

## Anti-patterns
Do not use one generic prompt as a substitute for domain models. Do not generate thousands of low-quality profiles before validating a small cohort. Do not conflate a character, agent, model, voice and artist. Do not permit self-modifying agents to change policies or permissions.
