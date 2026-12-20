# CS2023 to EKTA Taxonomy Crosswalk

**Version:** 0.1.0 · **Status:** PROVISIONAL · **Coverage:** 17/17 CS2023 areas mapped at taxonomy level; canonical concept records NOT AUDITED.

This crosswalk reuses existing EKTA identifiers only. It does not create taxonomy values or approve domain records. Current operational domain records are marked `proposed` in `taxonomy/domains.yml`; that status is preserved.

| CS2023 | Knowledge area | EKTA territory IDs | EKTA domain IDs | Layer IDs | Concept-record coverage |
|---|---|---|---|---|---|
| AL | Algorithmic Foundations | `computer-science` | `software-engineering`, `computer-engineering` | `application-agent`, `hardware-architecture`, `platform-runtime` | NOT AUDITED |
| AR | Architecture and Organization | `computer-architecture-processors`, `computer-science` | `computer-engineering`, `semiconductor-ic`, `electrical-electronic` | `hardware-architecture`, `physical-implementation` | NOT AUDITED |
| AI | Artificial Intelligence | `ai-ml-agents` | `ai-ml-systems`, `data-engineering`, `software-engineering` | `application-agent`, `service-data`, `platform-runtime` | NOT AUDITED |
| DM | Data Management | `data-engineering-databases` | `data-engineering`, `software-engineering` | `service-data`, `platform-runtime` | NOT AUDITED |
| FPL | Foundations of Programming Languages | `software-engineering`, `computer-science` | `software-engineering`, `computer-engineering` | `application-agent`, `platform-runtime`, `operating-system` | NOT AUDITED |
| GIT | Graphics and Interactive Techniques | `applied-interdisciplinary-engineering`, `computer-science` | `media-graphics-simulation`, `human-factors-ux`, `computer-engineering` | `human-experience`, `application-agent`, `hardware-architecture` | NOT AUDITED |
| HCI | Human-Computer Interaction | `ux-ui-human-machine-interaction` | `human-factors-ux`, `software-engineering` | `human-experience`, `application-agent` | NOT AUDITED |
| MSF | Mathematical and Statistical Foundations | `engineering-sciences-mathematics` | No direct domain | `mission-requirements`, `application-agent`, `hardware-architecture` | NOT AUDITED |
| NC | Networking and Communication | `networking-telecommunications` | `networking-telecommunications`, `operating-systems-platforms` | `service-data`, `platform-runtime`, `operating-system` | NOT AUDITED |
| OS | Operating Systems | `operating-systems-platform-engineering` | `operating-systems-platforms`, `computer-engineering` | `operating-system`, `platform-runtime`, `hardware-architecture` | NOT AUDITED |
| PDC | Parallel and Distributed Computing | `distributed-systems-cloud-infrastructure` | `devops-sre`, `networking-telecommunications`, `computer-engineering` | `workflow-orchestration`, `service-data`, `platform-runtime`, `operating-system` | NOT AUDITED |
| SEC | Security | `security-safety-resilience` | `security-privacy`, `identity-biometrics-forensics`, `safety-reliability` | `mission-requirements`, `application-agent`, `service-data`, `platform-runtime` | NOT AUDITED |
| SEP | Society, Ethics, and the Profession | `documentation-standards-engineering-governance`, `product-engineering` | `documentation-standards-governance`, `product-project-engineering`, `security-privacy` | `mission-requirements`, `human-experience` | NOT AUDITED |
| SDF | Software Development Fundamentals | `software-engineering`, `computer-science` | `software-engineering` | `application-agent`, `platform-runtime` | NOT AUDITED |
| SE | Software Engineering | `software-engineering`, `project-engineering-development-management` | `software-engineering`, `product-project-engineering`, `testing-verification-validation-quality` | `mission-requirements`, `application-agent`, `workflow-orchestration`, `service-data` | NOT AUDITED |
| SPD | Specialized Platform Development | `operating-systems-platform-engineering`, `computer-science`, `firmware-embedded-systems` | `operating-systems-platforms`, `software-engineering`, `embedded-firmware` | `platform-runtime`, `operating-system`, `firmware-control`, `application-agent` | NOT AUDITED |
| SF | Systems Fundamentals | `computer-science`, `computer-architecture-processors` | `computer-engineering`, `operating-systems-platforms` | `hardware-architecture`, `operating-system`, `platform-runtime` | NOT AUDITED |

## Mapping constraints

- Territory, domain, layer and knowledge type remain independent classification axes.
- The 17 CS2023 areas are knowledge areas, not EKTA territories or product modules.
- Cross-cutting concerns such as security, accessibility, performance and reliability must not be forced into one domain.
- Empty domain mappings are explicit; do not invent a domain merely to fill a cell.
- A taxonomy mapping does not prove that canonical concepts, examples, tools, tests or runtime capabilities exist.

## Next verification stage

1. Enumerate canonical concept IDs and their metadata for each area.
2. Measure direct coverage, partial coverage, missing coverage and ambiguous mappings.
3. Validate every referenced ID against the canonical YAML registries.
4. Review the provisional crosswalk with domain owners before any status promotion.
5. Generate a revision-bound coverage report and attach exact validation evidence.

Machine-readable counterpart: [cs2023-ekta-crosswalk.json](cs2023-ekta-crosswalk.json).
