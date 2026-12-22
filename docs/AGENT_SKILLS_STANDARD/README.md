# Agent Skills Research & Compatibility

**Status:** RESEARCHED — architecture proposal; no runtime execution enabled.  
**Research record:** [Persian research dossier](RESEARCH_DOSSIER_FA.md)

این بسته پژوهشی، قالب باز Agent Skills و ۹ صفحه مستندات رسمی آن را برای استفاده در EKTA بررسی می‌کند.

## تصمیم ادغام

Agent Skills به‌عنوان قالب تبادل و بسته‌بندی مهارت‌ها پذیرفته می‌شود؛ نه به‌عنوان رجیستری canonical جدید، موتور اجرای مستقل یا سامانه مجوزدهی. مالکیت مهارت‌ها در زیرسامانه‌های فعلی EKTA باقی می‌ماند و هر بسته سازگار باید به منبع canonical و revision مشخص ارجاع دهد.

## مالکیت‌های موجود که باید reuse شوند

- [Agent Ecosystem](../AGENT_ECOSYSTEM/README.md) — پروفایل عامل‌ها و lifecycle.
- [HES Skills](../HARDWARE_ENGINEERING/SKILLS/README.md) — مهارت‌های تخصصی مهندسی.
- [Universal Intelligence Evolution](../UNIVERSAL_INTELLIGENCE_EVOLUTION/README.md) — crosswalk مهارت/دانش/ابزار/عامل/شواهد.
- [Plugin Orchestration](../PLUGIN_ORCHESTRATION/README.md) — برنامه‌ریزی و کنترل قابلیت‌ها.

## اسناد این بسته

- [Research dossier (FA)](RESEARCH_DOSSIER_FA.md) — نقشه سایت، تحلیل ۹ صفحه، مدل مفهومی، امنیت، نگاشت EKTA و معیارهای پذیرش.

## مرزهای فعلی

- این بسته مستندات پژوهشی است، نه پیاده‌سازی.
- هیچ اسکریپتی اجرا نمی‌شود.
- frontmatter و `allowed-tools` مجوز runtime ایجاد نمی‌کنند.
- هیچ رجیستری، taxonomy، workflow engine یا permission authority موازی ساخته نمی‌شود.
- فعال‌سازی و اجرای مهارت‌ها تا وجود validator، policy gate، sandbox و audit مستقل غیرفعال می‌ماند.


## Archived original Deep Research reports

The two original report texts are preserved for offline reference:
- [Deep Research report 01](archive/DEEP_RESEARCH_REPORT_01.md)
- [Deep Research report 02](archive/DEEP_RESEARCH_REPORT_02.md)

These are historical research snapshots. Re-check live product compatibility, current specification details and external claims before implementation.


## ECP 2.0 reference Skill

The ECP collaboration procedure is packaged at .agents/skills/ekta-collaboration-protocol/SKILL.md. Its metadata and repository references are checked by tools/validate_ecp.py and tests/test_ecp_validation.py. This validates packaging and cold-start readability only; it does not enable skill execution or grant runtime capabilities.
