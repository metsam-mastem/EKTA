# راه‌اندازی JARYAN Termux Bridge

## مرحله ۱ — آماده‌سازی گوشی

در Termux اجرا کن:

```bash
pkg update -y
pkg install -y git python
termux-setup-storage
```

## مرحله ۲ — دریافت کد از EKTA

```bash
git clone --branch feat/jaryan-orchestration-unification-v0.1.0 --single-branch https://github.com/metsam-mastem/EKTA.git
cd EKTA/projects/termux-mcp-bridge
bash scripts/install-termux.sh
```

## مرحله ۳ — آماده‌سازی Workspace و توکن

اسکریپت نصب پوشه کاری و توکن را می‌سازد. توکن در مسیر زیر قرار دارد:


```text
~/.config/jaryan-termux-bridge/token
```

فایل‌های کاری را در پوشه زیر قرار بده؛ این تنها مسیر پیش‌فرض قابل‌دسترسی است:

```text
~/JARYAN-Bridge-Workspace
```

محتوای توکن را در Issue یا مخزن Git قرار نده. مسیرهای حساس مانند `.ssh`، `.config`، فایل‌های `.env` و کلیدهای خصوصی مسدود هستند.

## مرحله ۴ — ایجاد تونل اینترنتی

در یک نشست Termux اجرا کن:

```bash
bash scripts/tunnel-quick.sh
```

آدرس HTTPS خروجی را یادداشت کن. تونل تا زمان روشن‌شدن سرویس ممکن است خطای اتصال به مبدأ نشان دهد؛ نشست را نبند.

## مرحله ۵ — روشن‌کردن سرویس و ثبت Origin

در نشست دوم Termux، مبدأ دقیق تونل را تنظیم و سرویس را اجرا کن:

```bash
export JARYAN_ALLOWED_ORIGINS="https://YOUR-TUNNEL-HOST"
bash scripts/start.sh
```

نشانی MCP برابر است با:

```text
https://YOUR-TUNNEL-URL/mcp
```

داشبورد در ریشه همان دامنه باز می‌شود. توکن محلی را در کادر ورود داشبورد وارد کن.

## مرحله ۶ — اتصال MCP

در MCP client سازگار، یک سرور Streamable HTTP با URL بالا بساز و احراز هویت Bearer Token را با مقدار فایل token تنظیم کن. اگر کلاینت امکان تنظیم Bearer Token یا هدر Authorization را ندارد، آن کلاینت با این نسخه سازگار نیست؛ توکن را داخل URL قرار نده.

برای درخواست‌های دارای هدر `Origin`، مقدار دقیق مبدأ وب باید پیش از اجرای سرویس در `JARYAN_ALLOWED_ORIGINS` ثبت شود. برای نمونه:

```bash
export JARYAN_ALLOWED_ORIGINS="https://YOUR-TUNNEL-HOST"
bash scripts/start.sh
```

درخواست‌های MCP غیرمرورگری که هدر Origin ندارند، مشمول این allowlist نیستند؛ احراز هویت Bearer همچنان اجباری است.

**محدودیت ChatGPT:** طبق مستندات فعلی OpenAI، ساخت اتصال MCP سفارشی در ChatGPT برای workspaceهای Business و Enterprise/Edu از طریق وب ارائه می‌شود و اپ موبایل ChatGPT از اتصال مستقیم MCP سفارشی پشتیبانی نمی‌کند. بنابراین روی حساب Free و اپ اندروید، اتصال مستقیم این سرور را نباید مفروض گرفت. یک کلاینت MCP سازگار یا مسیر Codex محلی جایگزین است. وضعیت دسترسی حساب ممکن است تغییر کند.

## مرحله ۷ — آزمون

ابتدا فقط ابزارهای خواندن را آزمایش کن:
- `bridge_status`
- `list_directory`
- `search_files`
- `read_text_file`

برای هر عملیات تغییردهنده، داشبورد یک تأیید صریح نمایش می‌دهد و یک Ticket یک‌بارمصرف با اعتبار ۹۰ ثانیه صادر می‌کند. Ticket به نوع عملیات و مسیر دقیق متصل است.

برای فراخوانی مستقیم MCP، در بخش **Manual MCP approval** داشبورد نوع عملیات و مسیر یا مبدأ/مقصد را وارد کن، دکمه صدور Ticket را بزن، سپس مقدار Ticket را در پارامتر `approval_id` ابزار MCP قرار بده. Ticket پس از ۹۰ ثانیه منقضی می‌شود و فقط یک بار قابل‌استفاده است. ابزارهای MCP نمی‌توانند خودشان Ticket صادر کنند. پارامتر قدیمی `confirm=true` مجوز حذف محسوب نمی‌شود.

آزمون را ابتدا با یک فایل بی‌اهمیت در Workspace انجام بده.

## توقف

در هر دو نشست Termux کلیدهای Ctrl+C را بزن. برای قطع فوری دسترسی راه دور، فرایند cloudflared را متوقف کن.

## نکته

اتصال واقعی ChatGPT تا زمانی که URL و توکن در یک اتصال MCP سازگار تنظیم نشده باشند برقرار نیست. من نمی‌توانم بدون اجرای فرمان روی گوشی، Termux یا تونل را از راه دور روشن کنم.
