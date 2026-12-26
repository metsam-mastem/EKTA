# UKA Cross-Disciplinary Expansion and Adjacency Model
**Version:** 0.1.0  
**Status:** PROPOSED / SOURCE-ANCHORED DESIGN  
**Date:** 2026-12-23  
**Parent:** [Universal Knowledge Atlas](README.md)  
**Governance:** EKTA canonical taxonomy, schemas, identifiers and evidence registries

## 1. Objective and scope

Expand the discoverability and coverage of the Universal Knowledge Atlas by mapping adjacent, parallel, complementary and enabling disciplines. This package is additive: it does not create a second master taxonomy, duplicate specialist atlases, or claim that the listed disciplines have already been populated with reviewed records.

The current 20 UKA families remain the stable top-level navigation scaffold. The additions below are candidate subfield clusters and cross-domain connections. They must be mapped to canonical field IDs and specialist owners before promotion.

## 2. Relationship semantics

Use these relationship meanings consistently; map them to existing canonical predicates only after checking the predicate registry.

| Relationship | Meaning | Example |
|---|---|---|
| Adjacent | Shares boundary, subject matter or methods | Architecture ↔ civil engineering |
| Complementary | Supplies a capability or perspective needed by another field | Metrology → manufacturing quality |
| Enabling | Provides foundational methods, infrastructure or resources | Statistics → experimental science |
| Parallel | Studies similar structures at different scales or contexts | Ecology ↔ organizational systems |
| Applied-in | Applies a field's methods in a target domain | Optimization → logistics |
| Constrains | Supplies legal, ethical, safety or physical constraints | Regulation → medical devices |
| Derived-from | Has documented intellectual or methodological lineage | Computational linguistics → linguistics + computing |
| Intersects | Has a substantive shared problem space without subsumption | Human-computer interaction ↔ cognitive science |

Do not treat these as synonyms for hierarchy. An edge must state direction where meaningful, scope, rationale, evidence and review status.

## 3. Candidate expansion clusters

These clusters deepen the existing UKA families; they are not new top-level families.

| Cluster | Candidate disciplines and subfields | Primary UKA mapping | Key adjacent / complementary fields |
|---|---|---|---|
| A. Systems, complexity and decision sciences | Systems science, complexity science, cybernetics, operations research, decision theory, control, reliability, resilience | UKA-01, 04, 07, 19 | Mathematics, computing, management, ecology, safety |
| B. Data, statistics and scientific methods | Biostatistics, causal inference, experimental design, survey methods, data engineering, scientific reproducibility, research methods | UKA-01, 02, 03, 04, 17, 19 | All empirical disciplines, information science, software engineering |
| C. Built environment and spatial systems | Architecture, urban planning, landscape architecture, surveying, geomatics, GIS, transport planning, building science, infrastructure asset management | UKA-07, 09, 13, 16 | Civil engineering, environmental science, economics, public policy, accessibility |
| D. Energy, climate and resource systems | Energy systems, power markets, electrochemistry, energy storage, climate science, adaptation, water resources, circular economy, life-cycle assessment | UKA-02, 07, 08, 09, 16 | Materials, economics, law, manufacturing, ecology |
| E. Law, governance and public systems | Jurisprudence, comparative law, regulatory science, public administration, policy analysis, standards governance, diplomacy, human rights | UKA-04, 05, 10, 11, 18 | Ethics, economics, security, technology policy, sociology |
| F. Ethics, philosophy and epistemology | Applied ethics, engineering ethics, research ethics, epistemology, philosophy of science, logic of inquiry, aesthetics, technology ethics | UKA-01, 05, 07, 11, 19 | Every field; especially AI, medicine, law, arts and research |
| G. Human factors and interaction | Human factors, ergonomics, HCI, UX research, accessibility, inclusive design, cognitive ergonomics, safety culture | UKA-03, 04, 06, 07, 12, 18 | Neuroscience, psychology, design, software, occupational safety |
| H. Communication, language and information | Terminology, translation studies, technical communication, knowledge organization, archival science, information retrieval, journalism, science communication | UKA-05, 06, 12, 17 | Computing, education, linguistics, law, research |
| I. Commerce, finance and value systems | Accounting, managerial economics, financial engineering, insurance, procurement, entrepreneurship, product management, pricing, impact measurement | UKA-10, 11, 13 | Statistics, law, operations research, software, sustainability |
| J. Supply networks and industrial operations | Logistics, procurement, production planning, maintenance engineering, quality engineering, industrial ecology, operations management, service operations | UKA-09, 10, 13, 14, 16 | Manufacturing, computing, transport, economics, safety |
| K. Security, safety and assurance | Functional safety, cybersecurity, privacy engineering, physical security, emergency management, hazard analysis, assurance cases, forensic science | UKA-07, 11, 16, 18 | Law, human factors, software, public health, infrastructure |
| L. Learning, workforce and competency systems | Learning sciences, vocational education, competency frameworks, assessment science, workplace learning, instructional technology, skills analytics | UKA-12, 13, 14, 17 | Psychology, computing, industry, public policy |
| M. Life, food and environmental systems | One Health, epidemiology, food systems, soil science, agroecology, veterinary public health, conservation biology, environmental toxicology | UKA-03, 08, 16 | Public policy, economics, chemistry, climate, logistics |
| N. Materials, fabrication and product realization | Materials informatics, tribology, corrosion, surface engineering, additive manufacturing, design for manufacture, metrology, product lifecycle engineering | UKA-02, 07, 09, 14 | Chemistry, physics, industrial design, quality, software |
| O. Creative, cultural and computational practice | Creative coding, computational design, digital humanities, sound studies, game studies, interaction art, conservation science, cultural heritage informatics | UKA-05, 06, 17, 19, 20 | Mathematics, computing, history, anthropology, materials |

## 4. Cross-domain integration rules

1. **Canonical ownership:** a specialist atlas owns detailed records in its declared scope. UKA owns navigation and crosswalks, not duplicated specialist trees.
2. **Many-to-many mapping:** a discipline may map to multiple UKA families; an atlas may map to multiple fields.
3. **No silent promotion:** candidate subfields and relationships remain PROPOSED until reviewed and assigned stable IDs.
4. **No duplicate identity:** before creating a concept or atlas, search canonical IDs, aliases, existing records and open branches/PRs.
5. **Explicit boundary:** each cluster must declare inclusions, exclusions, owner, source register, maturity and downstream consumers.
6. **Evidence separation:** classification evidence supports where a field belongs; substantive research sources support claims within that field. Do not conflate them.
7. **Cultural and language coverage:** retain local names, source language, translation uncertainty and community provenance. Do not flatten situated knowledge into an unsupported universal claim.
8. **Versioned crosswalks:** external classifications are mappings, not replacements for EKTA IDs. Record the external scheme/version and mapping rationale.
9. **Risk controls:** safety-critical, medical, legal, financial and security content requires domain-appropriate review before practical guidance is promoted.
10. **Commercial relevance:** where appropriate, record applications, buyer/user, value chain, cost drivers, standards, maturity and open-source toolchain separately from scientific validity.

## 5. Required record dimensions

For each populated discipline or subfield, capture:
- stable EKTA identity and preferred label;
- multilingual labels, aliases and disambiguation;
- definition, scope, exclusions and neighboring fields;
- foundational concepts, theories, models and unresolved questions;
- methods, instruments, software, materials and datasets;
- prerequisite knowledge and competency outcomes;
- applications, industries, professions and public-interest contexts;
- standards, regulations, safety constraints and accessibility needs;
- source-level provenance and claim-level evidence;
- relationships to canonical concepts and specialist atlases;
- maturity, reviewer, review date and next review trigger.

## 6. Implementation sequence

- **E1 Inventory:** reconcile all current UKA fields, specialist atlases, taxonomies and open PRs/branches.
- **E2 Candidate normalization:** deduplicate candidate disciplines against existing records and assign provisional local keys only.
- **E3 Crosswalk:** map candidates to UKA families and external classifications with explicit rationale.
- **E4 Source review:** capture primary classification sources and domain references; evaluate authority, version, scope and licensing.
- **E5 Record seeding:** create a small, reviewed seed set per approved cluster; avoid synthetic bulk population.
- **E6 Validation:** run schema, ID, reference, relation, source, coverage and regression checks.
- **E7 Integration:** update atlas registry and navigation only after canonical ownership and tests are confirmed.
- **E8 Maintenance:** schedule source/version review and measure content, evidence and validation coverage separately.

## 7. Acceptance gates

A cluster is not VALIDATED until:
- all candidate labels are disambiguated and mapped;
- no duplicate stable IDs or canonical ownership conflicts exist;
- every published claim has a traceable source or is explicitly marked as interpretation/hypothesis;
- all graph endpoints and predicates resolve;
- crosswalk entries identify the external scheme and version;
- required schema and regression tests pass;
- limitations, empty areas and NOT RUN checks are reported.

The overall atlas must never be assigned a single completeness percentage. Report structural, content, source, evidence, review, relation and application coverage independently.
