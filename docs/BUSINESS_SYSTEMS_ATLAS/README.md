# EKTA Business Systems Atlas
## اطلس جامع سیستم‌های کسب‌وکار، سازمان، حرفه، صنعت و فعالیت اقتصادی

**Atlas ID:** EKTA-ATL-000013  
**Version:** 0.1.0  
**Status:** DOCUMENTED — architecture and operating reference; not a claim of exhaustive coverage or implemented ERP  
**Canonical scope:** Business-system design, enterprise operating models, professions, trades, industries, organization design, commercial lifecycle and business documentation.

## 1. Purpose

Provide one reusable, evidence-aware framework for discovering, designing, establishing, operating, improving and scaling income-generating systems. It covers a sole professional, shop, workshop, startup, brand, cooperative, company, nonprofit with earned income, franchise, platform, industrial plant and multi-entity enterprise.

The atlas is a design and knowledge layer. It does not replace EKTA taxonomy, legal/regulatory sources, accounting systems, CRM, ERP, HRIS, payment infrastructure, workflow runtime or jurisdiction-specific professional advice.

## 2. Core definition

A **business system** is an organized set of actors, capabilities, assets, processes, obligations, relationships and controls that repeatedly creates and delivers value to a defined beneficiary and captures sufficient economic or mission-aligned resources to continue.

Related terms are not synonyms:
- **Economic activity:** production, exchange or provision of goods/services.
- **Business model:** logic for value creation, delivery and capture.
- **Enterprise / organization:** coordinated people, resources, authority and processes; may or may not pursue profit.
- **Company / legal entity:** a legally constituted person or structure under a jurisdiction's law.
- **Startup:** a temporary organization searching for a repeatable, scalable business model under uncertainty.
- **Brand:** a market-facing identity and meaning system; not necessarily a legal entity.
- **Profession:** a body of specialized knowledge, competence and practice.
- **Trade / craft:** an occupation or skilled practical activity; meaning varies by jurisdiction.
- **Industry / sector:** grouping of economic activities and value chains.
- **Trade association / صنف:** a collective or regulated representation of practitioners; local legal meaning varies.
- **Store, studio, workshop, factory, agency, platform:** operating or delivery forms, not interchangeable legal forms.

## 3. Design invariants

1. Separate legal form, ownership, activity, industry, business model, brand, channel and operating scale.
2. Allow multiple values on every dimension; never force a whole organization into one label.
3. Separate a documented design from an implemented capability and from validated outcomes.
4. Model the organization as capabilities + processes + roles + resources + controls.
5. Give every critical process an owner, input, output, trigger, state, evidence, metric and exception path.
6. Keep financial records, legal obligations, customer data and credentials in their authoritative systems.
7. Design for the actual jurisdiction, sector, risk class and scale; no universal legal checklist can replace local review.
8. Start with the smallest viable operating system; add complexity only when evidence or risk requires it.
9. Preserve provenance, version, effective date, owner and approval for controlled documents.
10. No revenue, demand, compliance, certification or production-readiness claim without evidence.

## 4. Multidimensional classification

| Dimension | Example values |
|---|---|
| Legal/organizational form | individual/sole trader, partnership, company, cooperative, association, nonprofit, public entity, franchise network |
| Economic activity | agriculture, extraction, manufacturing, construction, trade, transport, hospitality, information, finance, professional services, education, health, arts, public/community services |
| Value proposition | product, service, subscription, access, rental, licensing, marketplace, data/information, experience, hybrid |
| Customer/beneficiary | consumer, business, government, institution, community, internal user |
| Market relation | B2C, B2B, B2G, C2C, D2C, B2B2C, multi-sided |
| Revenue mechanism | sale, recurring fee, usage, commission, project/milestone, retainer, licensing, rental, advertising, grant/donation, mixed |
| Delivery | physical, digital, remote, on-site, field, self-service, assisted, automated, hybrid |
| Channel | premises, field sales, web, mobile, marketplace, social, partner, reseller, API |
| Production/fulfilment | made-to-stock, made-to-order, project, job shop, continuous process, batch, appointment, on-demand, digital delivery |
| Scale | solo, micro, small, medium, large, multi-site, multinational; thresholds are jurisdiction-specific |
| Lifecycle | opportunity, discovery, validation, formation, launch, operation, stabilization, growth, renewal, restructuring, closure |
| Risk/regulation | unregulated/low-risk through licensed/high-risk; classify by activity and jurisdiction, not by brand name |

## 5. Atlas modules

- [System lifecycle and stage gates](LIFECYCLE_AND_STAGE_GATES.md)
- [Organization architecture and role catalogue](ORGANIZATION_ARCHITECTURE.md)
- [Process architecture and operational control](PROCESS_ARCHITECTURE.md)
- [Business documentation and form system](DOCUMENT_SYSTEM.md)
- [Business model and financial logic](BUSINESS_AND_FINANCE_MODEL.md)
- [Industry, profession and trade classification](INDUSTRY_PROFESSION_TRADE_MAP.md)
- [Mentor and role-based learning scenarios](MENTOR_AND_ROLE_SCENARIOS.md)
- [Implementation roadmap and acceptance criteria](IMPLEMENTATION_PLAN.md)
- [Reusable templates](../../templates/business-systems/README.md)
- [Machine-readable record schema](../../schemas/business-system-record.schema.json)

## 6. Shared system architecture

```text
BUSINESS SYSTEM
├── Context & Strategy
│   ├── Purpose, problem, market, value proposition
│   ├── Industry, profession, customer and jurisdiction
│   └── Business model, strategy, objectives
├── Governance & Legal
│   ├── Ownership, legal entity, authority, obligations
│   ├── Policies, risk, compliance, contracts
│   └── Decision and change control
├── Organization & Capabilities
│   ├── Functions, units, roles, skills
│   ├── Assets, suppliers, partners, technology
│   └── Capacity and responsibility
├── Operations
│   ├── Value streams, processes, work instructions
│   ├── Sales, delivery, quality, support
│   └── Exceptions, incidents, continuity
├── Commercial System
│   ├── Brand, offer, pricing, channels
│   ├── Marketing, sales, customer lifecycle
│   └── Orders, contracts, fulfilment, retention
├── Finance & Performance
│   ├── Revenue, cost, cash, tax, accounting
│   ├── Budget, unit economics, controls
│   └── KPIs, forecasts, reporting
└── Learning & Improvement
    ├── Evidence, feedback, audit, lessons
    ├── Training, competence, knowledge
    └── TEIR: test, evaluate, identify deviation, correct, retest, re-evaluate
```

## 7. Relationship to existing EKTA components

- Atlas of Atlases owns atlas registration and federation.
- UKA supplies universal knowledge-field crosswalks.
- Canonical taxonomy owns controlled classification IDs and predicates.
- Customer, User & Commerce Operations Atlas owns customer/account/commerce concepts and lifecycle boundaries.
- CODE owns content operations and distribution.
- Commercialization / Applied Systems Studio owns its specific commercial workstream and experiments.
- AI Business Ecosystem owns AI-enabled business platform architecture.
- Agent Ecosystem and Plugin Orchestration own agent/tool capability and execution contracts.
- This atlas owns cross-business system design patterns, documentation logic, role/process architecture and scenario-based learning.

Do not create a second CRM, customer database, chart-of-accounts authority, legal register, workflow runtime, identity service or generic taxonomy.

## 8. Maturity and evidence

This package is **DOCUMENTED**. Runtime, exhaustive industry coverage, jurisdictional legal review, field validation and customer outcomes are **NOT RUN** unless separately evidenced. A template is not an implemented business process; a sample scenario is not a real company; a financial model is not a forecast until assumptions are validated.

## 9. Use

Start from an outcome (e.g. launch a repair shop, validate a SaaS, formalize a trade, design a factory), select the jurisdiction and activity, complete the system brief, follow lifecycle gates, instantiate only required units and documents, then operate through measured processes and periodic review.
