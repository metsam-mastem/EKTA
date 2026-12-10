# راهنمای مستندات کاربر EKTA

نسخه مستندات: 0.4 | محدوده: Runtime 0.2 + Operational Workspace 0.4  
مخزن مرجع: https://github.com/metsam-mastem/EKTA

این صفحه نقطه شروع رسمی استفاده از EKTA است. برای نصب، راه‌اندازی و استفاده از برنامه، نیازی به مکالمه قبلی، حساب ChatGPT یا حافظه یک دستیار هوش مصنوعی نیست.

## EKTA Social Platform Connectors (ESPC)

برای اتصال برنامه‌ای به Telegram Bot API و Instagram Graph API از [راهنمای ESPC](../projects/social-platform-connectors/README.md) شروع کنید.

| هدف | سند |
|---|---|
| معماری TGC و IGC | [Architecture](../projects/social-platform-connectors/ARCHITECTURE.md) |
| مدیریت اعتبارنامه و سیاست تأیید | [Security](../projects/social-platform-connectors/SECURITY.md) |
| نصب و استفاده کاربر | [User Guide](../projects/social-platform-connectors/USER_GUIDE.md) |
| قابلیت‌های نسخه و محدودیت API | [Capability Matrix](../projects/social-platform-connectors/CAPABILITY_MATRIX.md) |
| عملیات و عیب‌یابی | [Operations](../projects/social-platform-connectors/OPERATIONS.md) |

**وضعیت نسخه 0.1.0:** اتصال پایه Telegram و خواندن پروفایل/رسانه Instagram پیاده‌سازی شده است. ارسال پیام Telegram نیازمند تأیید صریح است. انتشار محتوا در Instagram، OAuth، Webhook، MCP، REST service و اجرای دائمی هنوز پیاده‌سازی نشده‌اند. آزمون واقعی حساب‌های ارائه‌دهنده NOT RUN است.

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

## نگهداری مستندات

نسخه محصول و نسخه مستندات مستقل‌اند. هر انتشار باید CHANGELOG، فهرست مستندات، راهنمای نصب/کاربری در صورت تغییر رفتار، Context Continuity و آزمون‌های مرتبط را به‌روز کند.
