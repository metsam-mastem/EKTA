# Human Performance, Physical Education, Sport & Nutrition Atlas
**Atlas of Atlases ID:** `EKTA-ATL-000025`  
## اطلس علوم عملکرد انسان، تربیت بدنی، ورزش و تغذیه

**Atlas ID:** UKA-15-SMPA  
**Parent field:** UKA-15 — Sport, Movement and Performance  
**Cross-domain links:** UKA-03 Life and Health Sciences; UKA-04 Social and Behavioral Sciences; UKA-08 Agriculture, Food and Living Systems; UKA-12 Education and Learning Sciences; UKA-18 Security, Safety and Risk; UKA-19 Interdisciplinary and Emerging Fields.  
**Status:** RESEARCHED — initial architecture and source-grounded domain map; corpus population and independent expert review remain in progress.  
**Authority:** EKTA canonical taxonomy, schemas, relation registry, evidence model and governance.

## 1. Purpose and scope

This specialist atlas maps the scientific, educational, practical, social and technological knowledge required to understand human movement, physical education, physical activity, fitness, sport, nutrition, dietary patterns, fasting, recovery and human performance.

It is a domain navigation and knowledge architecture. It is not a medical service, an individualized diet prescription, a diagnosis system, or a claim that the entire literature has been collected.

The atlas deliberately separates:
- physical activity from structured exercise and sport;
- physical education from sports coaching;
- health-related fitness from sport-specific performance;
- body mass from body composition and health;
- dietary patterns from clinical nutrition therapy;
- fasting protocols from claims about their clinical effects;
- research evidence from tradition, opinion, marketing and personal testimony.

## 2. Domain architecture

| ID | Knowledge branch | Primary coverage |
|---|---|---|
| SMPA-01 | Biological and medical foundations | Anatomy, physiology, biochemistry, genetics, neuroscience, endocrinology |
| SMPA-02 | Movement and kinesiology | Human movement, motor control, motor learning, developmental movement |
| SMPA-03 | Physical education | Pedagogy, curriculum, assessment, inclusion, lifelong physical literacy |
| SMPA-04 | Exercise science and fitness | Exercise physiology, fitness components, exercise prescription |
| SMPA-05 | Training theory and programming | Resistance, aerobic, interval, power, mobility, periodization |
| SMPA-06 | Sport science and performance | Sport-specific demands, coaching, tactics, competition and performance analysis |
| SMPA-07 | Nutrition and food science | Nutrients, dietary patterns, food systems, hydration, sports nutrition |
| SMPA-08 | Diet, body composition and weight management | Energy balance, adiposity, lean mass, weight regulation and behavior |
| SMPA-09 | Fasting and metabolic timing | Intermittent fasting, time-restricted eating, religious fasting, metabolic adaptation |
| SMPA-10 | Recovery, sleep and adaptation | Fatigue, recovery, sleep, training load, adaptation and readiness |
| SMPA-11 | Sports medicine, injury and rehabilitation | Injury prevention, clinical assessment, rehabilitation and return to activity |
| SMPA-12 | Psychology, cognition and behavior | Motivation, attention, self-regulation, stress, decision-making and eating behavior |
| SMPA-13 | Humanities, society and culture | Philosophy, ethics, history, sociology, anthropology, economics and policy |
| SMPA-14 | Sport technology and engineering | Equipment, wearables, sensors, biomechanics, computer vision and AI |
| SMPA-15 | Research, measurement and evidence | Study design, statistics, metrology, testing, evidence synthesis and reproducibility |

IDs above are local navigation identifiers, not replacements for EKTA's canonical concept IDs or universal field registry.

## 3. Multidimensional classification

Every record should be classified along independent axes:
1. Field and subfield.
2. Population and life stage.
3. Biological, psychological, social, educational or technical perspective.
4. Context: health, education, recreation, occupational activity, sport or elite performance.
5. Activity type and training modality.
6. Outcome: health, function, skill, performance, participation or quality of life.
7. Evidence type and maturity.
8. Risk and safety constraints.
9. Geographic, cultural and historical context.
10. Measurement method and uncertainty.

Do not force a record into a single branch when it legitimately spans several fields. Use explicit crosswalks and typed relations.

## 4. Core system model

`Person + Context + Activity + Dose + Recovery + Nutrition + Environment → Adaptation + Outcomes`

This is a conceptual systems model, not a validated predictive equation. Outcomes are influenced by interacting variables including age, training history, health status, genetics, sleep, stress, environment, adherence, measurement error and social conditions.

### Key distinctions
- Physical activity: bodily movement produced by skeletal muscles that raises energy expenditure.
- Exercise: planned, structured and repetitive physical activity intended to improve or maintain fitness.
- Sport: rule-governed physical activity or competition, with recreational and organized forms.
- Physical education: structured educational process developing physical literacy, movement competence, knowledge and participation.
- Fitness: a set of measurable attributes related to health or skill performance.
- Performance: task- and context-specific output; not synonymous with health.
- Training load: external work and internal physiological/psychological response; neither alone fully describes dose.
- Recovery: processes restoring function and supporting adaptation; it is multidimensional and time-dependent.

## 5. Evidence and safety principles

- Use current guidelines for population-level recommendations and identify their intended population.
- Do not extrapolate findings in healthy adults to children, pregnancy, older adults, clinical populations or elite athletes without justification.
- Distinguish association, causation, mechanism, surrogate outcome and clinical endpoint.
- Record dose, adherence, comparator, duration, outcome, adverse events and uncertainty.
- Treat supplements as product-specific and risk-sensitive; verify quality, contamination risk, interactions and anti-doping status.
- Screen for low energy availability and Relative Energy Deficiency in Sport (REDs) where relevant; do not normalize chronic under-fuelling.
- Never present fasting as universally safe or as a guaranteed route to autophagy, fat loss, longevity or disease treatment.
- Individual clinical assessment belongs to appropriately qualified health professionals.

## 6. Core navigation

- [Biological and medical foundations](BIOLOGICAL_FOUNDATIONS.md)
- [Movement, kinesiology and physical education](MOVEMENT_AND_PHYSICAL_EDUCATION.md)
- [Fitness, exercise and training systems](FITNESS_AND_TRAINING.md)
- [Sport science and performance](SPORT_SCIENCE_AND_PERFORMANCE.md)
- [Nutrition, diet and food systems](NUTRITION_AND_DIET.md)
- [Fasting and metabolic timing](FASTING_AND_METABOLIC_TIMING.md)
- [Humanities, psychology and social sciences](HUMANITIES_AND_SOCIAL_SCIENCES.md)
- [Health, recovery, injury and special populations](HEALTH_RECOVERY_AND_SAFETY.md)
- [Technology, equipment and measurement](SPORT_TECHNOLOGY_AND_MEASUREMENT.md)
- [Research methods and evidence register](RESEARCH_METHODS_AND_EVIDENCE.md)
- [Canonical concept catalog (17 initial records)](CONCEPT_CATALOG.md)
- [Source register](SOURCE_REGISTER.md)
- [Implementation roadmap](ROADMAP.md)

## 7. Relationship to EKTA

This atlas is an additive specialist view beneath UKA-15. It reuses UKA's universal field model, existing engineering territories, evidence/provenance conventions and controlled relation vocabulary. It does not create a parallel master taxonomy, alter existing IDs, or claim runtime integration.

Its engineering intersections include biomechanics, sensors, wearable systems, materials, sports equipment, data engineering, computer vision, AI, simulation, safety and product design. Its health and social intersections remain separately classified and governed.

## 8. Maturity and known gaps

**RESEARCHED:** domain boundaries, core taxonomy, initial evidence hierarchy, primary-source register and 17 canonical concept seed records.

**PROPOSED:** expanded concept corpus, expert-reviewed clinical summaries, a machine-readable UKA field registry/crosswalk, multilingual lexical senses, practical learning pathways and runtime navigation.

**NOT RUN:** validation of the current concept-seed branch, specialist review, full scientific evidence appraisal and runtime indexing. The existing repository CI must be checked against the exact new head.

A branch, document or source register is not proof of clinical validation or exhaustive scientific coverage.
