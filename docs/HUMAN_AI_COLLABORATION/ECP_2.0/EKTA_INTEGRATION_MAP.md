# نقشه اتصال ECP 2.0 به EKTA

## اصل معماری

ECP 2.0 یک لایه هماهنگ‌کننده روش کار است؛ مالک هیچ رجیستری، agent runtime، permission engine یا memory store موازی نمی‌شود. هر حوزه از مرجع canonical فعلی استفاده می‌کند.

| مسئولیت | مرجع موجود | اتصال ECP |
|---|---|---|
| همکاری انسان–AI | `docs/HUMAN_AI_COLLABORATION/` | ECP 2.0 specialization |
| روش عمومی همکاری | `encyclopedia/methods/EKTA-MTH-000001-collaboration-engineering.md` | ارجاع مفهومی |
| عامل‌ها و نقش‌ها | `docs/AGENT_ECOSYSTEM/`, `orchestration/agents.yml` | routing؛ بدون رجیستری جدید |
| قرارداد اجرای عامل | `docs/EKTA_AGENT_SYSTEM.md` | task boundary و authority |
| استاندارد مهارت | `docs/AGENT_SKILLS_STANDARD/` | بسته‌بندی Skill |
| هماهنگی افزونه‌ها | `docs/PLUGIN_ORCHESTRATION/` | capability routing |
| گردش کار موازی | `docs/ORCHESTRATION/`, `orchestration/WORKSTREAMS.yml` | dependency و handoff |
| حافظه و زمینه | `docs/HUMAN_AI_COLLABORATION/04_MEMORY_CONTEXT_GOVERNANCE.md`, DARBAST و UPDS | context lineage |
| شواهد و ردیابی | `docs/QUALITY_AND_EVIDENCE.md`, `docs/TRACEABILITY_MODEL.md` | evidence contract |
| استمرار پروژه | `docs/PROJECT_CONTINUITY/`, `docs/CONTEXT_CONTINUITY.md` | session handoff |
| تجاری‌سازی | `docs/COMMERCIALIZATION/` | product/business assessment |


## اصطلاح‌شناسی و جلوگیری از تداخل شناسه

ECP در این بسته به معنی Engineering Collaboration Protocol است. زیرپروژه موجود ECPS به معنی Engineering Coordinate & Projection System است و مسئول فدراسیون مدل‌های UMSF/MUA/VEL/VES و projection manifest است. این دو از نظر دامنه، مالکیت و قرارداد مستقل‌اند؛ ECPS موتور همکاری یا permission runtime نیست و نباید به‌عنوان زیرساخت اجرای ECP معرفی شود.

## مسیر ادغام

1. این بسته به‌صورت additive در کنار اسناد HAIC اضافه می‌شود.
2. Agent Skill فقط روش اجرا را راهنمایی می‌کند؛ frontmatter یا متن skill مجوز ابزار ایجاد نمی‌کند.
3. schema درخواست در مرحله اول قرارداد پیشنهادی مستقل است؛ جایگزین schemaهای موجود نیست.
4. هر اتصال runtime یا تغییر schema موجود نیازمند مالک، ADR، تست و بازبینی امنیتی است.
5. هر capability جدید باید در مرجع canonical خودش ثبت شود.
6. وضعیت اجرا و اعتبارسنجی فقط با شواهد دقیق ارتقا می‌یابد.

## موارد خارج از دامنه این تغییر

- ساخت agent runtime خودمختار؛
- تغییر مجوزهای حساب یا ابزارها؛
- اجرای خودکار skill در تمام محیط‌ها؛
- همگام‌سازی خودکار حافظه حساب با Git؛
- فعال‌سازی deploy/merge/publish؛
- تضمین کیفیت ۱۰۰ یا درآمد.

## وضعیت تکمیل شکاف‌ها

| شناسه | کار | وضعیت فعلی | شواهد/مسیر |
|---|---|---|---|
| ECP-GAP-01 | اعتبارسنجی schema در CI | IMPLEMENTED — awaiting exact-head workflow result | tools/validate_ecp.py و workflow validate.yml |
| ECP-GAP-02 | تست cold-start برای Skill | IMPLEMENTED — awaiting exact-head workflow result | tests/test_ecp_validation.py |
| ECP-GAP-03 | crosswalk قرارداد ECP با Agent Task | DOCUMENTED + automated status cross-check | WORK_PACKAGE_INTEGRATION.md و validator |
| ECP-GAP-04 | اتصال به onboarding | IMPLEMENTED in documentation navigation | HAIC README، Agent Ecosystem README و AGENTS.md |
| ECP-GAP-05 | پایلوت سنجش کیفیت و هزینه تعامل | BLOCKED — requires real task runs and independent scoring | BENCHMARK_PROTOCOL.md و benchmarks/ecp/scorecard.template.csv |

## محدودیت اجرایی باقی‌مانده

- Pure request-to-Agent-Task projection adapter: IMPLEMENTED در runtime/ekta_runtime/ecp_adapter.py؛ اجرای task، approval enforcement و tool invocation همچنان خارج از دامنه و غیرفعال است.
- Human-in-the-loop benchmark: NOT RUN؛ داده واقعی، evaluator مستقل و ثبت زمان/هزینه لازم است.
- Skill auto-discovery/execution: NOT ENABLED؛ فرمت بسته‌بندی و cold-start validation به معنی فعال‌سازی runtime نیست.
