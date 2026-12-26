# راهنمای مستندات کاربر EKTA

نسخه مستندات: 0.4 | محدوده: Runtime 0.2 + Operational Workspace 0.4  
مخزن مرجع: https://github.com/metsam-mastem/EKTA

این صفحه نقطه شروع رسمی استفاده از EKTA است. برای نصب، راه‌اندازی و استفاده از برنامه، نیازی به مکالمه قبلی، حساب ChatGPT یا حافظه یک دستیار هوش مصنوعی نیست.

## اطلس مهندسی نیمه‌رسانا، پردازنده و میکروکنترلر

برای شناسایی قطعات ناشناخته، طبقه‌بندی خانواده‌های IC، مطالعه پردازنده‌ها و MCUها از نسل‌های تاریخی تا معاصر، بررسی چیپست‌ها و مستندسازی شواهد، از [Semiconductor, Processor & Microcontroller Atlas](semiconductor-atlas/README.md) شروع کنید.

این مجموعه اکنون ۱۶ سند تخصصی درباره دامنه و Taxonomy، شناسایی قطعه ناشناخته، خانواده‌های قطعات، تاریخچه و Lineage پردازنده‌ها، معماری ISA و Microarchitecture، Package و Marking، استخراج Datasheet، آزمون آزمایشگاهی، سازگاری و Obsolescence، ساخت نیمه‌رسانا، سنجش پوشش و کاتالوگ‌های قطعات دارد. همچنین ۳۵ شناسنامه canonical شامل مفاهیم IC/MPU/MCU/SoC، خانواده‌های حافظه، منطق، آنالوگ، چیپست و PLD و نمونه‌های مستند پردازنده، میکروکنترلر، حافظه، قطعات آنالوگ، منطقی و نیمه‌رساناهای گسسته به دانشنامه افزوده شده‌اند. پوشش کامل همه شماره‌قطعات یا تأیید آزمایشگاهی ادعا نمی‌شود.

## معماری یکپارچه مخزن

| هدف | سند |
|---|---|
| درک معماری کلان و اتصال زیرسامانه‌ها | [Unified Architecture](UNIFIED_ARCHITECTURE.md) |
| مشاهده نقشه ماشین‌خوان ساختار و مالکیت مسیرها | [Repository Integration Map](REPOSITORY_INTEGRATION_MAP.yml) |
| فهم محدوده واقعی جست‌وجو و گراف | [Repository Coverage](REPOSITORY_COVERAGE.md) |
| قواعد کار ایمن عامل‌ها و مشارکت‌کنندگان | [AGENTS.md](../AGENTS.md) |

## مسیر پیشنهادی

| هدف | سند |
|---|---|
| شناخت چیستی، چرایی و معماری محصول | [معرفی جامع پروژه](PROJECT_OVERVIEW.md) |
| شناخت نیازمندی‌ها و آماده‌سازی پیش از نصب | [User Setup](USER_SETUP.md) |
| نصب روی Windows، Linux و macOS | [User Installation](USER_INSTALLATION.md) |
| کار با رابط، جست‌وجو، فیلتر و شناسنامه‌ها | [User Manual](USER_MANUAL.md) |
| استفاده از میزکار شش‌گانه، ورود مرحله‌ای، پیش‌نویس و پشتیبان | [Workspace Guide](WORKSPACE_GUIDE.md) |
| مرزهای امنیتی و جداسازی داده‌ها | [Security & Staging Model](SECURITY_AND_STAGING_MODEL.md) |
| انواع ورودی و روش افزودن دانش | [Input Guide](INPUT_GUIDE.md) |
| استقلال از چت و بازیابی پروژه | [Independence & Recovery](INDEPENDENCE_AND_RECOVERY.md) |
| رفع خطاهای رایج | [Troubleshooting](TROUBLESHOOTING.md) |
| ادامه توسعه توسط انسان یا AI Agent | [Agent Onboarding](AGENT_ONBOARDING.md) |

## وضعیت قابلیت‌ها در Runtime 0.2 + Workspace 0.4

| قابلیت | وضعیت |
|---|---|
| اجرای محلی Python | پیاده‌سازی شده |
| رابط فارسی و RTL | پیاده‌سازی شده |
| جست‌وجوی واژگانی در مفاهیم و اسناد منتخب | پیاده‌سازی شده |
| عبارت دقیق، هشتگ و فیلترهای فیلدی | پیاده‌سازی شده |
| فیلتر قلمرو، حوزه، لایه، نوع، وضعیت و نوع نتیجه | پیاده‌سازی شده |
| مشاهده جزئیات مفهوم و سند | پیاده‌سازی شده |
| API کاوشگر خواندنی و OpenAPI | پیاده‌سازی شده |
| API میزکار برای staging/draft/backup | پیاده‌سازی شده؛ بدون نوشتن canonical |
| خروجی JSON گراف | پیاده‌سازی شده؛ پوشش روابط ناقص است |
| Import متنی Markdown/YAML/JSON به ناحیه staging با سقف ۱ MiB | پیاده‌سازی شده؛ بدون نوشتن canonical |
| ویرایشگر پیش‌نویس جدا از canonical | پیاده‌سازی شده؛ انتشار دستی است |
| جست‌وجوی معنایی یا AI | وجود ندارد |
| ورود مستقیم PDF، Word، تصویر، صوت یا ویدئو | وجود ندارد |
| حساب کاربری، فضای ابری و همگام‌سازی چندکاربره | وجود ندارد |
| خودآزمایی و راه‌اندازی اولیه | پیاده‌سازی شده |
| پشتیبان ZIP و پیش‌نمایش بازیابی | پیاده‌سازی شده؛ بازیابی خودکار وجود ندارد |
| مرکز مستندات Markdown | پیاده‌سازی شده |
| نصب‌کننده یک‌کلیکی یا APK | وجود ندارد |

## قراردادهای مهم

- مخزن Git منبع اصلی و قابل بازیابی پروژه است.
- کاوشگر نسخه 0.2 خواندنی است؛ Workspace 0.4 امکان Import staging و Draft محلی دارد، اما canonical را مستقیماً تغییر نمی‌دهد.
- جست‌وجو واژگانی و قطعی است، نه معنایی.
- فقط مسیرهای تعریف‌شده در کد ایندکس می‌شوند؛ کل دیسک اسکن نمی‌شود.
- مجوز مخزن هنوز تعیین نشده است؛ عمومی بودن مخزن به معنی مجوز بازاستفاده نیست.
- قابلیت‌های Roadmap را قابلیت موجود تلقی نکنید.

## نگهداری مستندات

نسخه محصول و نسخه مستندات مستقل‌اند. هر انتشار باید CHANGELOG، فهرست مستندات، راهنمای نصب/کاربری در صورت تغییر رفتار، Context Continuity و آزمون‌های مرتبط را به‌روز کند.

اگر رفتار نسخه نصب‌شده با این راهنما متفاوت است، ابتدا Commit یا نسخه نصب‌شده را مشخص و مستندات همان نسخه را بررسی کنید.

## شناسایی قطعات الکترونیکی و نیمه‌رسانا

- [EID — منشور و راهنمای شناسایی قطعات](../encyclopedia/electronics/eid/README.md)
- [EID — میزکار تعاملی محلی](../runtime/web/eid.html)؛ در اجرای Runtime از مسیر `/eid` در دسترس است.
- [پرونده نمونه 7N60C](../encyclopedia/electronics/eid/cases/EID-CASE-0001-7N60C.md)؛ وضعیت هویت همچنان AMBIGUOUS است.
- [اطلس نیمه‌رسانا، پردازنده و میکروکنترلر](semiconductor-atlas/README.md)
- [کاتالوگ نمونه قطعات مستند](semiconductor-atlas/15_REPRESENTATIVE_DEVICE_CATALOG.md)
- [کاتالوگ توسعه‌یافته قطعات](semiconductor-atlas/16_EXTENDED_COMPONENT_CATALOG.md)

## میزکار محاسبات هندسی و مهندسی CESA

- [ورود به CESA Workbench](../runtime/web/cesa.html)؛ در اجرای محلی Runtime از مسیر `/cesa` قابل دسترسی است.
- ابزارهای نسخهٔ اولیه: بردارهای سه‌بعدی، تبدیل واحد، تبدیل مختصات ۴×۴، منحنی Bézier، تقاطع پرتو و صفحه و تحلیل طیف DFT برای سیگنال کوتاه.
- محاسبات این محیط در مرورگر انجام می‌شود و به Runtime یا داده‌های canonical چیزی نمی‌نویسد.

## اطلس‌ها و محیط‌های مهندسی تکمیلی

| هدف | سند |
|---|---|
| مدل ریاضی، اشیای ریاضی و چارچوب مختصات | [MUA Architecture](MATHEMATICAL_UNIVERSE/ARCHITECTURE.md) |
| زبان مدل‌سازی بصری مهندسی | [VEL](../projects/vel/README.md) |
| اطلس ساختار و ابعاد | [USDO](USDO_INDEX.md) |
| مدیریت و اولویت‌بندی جریان‌های توسعه | [Orchestration](ORCHESTRATION/ACTIVE_WORKSTREAMS.md) |
| سازمان‌دهی دانش و مستندات مهندسی | [Engineering Knowledge Organization](ENGINEERING_KNOWLEDGE_ORGANIZATION.md) |
| مدیریت اسناد و تداوم مستقل از چت | [UPDS](INTEGRATION/UPDS_INTEGRATION_INDEX.md) |
| مهندسی همکاری و کار تیمی | [Collaboration Engineering](../encyclopedia/methods/EKTA-MTH-000001-collaboration-engineering.md) |
| پژوهش و ورود مستندات رسمی GitHub | [GitHub Docs Integration](GITHUB_DOCS_INTEGRATION.md) |

این مجموعه‌ها مکمل معماری موجود هستند؛ وضعیت PROPOSED یا محدودیت هر زیرسامانه را در سند اختصاصی آن بررسی کنید.

## JARYAN Android Forge

- [Android Forge — Documentation Index](ANDROID_FORGE/README.md)
- [Project Charter](ANDROID_FORGE/PROJECT_CHARTER.md)
- [Architecture](ANDROID_FORGE/ARCHITECTURE.md)
- [Engine Adapter Contract](ANDROID_FORGE/ENGINE_CONTRACT.md)
- [V0.1 Implementation Plan](ANDROID_FORGE/V0.1_IMPLEMENTATION_PLAN.md)
- [Local Setup and Operations](ANDROID_FORGE/LOCAL_SETUP.md)
- [ADR-0001 — Local-first Multi-engine](ANDROID_FORGE/ADR-0001-LOCAL-MULTI-ENGINE.md)
- [Project Manifest Schema](../schemas/android-forge-project.schema.json)

**Status:** V0.1 foundation documentation and schema added. CLI, adapters, local builds and APK/AAB generation are not yet implemented.

## PAPERFORGE ATLAS — Paper, Printing, Color and Surface Engineering

- [Domain index](PAPERFORGE_ATLAS/README.md)
- [Architecture](PAPERFORGE_ATLAS/ARCHITECTURE.md)
- [Domain taxonomy](PAPERFORGE_ATLAS/DOMAIN_TAXONOMY.md)
- [Paper and fiber engineering](PAPERFORGE_ATLAS/PAPER_AND_FIBER_ENGINEERING.md)
- [Printing process engineering](PAPERFORGE_ATLAS/PRINTING_PROCESS_ENGINEERING.md)
- [Color and ink engineering](PAPERFORGE_ATLAS/COLOR_AND_INK_ENGINEERING.md)
- [Prepress, postpress and production](PAPERFORGE_ATLAS/PREPRESS_POSTPRESS_PRODUCTION.md)
- [Testing, metrology and HSE](PAPERFORGE_ATLAS/TESTING_METROLOGY_HSE.md)
- [Research register](PAPERFORGE_ATLAS/RESEARCH_REGISTER.md)
- [Open-source software and equipment](PAPERFORGE_ATLAS/OPEN_SOURCE_EQUIPMENT.md)
- [Product engineering and commercialization](PAPERFORGE_ATLAS/PRODUCT_AND_COMMERCIALIZATION.md)
- [Workplan](PAPERFORGE_ATLAS/WORKPLAN.md)

## Knowledge Intelligence Architecture

- [Knowledge Intelligence Architecture](../architecture/knowledge-intelligence/README.md)
- [Data and Interface Contracts](../architecture/knowledge-intelligence/DATA_CONTRACTS.md)
- [Implementation and Validation Plan](../architecture/knowledge-intelligence/IMPLEMENTATION_PLAN.md)
- [System Map](../architecture/knowledge-intelligence/SYSTEM_MAP.mmd)

**Status:** PROPOSED architecture and delivery plan. Forest/graph/vector projections and interpretation pipeline are not thereby implemented.

## EKTA Universe — Federated Ecosystem Operating Model

- [EKTA Universe — operating model and product purpose](EKTA_UNIVERSE/README.md)
- [Federated technical architecture](EKTA_UNIVERSE/ARCHITECTURE.md)
- [Knowledge addressing, search, forest and graph navigation](EKTA_UNIVERSE/NAVIGATION_AND_ADDRESSING.md)
- [Roadmap, maturity model and release gates](EKTA_UNIVERSE/ROADMAP_AND_MATURITY.md)
- [System architecture map (Mermaid)](EKTA_UNIVERSE/SYSTEM_MAP.mmd)

**Status:** additive target architecture and delivery contract. These documents connect existing subsystems; they do not claim that every proposed integration, agent runtime, semantic search, multi-user service, or hardware operation is implemented.

## Instagram Content Intelligence (ICI)

برای ثبت لینک Instagram، دریافت کنترل‌شده رسانه‌های پست و Reel، نگهداری محلی فایل‌ها و اتصال Agentهای چندوجهی از [راهنمای ICI](../projects/instagram-content-intelligence/README.md) شروع کنید. این قابلیت شامل CLI، MCP محلی و Agent Skill است. اتصال خودکار ChatGPT راه دور به فایل‌های محلی بدون MCP host امن و قابل‌دسترسی تضمین نمی‌شود.

## EKTA Social Platform Connectors (ESPC)

برای اتصال برنامه‌ای به Telegram Bot API و Instagram Graph API از [راهنمای ESPC](../projects/social-platform-connectors/README.md) شروع کنید.

| هدف | سند |
|---|---|
| معماری TGC و IGC | [Architecture](../projects/social-platform-connectors/ARCHITECTURE.md) |
| مدیریت اعتبارنامه و سیاست تأیید | [Security](../projects/social-platform-connectors/SECURITY.md) |
| نصب و استفاده کاربر | [User Guide](../projects/social-platform-connectors/USER_GUIDE.md) |
| قابلیت‌های نسخه و محدودیت API | [Capability Matrix](../projects/social-platform-connectors/CAPABILITY_MATRIX.md) |
| عملیات و عیب‌یابی | [Operations](../projects/social-platform-connectors/OPERATIONS.md) |

**وضعیت نسخه 0.3.0:** کانکتورهای Telegram و Instagram، Vault رمزنگاری‌شده AES-256-GCM، Approval Ledger یک‌بارمصرف و هسته OAuth برای Instagram Business Login اضافه شده‌اند. OAuth شامل state یک‌بارمصرف، تبادل authorization code، دریافت توکن بلندمدت و refresh دستی است. میزبانی callback و رابط مرورگر با برنامه میزبان است و در ESPC پیاده‌سازی نشده است. ارسال پیام Telegram به مجوز متصل به حساب، گیرنده و محتوای دقیق نیاز دارد. Instagram همچنان فقط خواندنی است. انتشار محتوا، Webhook، MCP و REST service هنوز پیاده‌سازی نشده‌اند. آزمون واقعی حساب‌های ارائه‌دهنده NOT RUN است؛ اجرای CI نیز PASS نشده و نیازمند بررسی GitHub Actions است.


## Telegram Connector 0.1

برای اتصال محلی EKTA به Telegram Bot API، دریافت Updateها و ارسال پیام با قفل تأیید صریح:

- [معماری، مرزهای امنیتی و وضعیت قابلیت‌ها](integrations/TELEGRAM_CONNECTOR/README.md)
- [راهنمای فارسی نصب و استفاده در Termux](integrations/TELEGRAM_CONNECTOR/USER_GUIDE.md)

توکن فقط از متغیر محیطی خوانده می‌شود؛ هرگز آن را در مخزن یا گزارش‌ها ذخیره نکنید. اتصال زنده تا زمان پیکربندی امن توکن توسط کاربر اجرا نشده است.


## Application generation and packaging

- [UAPGE — Universal Application Packaging & Generation Engine](UAPGE/README.md): cross-platform project intake, pack contracts, target compatibility, security and distribution.
- [UAPGE implementation plan](UAPGE/IMPLEMENTATION_PLAN.md): phased implementation and verification gates.


## دریافت و تحلیل محتوای Instagram از Android

برای ثبت لینک‌های Instagram از Android Share Sheet و آرشیو محلی، از [راهنمای Instagram Content Intelligence](../projects/instagram-content-intelligence/README.md) و [راهنمای عملیاتی Android Share Target](../projects/instagram-content-intelligence/USER_GUIDE.md) استفاده کنید. این قابلیت فقط URL را ثبت می‌کند؛ دریافت رسانه مرحله جداگانه و نیازمند تأیید است.


## پروژه‌های مهندسی متصل

| پروژه | محدوده | مسیر |
|---|---|---|
| 3DCAP | برداشت چندنمایی Android، Capture Passport، اعتبارسنجی Dataset و تحویل به COLMAP | `integrations/3dcap` · [راهنمای اتصال](integrations/3DCAP_INTEGRATION.md) · [Crosswalk](integrations/3DCAP_KNOWLEDGE_CROSSWALK.md) · [Evidence](integrations/3DCAP_EVIDENCE_REGISTER.md) |

برای دریافت سورس متصل، دستور `git submodule update --init --recursive` را اجرا کنید. وضعیت مجوز، شواهد و محدودیت‌های هر پروژه را در پرونده ممیزی آن بررسی کنید.


## Robotics & Intelligent Manufacturing Factory (RIMF)

- [Domain index and scope](ROBOTICS_MANUFACTURING_FACTORY/README.md)
- [System architecture](ROBOTICS_MANUFACTURING_FACTORY/ARCHITECTURE.md)
- [Engineering knowledge atlas](ROBOTICS_MANUFACTURING_FACTORY/KNOWLEDGE_ATLAS.md)
- [Robot and manufacturing component catalog](ROBOTICS_MANUFACTURING_FACTORY/COMPONENT_CATALOG.md)
- [AI processing engines](ROBOTICS_MANUFACTURING_FACTORY/AI_PROCESSING_ENGINES.md)
- [Lifecycle workflows](ROBOTICS_MANUFACTURING_FACTORY/WORKFLOWS.md)
- [Safety and verification](ROBOTICS_MANUFACTURING_FACTORY/SAFETY_AND_VERIFICATION.md)
- [Implementation roadmap](ROBOTICS_MANUFACTURING_FACTORY/ROADMAP.md)
- [Engine registry](../orchestration/robotics_engines.yml)

**Implementation boundary:** a validated-by-schema declarative catalog and deny-by-default plan-only engine registry/coordinator have been added. Model inference adapters, CAD/CAE/simulation integrations and physical device operations remain NOT_IMPLEMENTED / NOT_RUN.


## Robotics & Intelligent Manufacturing Factory (RIMF)

- [Domain index and scope](ROBOTICS_MANUFACTURING_FACTORY/README.md)
- [System architecture](ROBOTICS_MANUFACTURING_FACTORY/ARCHITECTURE.md)
- [Engineering knowledge atlas](ROBOTICS_MANUFACTURING_FACTORY/KNOWLEDGE_ATLAS.md)
- [Robot and manufacturing component catalog](ROBOTICS_MANUFACTURING_FACTORY/COMPONENT_CATALOG.md)
- [AI processing engines](ROBOTICS_MANUFACTURING_FACTORY/AI_PROCESSING_ENGINES.md)
- [Lifecycle workflows](ROBOTICS_MANUFACTURING_FACTORY/WORKFLOWS.md)
- [Safety and verification](ROBOTICS_MANUFACTURING_FACTORY/SAFETY_AND_VERIFICATION.md)
- [Implementation roadmap](ROBOTICS_MANUFACTURING_FACTORY/ROADMAP.md)
- [Engine registry](../orchestration/robotics_engines.yml)

**Implementation boundary:** a declarative engine catalog and deny-by-default plan-only engine registry/coordinator have been added. Model inference adapters, CAD/CAE/simulation integrations and physical device operations remain NOT_IMPLEMENTED / NOT_RUN.


## Content Operations & Distribution Ecosystem (CODE)

- [CODE overview and subsystem boundaries](CONTENT_OPERATIONS/README.md)
- [System architecture](CONTENT_OPERATIONS/ARCHITECTURE.md)
- [Product and service catalog](CONTENT_OPERATIONS/PRODUCT_SERVICE_CATALOG.md)
- [Channel adapter contract](CONTENT_OPERATIONS/CHANNEL_ADAPTER_CONTRACT.md)
- [Content lifecycle and workflows](CONTENT_OPERATIONS/CONTENT_LIFECYCLE.md)
- [Data model](CONTENT_OPERATIONS/DATA_MODEL.md)
- [Commercial model](CONTENT_OPERATIONS/COMMERCIAL_MODEL.md)
- [Roadmap and acceptance](CONTENT_OPERATIONS/ROADMAP_AND_ACCEPTANCE.md)

CODE composes JARYAN Creative Studio, ESPC, ICI, EKTA Agent Ecosystem and Plugin Orchestration. It does not replace their ownership or imply that new distribution runtime capabilities are implemented.


## امنیت و گزارش آسیب‌پذیری

- [سیاست امنیتی و گزارش خصوصی آسیب‌پذیری](../SECURITY.md)
- [ممیزی تکمیل مخزن و موانع باقی‌مانده — 2026-12-15](audits/EKTA_COMPLETION_SWEEP_2026-12-15.md)


## مفاهیم پایه مهندسی نرم‌افزار، سیستم‌عامل و زیرساخت

- [سری مستقل مفاهیم مهندسی بازنویسی‌شده](CONCEPT_SERIES_INDEPENDENT_REBUILD_2026-12-15.md) — ۱۵ مدخل تازه‌نویسی‌شده با شناسه‌های مستقل و منابع مشخص. این مدخل‌ها جایگزین بایت‌به‌بایت آرشیو گمشده نیستند و وضعیت بازیابی آرشیو اصلی در issue #214 جداگانه باقی می‌ماند.


## Artifact Engineering & Delivery System (AEDS)

- [Artifact Atlas and navigation](ARTIFACT_ATLAS/README.md)
- [Architecture and interfaces](ARTIFACT_ATLAS/01-ARCHITECTURE.md)
- [Formats and delivery profiles](ARTIFACT_ATLAS/02-FORMATS-AND-PROFILES.md)
- [Build, packaging and integration pipeline](ARTIFACT_ATLAS/03-PIPELINE-AND-INTEGRATION.md)
- [Implementation plan and acceptance matrix](ARTIFACT_ATLAS/04-IMPLEMENTATION-PLAN.md)
- [Delivery Control Plane](DELIVERY/README.md)

AEDS specifies output forms such as singleton HTML, static web, PWA, source bundle, portable directory/archive, platform installers, Android packages, containers, model packs, knowledge packs and engineering dossiers. Atlas entries are specifications, not proof of an implemented builder or installer. See the adapter status and evidence before using a delivery capability.


## Application Atlas

- [Application Atlas — English index](APP_ATLAS/README.md)
- [راهنمای فارسی اطلس اپلیکیشن‌ها](APP_ATLAS/README.fa.md)
- [Mobile AI application ecosystem audit](APP_ATLAS/MOBILE_AI_APP_ECOSYSTEM_AUDIT_2026-12-19.md)

The Application Atlas owns app identity, evidence, technical dossiers and ecosystem audits. System-level AI architecture remains in the AI Systems Engineering Atlas.


## میزکار چیستی، چرایی و چگونگی

برای تبدیل ایده یا مسئله به پرونده‌ای ساخت‌یافته با پنج مرحله چیستی، چرایی، چگونگی، اثبات و تحویل، از [راهنمای What-Why-How Studio](WHAT_WHY_HOW_STUDIO/README.md) و [رابط مستقل محلی](../apps/what-why-how-studio/index.html) استفاده کنید. پیش‌نویس‌ها در مرورگر محلی ذخیره و با JSON جابه‌جا می‌شوند؛ انتشار canonical یا همگام‌سازی ابری در این نسخه وجود ندارد.

## معماری یکپارچه مخزن

| هدف | سند |
|---|---|
| درک معماری کلان و اتصال زیرسامانه‌ها | [Unified Architecture](UNIFIED_ARCHITECTURE.md) |
| مشاهده نقشه ماشین‌خوان ساختار و مالکیت مسیرها | [Repository Integration Map](REPOSITORY_INTEGRATION_MAP.yml) |
| فهم محدوده واقعی جست‌وجو و گراف | [Repository Coverage](REPOSITORY_COVERAGE.md) |
| قواعد کار ایمن عامل‌ها و مشارکت‌کنندگان | [AGENTS.md](../AGENTS.md) |

## مسیر پیشنهادی

| هدف | سند |
|---|---|
| شناخت چیستی، چرایی و معماری محصول | [معرفی جامع پروژه](PROJECT_OVERVIEW.md) |
| شناخت نیازمندی‌ها و آماده‌سازی پیش از نصب | [User Setup](USER_SETUP.md) |
| نصب روی Windows، Linux و macOS | [User Installation](USER_INSTALLATION.md) |
| کار با رابط، جست‌وجو، فیلتر و شناسنامه‌ها | [User Manual](USER_MANUAL.md) |
| استفاده از میزکار شش‌گانه، ورود مرحله‌ای، پیش‌نویس و پشتیبان | [Workspace Guide](WORKSPACE_GUIDE.md) |
| مرزهای امنیتی و جداسازی داده‌ها | [Security & Staging Model](SECURITY_AND_STAGING_MODEL.md) |
| انواع ورودی و روش افزودن دانش | [Input Guide](INPUT_GUIDE.md) |
| استقلال از چت و بازیابی پروژه | [Independence & Recovery](INDEPENDENCE_AND_RECOVERY.md) |
| رفع خطاهای رایج | [Troubleshooting](TROUBLESHOOTING.md) |
| ادامه توسعه توسط انسان یا AI Agent | [Agent Onboarding](AGENT_ONBOARDING.md) |

## وضعیت قابلیت‌ها در Runtime 0.2 + Workspace 0.4

| قابلیت | وضعیت |
|---|---|
| اجرای محلی Python | پیاده‌سازی شده |
| رابط فارسی و RTL | پیاده‌سازی شده |
| جست‌وجوی واژگانی در مفاهیم و اسناد منتخب | پیاده‌سازی شده |
| عبارت دقیق، هشتگ و فیلترهای فیلدی | پیاده‌سازی شده |
| فیلتر قلمرو، حوزه، لایه، نوع، وضعیت و نوع نتیجه | پیاده‌سازی شده |
| مشاهده جزئیات مفهوم و سند | پیاده‌سازی شده |
| API کاوشگر خواندنی و OpenAPI | پیاده‌سازی شده |
| API میزکار برای staging/draft/backup | پیاده‌سازی شده؛ بدون نوشتن canonical |
| خروجی JSON گراف | پیاده‌سازی شده؛ پوشش روابط ناقص است |
| Import متنی Markdown/YAML/JSON به ناحیه staging با سقف ۱ MiB | پیاده‌سازی شده؛ بدون نوشتن canonical |
| ویرایشگر پیش‌نویس جدا از canonical | پیاده‌سازی شده؛ انتشار دستی است |
| جست‌وجوی معنایی یا AI | وجود ندارد |
| ورود مستقیم PDF، Word، تصویر، صوت یا ویدئو | وجود ندارد |
| حساب کاربری، فضای ابری و همگام‌سازی چندکاربره | وجود ندارد |
| خودآزمایی و راه‌اندازی اولیه | پیاده‌سازی شده |
| پشتیبان ZIP و پیش‌نمایش بازیابی | پیاده‌سازی شده؛ بازیابی خودکار وجود ندارد |
| مرکز مستندات Markdown | پیاده‌سازی شده |
| نصب‌کننده یک‌کلیکی یا APK | وجود ندارد |

## قراردادهای مهم

- مخزن Git منبع اصلی و قابل بازیابی پروژه است.
- کاوشگر نسخه 0.2 خواندنی است؛ Workspace 0.4 امکان Import staging و Draft محلی دارد، اما canonical را مستقیماً تغییر نمی‌دهد.
- جست‌وجو واژگانی و قطعی است، نه معنایی.
- فقط مسیرهای تعریف‌شده در کد ایندکس می‌شوند؛ کل دیسک اسکن نمی‌شود.
- مجوز مخزن هنوز تعیین نشده است؛ عمومی بودن مخزن به معنی مجوز بازاستفاده نیست.
- قابلیت‌های Roadmap را قابلیت موجود تلقی نکنید.

## نگهداری مستندات

نسخه محصول و نسخه مستندات مستقل‌اند. هر انتشار باید CHANGELOG، فهرست مستندات، راهنمای نصب/کاربری در صورت تغییر رفتار، Context Continuity و آزمون‌های مرتبط را به‌روز کند.

اگر رفتار نسخه نصب‌شده با این راهنما متفاوت است، ابتدا Commit یا نسخه نصب‌شده را مشخص و مستندات همان نسخه را بررسی کنید.

## شناسایی قطعات الکترونیکی و نیمه‌رسانا

- [EID — منشور و راهنمای شناسایی قطعات](../encyclopedia/electronics/eid/README.md)
- [EID — میزکار تعاملی محلی](../runtime/web/eid.html)؛ در اجرای Runtime از مسیر `/eid` در دسترس است.
- [پرونده نمونه 7N60C](../encyclopedia/electronics/eid/cases/EID-CASE-0001-7N60C.md)؛ وضعیت هویت همچنان AMBIGUOUS است.
- [اطلس نیمه‌رسانا، پردازنده و میکروکنترلر](semiconductor-atlas/README.md)
- [کاتالوگ نمونه قطعات مستند](semiconductor-atlas/15_REPRESENTATIVE_DEVICE_CATALOG.md)
- [کاتالوگ توسعه‌یافته قطعات](semiconductor-atlas/16_EXTENDED_COMPONENT_CATALOG.md)

## میزکار محاسبات هندسی و مهندسی CESA

- [ورود به CESA Workbench](../runtime/web/cesa.html)؛ در اجرای محلی Runtime از مسیر `/cesa` قابل دسترسی است.
- ابزارهای نسخهٔ اولیه: بردارهای سه‌بعدی، تبدیل واحد، تبدیل مختصات ۴×۴، منحنی Bézier، تقاطع پرتو و صفحه و تحلیل طیف DFT برای سیگنال کوتاه.
- محاسبات این محیط در مرورگر انجام می‌شود و به Runtime یا داده‌های canonical چیزی نمی‌نویسد.

## اطلس‌ها و محیط‌های مهندسی تکمیلی

| هدف | سند |
|---|---|
| مدل ریاضی، اشیای ریاضی و چارچوب مختصات | [MUA Architecture](MATHEMATICAL_UNIVERSE/ARCHITECTURE.md) |
| زبان مدل‌سازی بصری مهندسی | [VEL](../projects/vel/README.md) |
| اطلس ساختار و ابعاد | [USDO](USDO_INDEX.md) |
| مدیریت و اولویت‌بندی جریان‌های توسعه | [Orchestration](ORCHESTRATION/ACTIVE_WORKSTREAMS.md) |
| سازمان‌دهی دانش و مستندات مهندسی | [Engineering Knowledge Organization](ENGINEERING_KNOWLEDGE_ORGANIZATION.md) |
| مدیریت اسناد و تداوم مستقل از چت | [UPDS](INTEGRATION/UPDS_INTEGRATION_INDEX.md) |
| مهندسی همکاری و کار تیمی | [Collaboration Engineering](../encyclopedia/methods/EKTA-MTH-000001-collaboration-engineering.md) |
| پژوهش و ورود مستندات رسمی GitHub | [GitHub Docs Integration](GITHUB_DOCS_INTEGRATION.md) |

این مجموعه‌ها مکمل معماری موجود هستند؛ وضعیت PROPOSED یا محدودیت هر زیرسامانه را در سند اختصاصی آن بررسی کنید.

## JARYAN Android Forge

- [Android Forge — Documentation Index](ANDROID_FORGE/README.md)
- [Project Charter](ANDROID_FORGE/PROJECT_CHARTER.md)
- [Architecture](ANDROID_FORGE/ARCHITECTURE.md)
- [Engine Adapter Contract](ANDROID_FORGE/ENGINE_CONTRACT.md)
- [V0.1 Implementation Plan](ANDROID_FORGE/V0.1_IMPLEMENTATION_PLAN.md)
- [Local Setup and Operations](ANDROID_FORGE/LOCAL_SETUP.md)
- [ADR-0001 — Local-first Multi-engine](ANDROID_FORGE/ADR-0001-LOCAL-MULTI-ENGINE.md)
- [Project Manifest Schema](../schemas/android-forge-project.schema.json)

**Status:** V0.1 foundation documentation and schema added. CLI, adapters, local builds and APK/AAB generation are not yet implemented.

## PAPERFORGE ATLAS — Paper, Printing, Color and Surface Engineering

- [Domain index](PAPERFORGE_ATLAS/README.md)
- [Architecture](PAPERFORGE_ATLAS/ARCHITECTURE.md)
- [Domain taxonomy](PAPERFORGE_ATLAS/DOMAIN_TAXONOMY.md)
- [Paper and fiber engineering](PAPERFORGE_ATLAS/PAPER_AND_FIBER_ENGINEERING.md)
- [Printing process engineering](PAPERFORGE_ATLAS/PRINTING_PROCESS_ENGINEERING.md)
- [Color and ink engineering](PAPERFORGE_ATLAS/COLOR_AND_INK_ENGINEERING.md)
- [Prepress, postpress and production](PAPERFORGE_ATLAS/PREPRESS_POSTPRESS_PRODUCTION.md)
- [Testing, metrology and HSE](PAPERFORGE_ATLAS/TESTING_METROLOGY_HSE.md)
- [Research register](PAPERFORGE_ATLAS/RESEARCH_REGISTER.md)
- [Open-source software and equipment](PAPERFORGE_ATLAS/OPEN_SOURCE_EQUIPMENT.md)
- [Product engineering and commercialization](PAPERFORGE_ATLAS/PRODUCT_AND_COMMERCIALIZATION.md)
- [Workplan](PAPERFORGE_ATLAS/WORKPLAN.md)

## Knowledge Intelligence Architecture

- [Knowledge Intelligence Architecture](../architecture/knowledge-intelligence/README.md)
- [Data and Interface Contracts](../architecture/knowledge-intelligence/DATA_CONTRACTS.md)
- [Implementation and Validation Plan](../architecture/knowledge-intelligence/IMPLEMENTATION_PLAN.md)
- [System Map](../architecture/knowledge-intelligence/SYSTEM_MAP.mmd)

**Status:** PROPOSED architecture and delivery plan. Forest/graph/vector projections and interpretation pipeline are not thereby implemented.

## EKTA Universe — Federated Ecosystem Operating Model

- [EKTA Universe — operating model and product purpose](EKTA_UNIVERSE/README.md)
- [Federated technical architecture](EKTA_UNIVERSE/ARCHITECTURE.md)
- [Knowledge addressing, search, forest and graph navigation](EKTA_UNIVERSE/NAVIGATION_AND_ADDRESSING.md)
- [Roadmap, maturity model and release gates](EKTA_UNIVERSE/ROADMAP_AND_MATURITY.md)
- [System architecture map (Mermaid)](EKTA_UNIVERSE/SYSTEM_MAP.mmd)

**Status:** additive target architecture and delivery contract. These documents connect existing subsystems; they do not claim that every proposed integration, agent runtime, semantic search, multi-user service, or hardware operation is implemented.

## Instagram Content Intelligence (ICI)

برای ثبت لینک Instagram، دریافت کنترل‌شده رسانه‌های پست و Reel، نگهداری محلی فایل‌ها و اتصال Agentهای چندوجهی از [راهنمای ICI](../projects/instagram-content-intelligence/README.md) شروع کنید. این قابلیت شامل CLI، MCP محلی و Agent Skill است. اتصال خودکار ChatGPT راه دور به فایل‌های محلی بدون MCP host امن و قابل‌دسترسی تضمین نمی‌شود.

## EKTA Social Platform Connectors (ESPC)

برای اتصال برنامه‌ای به Telegram Bot API و Instagram Graph API از [راهنمای ESPC](../projects/social-platform-connectors/README.md) شروع کنید.

| هدف | سند |
|---|---|
| معماری TGC و IGC | [Architecture](../projects/social-platform-connectors/ARCHITECTURE.md) |
| مدیریت اعتبارنامه و سیاست تأیید | [Security](../projects/social-platform-connectors/SECURITY.md) |
| نصب و استفاده کاربر | [User Guide](../projects/social-platform-connectors/USER_GUIDE.md) |
| قابلیت‌های نسخه و محدودیت API | [Capability Matrix](../projects/social-platform-connectors/CAPABILITY_MATRIX.md) |
| عملیات و عیب‌یابی | [Operations](../projects/social-platform-connectors/OPERATIONS.md) |

**وضعیت نسخه 0.3.0:** کانکتورهای Telegram و Instagram، Vault رمزنگاری‌شده AES-256-GCM، Approval Ledger یک‌بارمصرف و هسته OAuth برای Instagram Business Login اضافه شده‌اند. OAuth شامل state یک‌بارمصرف، تبادل authorization code، دریافت توکن بلندمدت و refresh دستی است. میزبانی callback و رابط مرورگر با برنامه میزبان است و در ESPC پیاده‌سازی نشده است. ارسال پیام Telegram به مجوز متصل به حساب، گیرنده و محتوای دقیق نیاز دارد. Instagram همچنان فقط خواندنی است. انتشار محتوا، Webhook، MCP و REST service هنوز پیاده‌سازی نشده‌اند. آزمون واقعی حساب‌های ارائه‌دهنده NOT RUN است؛ اجرای CI نیز PASS نشده و نیازمند بررسی GitHub Actions است.


## Telegram Connector 0.1

برای اتصال محلی EKTA به Telegram Bot API، دریافت Updateها و ارسال پیام با قفل تأیید صریح:

- [معماری، مرزهای امنیتی و وضعیت قابلیت‌ها](integrations/TELEGRAM_CONNECTOR/README.md)
- [راهنمای فارسی نصب و استفاده در Termux](integrations/TELEGRAM_CONNECTOR/USER_GUIDE.md)

توکن فقط از متغیر محیطی خوانده می‌شود؛ هرگز آن را در مخزن یا گزارش‌ها ذخیره نکنید. اتصال زنده تا زمان پیکربندی امن توکن توسط کاربر اجرا نشده است.


## Application generation and packaging

- [UAPGE — Universal Application Packaging & Generation Engine](UAPGE/README.md): cross-platform project intake, pack contracts, target compatibility, security and distribution.
- [UAPGE implementation plan](UAPGE/IMPLEMENTATION_PLAN.md): phased implementation and verification gates.


## دریافت و تحلیل محتوای Instagram از Android

برای ثبت لینک‌های Instagram از Android Share Sheet و آرشیو محلی، از [راهنمای Instagram Content Intelligence](../projects/instagram-content-intelligence/README.md) و [راهنمای عملیاتی Android Share Target](../projects/instagram-content-intelligence/USER_GUIDE.md) استفاده کنید. این قابلیت فقط URL را ثبت می‌کند؛ دریافت رسانه مرحله جداگانه و نیازمند تأیید است.


## پروژه‌های مهندسی متصل

| پروژه | محدوده | مسیر |
|---|---|---|
| 3DCAP | برداشت چندنمایی Android، Capture Passport، اعتبارسنجی Dataset و تحویل به COLMAP | `integrations/3dcap` · [راهنمای اتصال](integrations/3DCAP_INTEGRATION.md) · [Crosswalk](integrations/3DCAP_KNOWLEDGE_CROSSWALK.md) · [Evidence](integrations/3DCAP_EVIDENCE_REGISTER.md) |

برای دریافت سورس متصل، دستور `git submodule update --init --recursive` را اجرا کنید. وضعیت مجوز، شواهد و محدودیت‌های هر پروژه را در پرونده ممیزی آن بررسی کنید.


## Robotics & Intelligent Manufacturing Factory (RIMF)

- [Domain index and scope](ROBOTICS_MANUFACTURING_FACTORY/README.md)
- [System architecture](ROBOTICS_MANUFACTURING_FACTORY/ARCHITECTURE.md)
- [Engineering knowledge atlas](ROBOTICS_MANUFACTURING_FACTORY/KNOWLEDGE_ATLAS.md)
- [Robot and manufacturing component catalog](ROBOTICS_MANUFACTURING_FACTORY/COMPONENT_CATALOG.md)
- [AI processing engines](ROBOTICS_MANUFACTURING_FACTORY/AI_PROCESSING_ENGINES.md)
- [Lifecycle workflows](ROBOTICS_MANUFACTURING_FACTORY/WORKFLOWS.md)
- [Safety and verification](ROBOTICS_MANUFACTURING_FACTORY/SAFETY_AND_VERIFICATION.md)
- [Implementation roadmap](ROBOTICS_MANUFACTURING_FACTORY/ROADMAP.md)
- [Engine registry](../orchestration/robotics_engines.yml)

**Implementation boundary:** a validated-by-schema declarative catalog and deny-by-default plan-only engine registry/coordinator have been added. Model inference adapters, CAD/CAE/simulation integrations and physical device operations remain NOT_IMPLEMENTED / NOT_RUN.


## Robotics & Intelligent Manufacturing Factory (RIMF)

- [Domain index and scope](ROBOTICS_MANUFACTURING_FACTORY/README.md)
- [System architecture](ROBOTICS_MANUFACTURING_FACTORY/ARCHITECTURE.md)
- [Engineering knowledge atlas](ROBOTICS_MANUFACTURING_FACTORY/KNOWLEDGE_ATLAS.md)
- [Robot and manufacturing component catalog](ROBOTICS_MANUFACTURING_FACTORY/COMPONENT_CATALOG.md)
- [AI processing engines](ROBOTICS_MANUFACTURING_FACTORY/AI_PROCESSING_ENGINES.md)
- [Lifecycle workflows](ROBOTICS_MANUFACTURING_FACTORY/WORKFLOWS.md)
- [Safety and verification](ROBOTICS_MANUFACTURING_FACTORY/SAFETY_AND_VERIFICATION.md)
- [Implementation roadmap](ROBOTICS_MANUFACTURING_FACTORY/ROADMAP.md)
- [Engine registry](../orchestration/robotics_engines.yml)

**Implementation boundary:** a declarative engine catalog and deny-by-default plan-only engine registry/coordinator have been added. Model inference adapters, CAD/CAE/simulation integrations and physical device operations remain NOT_IMPLEMENTED / NOT_RUN.


## Content Operations & Distribution Ecosystem (CODE)

- [CODE overview and subsystem boundaries](CONTENT_OPERATIONS/README.md)
- [System architecture](CONTENT_OPERATIONS/ARCHITECTURE.md)
- [Product and service catalog](CONTENT_OPERATIONS/PRODUCT_SERVICE_CATALOG.md)
- [Channel adapter contract](CONTENT_OPERATIONS/CHANNEL_ADAPTER_CONTRACT.md)
- [Content lifecycle and workflows](CONTENT_OPERATIONS/CONTENT_LIFECYCLE.md)
- [Data model](CONTENT_OPERATIONS/DATA_MODEL.md)
- [Commercial model](CONTENT_OPERATIONS/COMMERCIAL_MODEL.md)
- [Roadmap and acceptance](CONTENT_OPERATIONS/ROADMAP_AND_ACCEPTANCE.md)

CODE composes JARYAN Creative Studio, ESPC, ICI, EKTA Agent Ecosystem and Plugin Orchestration. It does not replace their ownership or imply that new distribution runtime capabilities are implemented.


## امنیت و گزارش آسیب‌پذیری

- [سیاست امنیتی و گزارش خصوصی آسیب‌پذیری](../SECURITY.md)
- [ممیزی تکمیل مخزن و موانع باقی‌مانده — 2026-12-15](audits/EKTA_COMPLETION_SWEEP_2026-12-15.md)


## مفاهیم پایه مهندسی نرم‌افزار، سیستم‌عامل و زیرساخت

- [سری مستقل مفاهیم مهندسی بازنویسی‌شده](CONCEPT_SERIES_INDEPENDENT_REBUILD_2026-12-15.md) — ۱۵ مدخل تازه‌نویسی‌شده با شناسه‌های مستقل و منابع مشخص. این مدخل‌ها جایگزین بایت‌به‌بایت آرشیو گمشده نیستند و وضعیت بازیابی آرشیو اصلی در issue #214 جداگانه باقی می‌ماند.


## Artifact Engineering & Delivery System (AEDS)

- [Artifact Atlas and navigation](ARTIFACT_ATLAS/README.md)
- [Architecture and interfaces](ARTIFACT_ATLAS/01-ARCHITECTURE.md)
- [Formats and delivery profiles](ARTIFACT_ATLAS/02-FORMATS-AND-PROFILES.md)
- [Build, packaging and integration pipeline](ARTIFACT_ATLAS/03-PIPELINE-AND-INTEGRATION.md)
- [Implementation plan and acceptance matrix](ARTIFACT_ATLAS/04-IMPLEMENTATION-PLAN.md)
- [Delivery Control Plane](DELIVERY/README.md)

AEDS specifies output forms such as singleton HTML, static web, PWA, source bundle, portable directory/archive, platform installers, Android packages, containers, model packs, knowledge packs and engineering dossiers. Atlas entries are specifications, not proof of an implemented builder or installer. See the adapter status and evidence before using a delivery capability.


## Application Atlas

- [Application Atlas — English index](APP_ATLAS/README.md)
- [راهنمای فارسی اطلس اپلیکیشن‌ها](APP_ATLAS/README.fa.md)
- [Mobile AI application ecosystem audit](APP_ATLAS/MOBILE_AI_APP_ECOSYSTEM_AUDIT_2026-12-19.md)

The Application Atlas owns app identity, evidence, technical dossiers and ecosystem audits. System-level AI architecture remains in the AI Systems Engineering Atlas.
