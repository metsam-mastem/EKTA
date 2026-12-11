# راهنمای کاربری Telegram Connector 0.1

## پیش‌نیاز

- Python نسخه 3.11 یا جدیدتر
- نسخه محلی EKTA
- یک ربات ساخته‌شده با BotFather
- توکن معتبر و چرخش‌یافته؛ توکن افشاشده قبلی را استفاده نکنید

## ۱. نصب EKTA

از پوشه اصلی مخزن:

    python -m pip install -e .

## ۲. ذخیره امن توکن در Termux

این دستورات را اجرا کنید. هنگام ورود توکن، چیزی روی صفحه نمایش داده نمی‌شود:

    mkdir -p ~/.config/ekta/telegram
    chmod 700 ~/.config/ekta/telegram
    read -rsp "Telegram token: " TELEGRAM_BOT_TOKEN
    echo
    umask 077
    printf 'TELEGRAM_BOT_TOKEN=%s\n' "$TELEGRAM_BOT_TOKEN" > ~/.config/ekta/telegram/secrets.env
    unset TELEGRAM_BOT_TOKEN
    chmod 600 ~/.config/ekta/telegram/secrets.env

فایل توکن خارج از مخزن Git قرار می‌گیرد. آن را ارسال، آپلود یا Commit نکنید.

## ۳. بارگذاری توکن و آزمایش اتصال

    set -a
    source ~/.config/ekta/telegram/secrets.env
    set +a
    python -c 'from ekta_runtime.telegram_connector import TelegramClient; print(TelegramClient().get_me())'

خروجی باید مشخصات ربات را نشان دهد. توکن در خروجی چاپ نمی‌شود.

## ۴. دریافت پیام‌ها

    from ekta_runtime.telegram_connector import TelegramClient

    client = TelegramClient()
    updates = client.get_updates(timeout=20)

    for update in updates:
        message = update.get("message", {})
        chat = message.get("chat", {})
        print({
            "update_id": update.get("update_id"),
            "chat_id": chat.get("id"),
            "text": message.get("text"),
        })

این نمونه فقط پیام‌ها را می‌خواند و چاپ می‌کند. برای دریافت دوباره همان Updateها، باید offset را مدیریت کنید. در نسخه 0.1 ذخیره offset بر عهده برنامه فراخوان است.

## ۵. ارسال پیام با تأیید صریح

    from ekta_runtime.telegram_connector import TelegramClient

    client = TelegramClient()
    result = client.send_message(
        chat_id=123456789,  # شناسه مقصد را از Update واقعی بردارید
        text="پیام آزمایشی",
        approved=True,      # بدون این تأیید، درخواست ارسال مسدود می‌شود
    )
    print(result.get("message_id"))

مقدار approved=True را فقط پس از بررسی متن و مقصد پیام تنظیم کنید. این کنترل یک قفل برنامه‌نویسی است و جایگزین رابط تأیید انسانی در محصول نهایی نیست.

## ۶. خطاهای رایج

| خطا | علت محتمل | اقدام |
|---|---|---|
| ValueError درباره توکن | متغیر محیطی بارگذاری نشده | مرحله ۳ را اجرا کنید |
| TelegramAPIError 401 | توکن نامعتبر یا باطل‌شده | توکن جدید را از BotFather بگیرید |
| TelegramTransportError | قطع شبکه یا پاسخ نامعتبر | اینترنت و دسترسی HTTPS را بررسی کنید |
| PermissionError | ارسال بدون تأیید | پس از بازبینی مقصد و متن، approved=True را اضافه کنید |
| فهرست خالی Updateها | هنوز پیامی دریافت نشده یا Updateها قبلاً مصرف شده‌اند | به ربات پیام بدهید و دوباره بررسی کنید |

## ۷. محدودیت‌های نسخه 0.1

- اجرای دائمی پس‌زمینه، سرویس و مدیریت خودکار restart وجود ندارد.
- Webhook، دانلود فایل، تصویر، ویدئو و صوت پیاده‌سازی نشده است.
- ذخیره‌سازی پیام‌ها و offset وجود ندارد.
- پاسخ خودکار و ارسال خودمختار فعال نیست.
- اتصال مستقیم به رابط وب EKTA هنوز انجام نشده است.

## نکته امنیتی

توکن ربات مانند رمز عبور است. اگر حتی یک بار در چت یا تصویر افشا شده، در BotFather آن را باطل کنید و توکن جدید بسازید. توکن جدید را فقط در Termux و در ورودی مخفی وارد کنید.
