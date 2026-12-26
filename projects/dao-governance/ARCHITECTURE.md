# DAO Reference Architecture

## 1. Logical layers
1. **Purpose & Constitution** — مأموریت، دامنه اختیار، اصول، محدودیت‌ها و قواعد تغییر.
2. **Identity & Membership** — شناسه عضو، روش احراز، وضعیت عضویت و سطح دسترسی.
3. **Contribution & Reputation** — ثبت مشارکت و اعتبار غیرقابل‌خرید؛ باید از حق مالکیت جدا بماند.
4. **Governance** — پیشنهاد، بحث، رأی، تفویض، نصاب، آستانه تصویب، اعتراض و تأخیر اجرا.
5. **Execution** — تبدیل تصمیم مصوب به کار اجرایی، مسئول، موعد، بودجه و نتیجه.
6. **Treasury & Assets** — دارایی‌ها، کیف پول چندامضایی، محدودیت هزینه و گزارش مالی.
7. **Evidence & Audit** — رویدادهای تغییرناپذیر، منشأ داده، امضا، نسخه قرارداد و شواهد.
8. **Interfaces & Integration** — وب/PWA، CLI، API، MCP، پیام‌رسان، زنجیره و سامانه‌های سازمانی.

## 2. Control and data planes
- Control plane: سیاست‌ها، عضویت، قواعد رأی، نقش‌ها، تأییدها و محدودیت‌ها.
- Data plane: پیشنهادها، رأی‌ها، رویدادها، اسناد، تراکنش‌ها و شواهد.
- Execution plane: کارهای انسانی/نرم‌افزاری و Adapterهای اجرای تصمیم.
- Trust plane: امضا، هش، منشأ، ممیزی، کلیدها و بازیابی.

## 3. Proposal lifecycle
Draft → Submitted → Discussion → Voting → Queued → Executed
یا به مسیرهای Rejected / Expired / Cancelled / Vetoed / Failed منتقل می‌شود. رأی موفق به‌تنهایی به معنی اجرای واقعی نیست؛ اجرای خارجی باید نتیجه قابل‌ممیزی ثبت کند.

## 4. Decision path
Member/Identity → Eligibility Snapshot → Proposal Validation → Voting → Tally → Timelock/Review → Execution Adapter → Evidence/Audit.

## 5. Deployment profiles
- Local-first: SQLite/فایل‌های نسخه‌بندی‌شده، هویت محلی، امضای محلی.
- Federated: چند سازمان مستقل با تبادل رویداد و اعتماد محدود.
- On-chain: قراردادهای حاکمیتی، شبکه، کیف پول و ذخیره‌سازی زنجیره‌ای.
- Hybrid: ترکیب رأی‌گیری خارج زنجیره با اجرای چندامضایی یا قرارداد زنجیره‌ای.

هیچ پروفایلی به‌تنهایی تمرکززدایی را تضمین نمی‌کند؛ توزیع اختیار پیشنهاد، رأی، ارتقا، توقف و امضای خزانه باید جداگانه اندازه‌گیری شود.
