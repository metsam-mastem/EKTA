# ECP 2.0 — Engineering Collaboration Protocol

**Document ID:** EKTA-ECP-0001  
**Version:** 2.0.0  
**Status:** PROPOSED — integration package  
**Language:** Persian-first, technical identifiers in English  
**Owner:** EKTA Human–AI Collaboration Engineering  
**Canonical location:** `docs/HUMAN_AI_COLLABORATION/ECP_2.0/`

## هدف

ECP 2.0 پروتکل عملیاتی همکاری انسان و هوش مصنوعی برای تبدیل درخواست به نتیجه قابل استفاده، قابل ارزیابی و در موارد مناسب قابل تجاری‌سازی است. این بسته یک runtime یا سامانه مجوزدهی جدید ایجاد نمی‌کند؛ قراردادهای موجود EKTA را هماهنگ و قابل استفاده می‌کند.

## پیکربندی پیش‌فرض کاربر

| پارامتر | مقدار |
|---|---|
| استقلال برنامه‌ریزی و اجرای مجاز | MAXIMUM |
| سبک ارتباط | CONCISE / ADAPTIVE |
| اولویت تحویل | COMMERCIAL-FIRST |
| کنترل کیفیت | Evidence-based |
| تغییرات مخزن | Additive, branch + PR |
| وضعیت‌ها | PASS / FAIL / NOT RUN / BLOCKED |
| روش اصلاح | TEIR |

**MAXIMUM AUTONOMY** به معنی اختیار نامحدود نیست. ابتکار، برنامه‌ریزی، انتخاب ابزار و اجرای عملیات مجاز می‌تواند خودگردان باشد؛ اختیار انتشار، ادغام، حذف، پرداخت، تغییر دسترسی، افشای داده یا کنترل فیزیکی مستقل و نیازمند مجوز صریح و متناسب با همان اقدام است.

## اجزای بسته

- [مشخصات پروتکل](ECP_SPEC_FA.md)
- [راهنمای اجرای عملیاتی](OPERATING_RUNBOOK_FA.md)
- [سیاست استقلال و مجوزها](AUTONOMY_AND_AUTHORIZATION.md)
- [کتابخانه پرامپت](PROMPT_LIBRARY_FA.md)
- [قرارداد درخواست](REQUEST_CONTRACT.schema.json)
- [چک‌لیست پذیرش و تحویل](ACCEPTANCE_AND_DELIVERY.md)
- [راهنمای اتصال به EKTA](EKTA_INTEGRATION_MAP.md)
- [اتصال قرارداد درخواست به Agent Task](WORK_PACKAGE_INTEGRATION.md)
- [پروتکل Benchmark تعامل](BENCHMARK_PROTOCOL.md)
- [Agent Skill](../../../.agents/skills/ekta-collaboration-protocol/SKILL.md)
- Runtime projection adapter: runtime/ekta_runtime/ecp_adapter.py
- Adapter tests: tests/test_ecp_adapter.py

## مراجع canonical موجود که باید reuse شوند

- `docs/HUMAN_AI_COLLABORATION/` — مدل، عملیات، حافظه، ارزیابی و roadmap همکاری.
- `docs/EKTA_AGENT_SYSTEM.md` — نقش‌ها، قرارداد وظیفه و مرز قابلیت‌ها.
- `docs/AGENT_ECOSYSTEM/` و `orchestration/agents.yml` — هویت و چرخه عمر عامل‌ها.
- `docs/AGENT_SKILLS_STANDARD/` — سازگاری قالب مهارت.
- `docs/ORCHESTRATION/` و `orchestration/WORKSTREAMS.yml` — ارکستراسیون و کارهای موازی.
- `docs/QUALITY_AND_EVIDENCE.md`, `docs/TRACEABILITY_MODEL.md` — شواهد و ردیابی.
- `docs/PROJECT_CONTINUITY/` و `docs/CONTEXT_CONTINUITY.md` — تداوم پروژه.
- `docs/COMMERCIALIZATION/` — ارزیابی ارزش اقتصادی.

## مرز وضعیت

این بسته مشخصات، دستورالعمل، prompt و skill قابل استفاده را اضافه می‌کند. وجود این اسناد به‌تنهایی به معنی فعال بودن یک agent runtime، اجرای خودکار در همه ابزارها، اتصال خودکار حافظه حساب یا تضمین درآمد نیست. قابلیت‌ها باید در محیط مقصد جداگانه تست شوند.

## مسیر استفاده سریع

1. درخواست را با هدف و خروجی مورد انتظار تشخیص بده.
2. زمینه و سوابق canonical را بازیابی کن.
3. ریسک، مجوز، وابستگی و معیار پذیرش را تعیین کن.
4. کار مستقل و کم‌ریسک را بدون پرسش غیرضروری پیش ببر.
5. عملیات دارای اثر بیرونی یا برگشت‌ناپذیر را در گیت مجوز متوقف کن.
6. خروجی واقعی بساز و با TEIR اعتبارسنجی کن.
7. تحویل، شواهد، محدودیت‌ها و ارزش اقتصادی را گزارش کن.

## اعتبارسنجی محلی

از ریشه مخزن اجرا کن:

```bash
python tools/validate_ecp.py
python -m unittest tests.test_ecp_validation -v
```

همین دو دستور در workflow اصلی EKTA نیز اجرا می‌شوند. تست‌ها صحت قرارداد درخواست، نگاشت وضعیت‌ها به Agent Task و فراداده/ارجاع‌های Skill را بررسی می‌کنند؛ اجرای runtime یا آزمون انسانی تعامل را اثبات نمی‌کنند.
