# EKTA DAO Governance Domain v0.1

نسخه اولیه دامنه DAO در EKTA؛ شامل اطلس مفهومی، معماری مرجع، واژه‌نامه، مدل حاکمیت، کنترل‌های امنیتی، قراردادهای داده و هسته مرجع آفلاین.

## دامنه
این بسته یک **DAO-agnostic governance kernel** ارائه می‌کند. در نسخه اول، رأی‌گیری و چرخه پیشنهاد به‌صورت محلی و قطعی اجرا می‌شوند؛ هیچ کیف پول، توکن، شبکه بلاکچین یا انتقال دارایی واقعی فعال نیست. اتصال به زنجیره، Snapshot، Safe، Tally، Aragon OSx و ابزارهای مشابه باید از طریق Adapter و پس از ارزیابی مستقل انجام شود.

## ساختار
- [Architecture](ARCHITECTURE.md) — لایه‌ها و جریان کنترل
- [Knowledge Atlas](KNOWLEDGE_ATLAS.md) — نقشه دانش و ارتباطات
- [Glossary](GLOSSARY.md) — واژه‌نامه تخصصی
- [Governance Model](GOVERNANCE_MODEL.md) — قواعد و چرخه تصمیم
- [Security Model](SECURITY_MODEL.md) — تهدیدها و کنترل‌ها
- [Integration Map](INTEGRATION_MAP.md) — اتصال به EKTA و اکوسیستم
- [Roadmap](ROADMAP.md) — فازها و معیار پذیرش
- [Runtime](runtime/dao_kernel.py) — هسته مرجع Python
- [Tests](tests/test_dao_kernel.py) — آزمون‌های هسته
- [DAO manifest schema](schemas/dao-manifest.schema.json)
- [Proposal schema](schemas/proposal.schema.json)

## وضعیت اولیه
- PASS — ساختار مفهومی و قراردادهای اولیه در این شاخه تعریف شده‌اند.
- NOT RUN — آزمون‌ها در محیط CI/محلی هنوز اجرا نشده‌اند.
- BLOCKED — اتصال واقعی کیف پول، قرارداد هوشمند، خزانه و اجرای مالی؛ نیازمند ممیزی امنیتی و تصمیم مجزا.
- NOT CLAIMED — انطباق حقوقی، امنیت تولیدی یا تمرکززدایی اثبات‌شده.

## اجرای آزمون
```bash
python -m unittest discover -s projects/dao-governance/tests -v
```
