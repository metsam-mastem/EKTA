# Digital Competence Framework Crosswalk — Versioned Mapping Register
## رجیستری نگاشت نسخه‌مند چارچوب‌های شایستگی دیجیتال

**Package:** UKA-DIGITAL-CIVILIZATION-001  
**Status:** RESEARCHED — framework-level mapping; outcome-level mapping pending  
**Revision:** 0.2.0  
**Date:** 2026-12-15

## 1. Critical version update

The prior atlas draft referenced DigComp 2.2-era structure. The current European Commission Joint Research Centre publication is **DigComp 3.0, fifth edition (2025)**. It preserves the overall framework structure but updates competence-area and competence wording, revises proficiency levels, adds learning outcomes, expands the glossary and integrates AI competence transversally.

The 3.0 revision explicitly emphasizes AI (including generative AI), cybersecurity, digital rights/choice/responsibilities, wellbeing and inclusion, and misinformation/disinformation. The European Commission reports over 500 learning outcomes. EKTA must use DigComp 3.0 as the current target for new mappings while retaining 2.2 mappings as historical/versioned records rather than silently overwriting them.

## 2. Framework authority and intended use

| Framework | Owner | Primary role in EKTA | Version handling |
|---|---|---|---|
| ICDL | ICDL Foundation / national operators | Modular digital-skills syllabi, programmes, profiles and assessment | Record module code, exact syllabus revision, market/operator and language |
| DigComp | European Commission JRC | General digital competence reference model and learning outcomes | DigComp 3.0 current target; preserve 2.2 and earlier editions |
| Digital Citizenship Education (DCE) | Council of Europe | Rights, participation, inclusion, wellbeing and ethical citizenship | Preserve handbook/planner edition and learner age band |
| Media and Information Literacy (MIL) | UNESCO | Critical engagement with information, media, technology and communication systems | Preserve curriculum version/module and publication metadata |

No framework is universally interchangeable with another. ICDL is not an official DigComp certificate; the European Commission states that there is no official DigComp certification scheme.

## 3. DigComp 3.0 update implications

| Change in 3.0 | EKTA implementation consequence |
|---|---|
| Structure remains stable | Keep broad five-area navigation, but do not assume wording and outcomes are unchanged |
| Revised competence wording | Rebuild text-level mappings against 3.0 source data |
| Revised proficiency levels | Store framework-native level descriptions; do not map old numeric levels mechanically |
| More than 500 learning outcomes | Treat outcome statements as a structured import candidate with provenance and version |
| Transversal AI integration | AI competence links across information, communication, content, safety and problem-solving |
| Extended glossary | Add multilingual lexical records with source-defined meanings and edition |
| Flexible formats and structured data | Prefer official spreadsheet/linked-open-data resources over manual transcription |

## 4. Framework-level crosswalk

| EKTA family | ICDL modules / profiles | DigComp 3.0 area | DCE domain | UNESCO MIL |
|---|---|---|---|---|
| Device, OS and online operation | Computer & Online Essentials | Area 1; enabling prerequisite | Access and Inclusion | Understanding Information and Technology |
| Search and information management | Information & Collaboration Essentials; Computer & Online Essentials | Area 1 | Media and Information Literacy | Research, Information Cycle, Digital Information Processing |
| Source and claim evaluation | Information & Collaboration Essentials | Area 1; misinformation themes | Media and Information Literacy | Misinformation, Disinformation and Hate Speech |
| Communication and collaboration | Teamwork; Information & Collaboration Essentials | Area 2 | e-Presence and Communications | Communication and participation-related modules |
| Content production | Documents, Presentation, Image Editing, 3D Design, Web Editing | Area 3 | Learning and Creativity | MIL content production and communication |
| Privacy and security | Cyber Security; Data Protection | Area 4; transversal | Privacy and Security; Rights and Responsibilities | Privacy, safety and rights themes |
| Digital wellbeing and inclusion | Partial module coverage; supplementary learning required | Area 4; explicit 3.0 theme | Health and Well-being; Access and Inclusion | Digital citizenship and inclusive participation |
| Computational thinking and coding | Coding Principles; Computing; Databases | Area 5 | Learning and Creativity | Understanding Information and Technology |
| Data literacy and analytics | Spreadsheets; Data Analytics; Big Data | Areas 1, 3 and 5 depending on outcome | Learning and Creativity | Research and information processing |
| AI literacy and responsible use | AI Essentials | Transversal across all areas | Cross-cutting ethical, rights and wellbeing concerns | AI and critical media/information engagement |
| Digital enterprise | Digital Marketing; E-Commerce; Project Planning | Areas 2, 3, 4 and 5 depending on task | Consumer Awareness; Active Participation | Communication, media and information ecosystem |
| Cloud and connected systems | Cloud Computing; IoT; Blockchain | Areas 1, 2, 4 and 5 depending on task | Rights, privacy, access and participation | Understanding Information and Technology |

This is a navigation-level relationship map. It is not a formal equivalence, a certification mapping or a completed learning-outcome crosswalk.

## 5. Council of Europe DCE: ten domains

### Being online
1. Access and inclusion.
2. Learning and creativity.
3. Media and information literacy.

### Well-being online
4. Ethics and empathy.
5. Health and well-being.
6. e-Presence and communications.

### Rights online
7. Active participation.
8. Rights and responsibilities.
9. Privacy and security.
10. Consumer awareness.

**2026 discovery:** the Council of Europe DCE Planner provides 320 example learning outcomes across four age bands: 5–7, 8–11, 12–15 and 16–18. This is a practical source for age-sensitive lesson design. Do not copy the planner wholesale; cite and map selected outcomes with licensing review.

## 6. UNESCO MIL curriculum contribution

The UNESCO curriculum explicitly links media and information literacy to AI, digital citizenship, cultural literacy, sustainable development and misinformation/disinformation. Its modules include:
- foundations and key concepts of MIL;
- information and technology;
- research, information cycle, digital information processing and intellectual property;
- competencies for addressing misinformation, disinformation and hate speech.

Use UNESCO MIL to deepen critical interpretation of media institutions, information flows, source quality, representation and public discourse. Do not reduce MIL to a simple fact-checking checklist.

## 7. Outcome-level mapping protocol

For every external outcome:
1. Capture framework owner, title, edition, publication date and source URL.
2. Preserve external outcome ID and exact source location.
3. Write a concise EKTA competency interpretation without replacing the source text.
4. Map one-to-many or many-to-many only with rationale.
5. Classify mapping strength: exact, close, partial, contextual, or no defensible mapping.
6. Record missing dimensions and additional learning required.
7. Record source/license conditions and permitted reuse.
8. Obtain independent review before publishing a validated mapping.

Suggested mapping-strength labels are package-level labels, not canonical EKTA statuses.

## 8. Priority mapping batches

| Batch | Source | Scope | Status |
|---|---|---|---|
| XW-01 | DigComp 3.0 | Five areas, competences, levels and outcomes | NOT RUN |
| XW-02 | ICDL | Current module list, module codes and syllabus revisions | PARTIAL — programme-level scan only |
| XW-03 | Council of Europe DCE | Ten domains and 320 age-banded outcome examples | NOT RUN |
| XW-04 | UNESCO MIL | Curriculum modules and outcomes | PARTIAL — curriculum structure reviewed |
| XW-05 | Cross-framework reconciliation | Duplicates, gaps, non-equivalence and complementary outcomes | NOT RUN |

## 9. Sources

1. European Commission JRC, DigComp 3.0: https://joint-research-centre.ec.europa.eu/scientific-activities/key-competences-lifelong-learning/digital-competence-framework-digcomp/digcomp-30_en
2. European Commission JRC, DigComp 3.0 resources and structured data: https://joint-research-centre.ec.europa.eu/scientific-activities/key-competences-lifelong-learning/digital-competence-framework-digcomp/digcomp-30-resources_en
3. European Commission JRC, DigComp 3.0 announcement (27 November 2025): https://joint-research-centre.ec.europa.eu/jrc-news-and-updates/european-commission-updates-its-digital-competence-framework-digcomp-2025-11-27_en
4. European Commission JRC, DigComp Q&A: https://joint-research-centre.ec.europa.eu/scientific-activities/key-competences-lifelong-learning/digital-competence-framework-digcomp/digcomp-30-resources/questions-and-answers-digcomp_en
5. ICDL Global, modules/programmes/profiles: https://icdl.org/icdl-modules-programs/
6. ICDL Global, module catalogue: https://icdl.org/all-modules/
7. ICDL Global, ICDL and DigComp: https://icdl.org/digcomp/
8. Council of Europe, Digital Citizenship Education concept: https://www.coe.int/en/web/education/dce-concept
9. Council of Europe, DCE Planner 2026: https://www.coe.int/en/web/education/-/new-isbn-publication-dce-planner-3
10. Council of Europe, Digital Citizenship Education Handbook: https://www.coe.int/en/web/education/-/digital-citizenship-education-handbook
11. UNESCO, Media and Information Literacy curriculum: https://www.unesco.org/mil4teachers/en/curriculum
12. UNESCO, MIL curriculum framework: https://www.unesco.org/mil4teachers/en/curriculum-framework/about-curriculum

## 10. Validation status

- Current DigComp edition identified: RESEARCHED.
- ICDL module/profile structure checked against current official catalogue: RESEARCHED.
- DCE ten-domain model and 2026 planner identified: RESEARCHED.
- UNESCO MIL curriculum structure reviewed: RESEARCHED.
- Full outcome-level extraction and crosswalk: NOT RUN.
- Licensing and reuse review for all imported learning outcomes: NOT RUN.
- Independent pedagogical review: NOT RUN.
