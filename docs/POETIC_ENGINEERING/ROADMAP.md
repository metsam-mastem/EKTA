# Roadmap and Acceptance Gates

## Phase 0 — Repository integration (this branch)
- [x] Inspect existing EKTA semantic, Ganjoor, language, knowledge-intelligence and atlas-federation foundations.
- [x] Create charter, method, prior-art assessment, creator/provenance protocol, data model, engine design and first experiment.
- [x] Add deterministic mapping evaluator and unit tests.
- [ ] Register atlas in AoA after registry schema/ID review.
- [ ] Update repository integration map and root navigation.
- [ ] Run exact-head tests and CI.

## Phase 1 — Evidence-first mapping benchmark
- [ ] Select 30 engineering concepts across software, systems, control, materials and data.
- [ ] Select 100 rights-cleared literary passages with verified editions/locators.
- [ ] Build positive, weak and negative mapping examples.
- [ ] Obtain independent literary and engineering annotations.
- [ ] Measure agreement, precision@k, false-positive and abstention rates.

## Phase 2 — Retrieval and profile extraction
- [ ] Reuse Hazm or other reviewed Persian NLP adapters without replacing raw source text.
- [ ] Implement feature extraction for entities, actions, states, relations, constraints and literary devices.
- [ ] Add lexical, contextual, embedding and graph retrieval as separate channels.
- [ ] Implement candidate ranking with calibrated, explainable fusion.

## Phase 3 — Mapping graph and review
- [ ] Add mapping record schema and validator.
- [ ] Connect mappings to canonical EKTA source, concept, claim and evidence IDs.
- [ ] Add reviewer workflow, disagreement capture and revision history.
- [ ] Implement negative mapping and abstention.

## Phase 4 — Human-AI workbench
- [ ] Search engineering → literary and literary → engineering.
- [ ] Show source passage, edition, creator dossier and engineering decomposition side by side.
- [ ] Visualize correspondence and mismatch edges.
- [ ] Generate technical companion, literary reading and design hypothesis separately.

## Phase 5 — Offline-first release
- [ ] Local SQLite/FTS projection.
- [ ] Optional local embedding model adapter.
- [ ] Offline package manifest and reproducible index build.
- [ ] Privacy, rights, security and performance evaluation.

## Definition of done
A phase is complete only when its artifacts exist, schemas validate, tests pass on the exact branch head, sources/rights are documented, limitations are explicit and reviewers accept the result. A roadmap checkbox is not proof of execution.
