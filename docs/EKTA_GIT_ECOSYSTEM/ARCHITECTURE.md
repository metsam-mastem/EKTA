# EKTA Git Ecosystem — Architecture

## 1. مدل سازمانی و Repository Forest

یک Organization مرکزی با خانواده‌های نام‌گذاری زیر:

```text
EKTA Organization
├── governance       # سیاست‌ها، معماری، ADR و استانداردها
├── foundation       # هسته، پیکربندی، هویت، امنیت و قراردادها
├── platform         # پلتفرم و Control Plane
├── services         # سرویس‌های دامنه‌ای مستقل
├── engines          # موتورهای قابل استفاده مجدد
├── applications     # محصولات و اپلیکیشن‌ها
├── ai               # مدل‌ها، runtime، agentها و orchestration
├── hardware         # سخت‌افزار، embedded، firmware و drivers
├── knowledge        # اطلس‌ها، دانش و گراف مفاهیم
├── research         # پژوهش و آزمایش‌ها
├── factory          # scaffolding، build، test و release tooling
└── operations       # observability، backup، deployment و recovery
```

این‌ها خانواده‌های منطقی‌اند، نه الزاماً Organizationهای جداگانه. نام مخزن‌ها باید با پیشوند `ekta-` و یک نام دامنه‌ای یکتا ساخته شود.

## 2. لایه‌های معماری

- L1 Governance & Meta-system
- L2 Knowledge & Intelligence
- L3 Core Infrastructure
- L4 Engines & Frameworks
- L5 Services & Integration
- L6 Applications & Products
- L7 Ecosystem Interface

لایه‌ها برای طبقه‌بندی معماری‌اند و الزاماً سلسله‌مراتب مالکیت یا ترتیب استقرار نیستند.

## 3. Control Plane و Data Plane

**Control Plane:** Project Registry، Service Registry، policy، identity، configuration، dependency graph، release catalog و health aggregation.

**Data Plane:** درخواست‌های واقعی، رویدادها، پردازش‌ها، فایل‌ها، مدل‌ها، داده‌های کاربردی و ارتباط سرویس‌ها.

Control Plane نباید نقطه شکست اجباری برای اجرای سرویس‌های مستقل باشد.

## 4. قرارداد ارتباطی

- HTTP/JSON برای APIهای عمومی و مدیریتی.
- OpenAPI برای قرارداد REST.
- AsyncAPI یا JSON Schema برای رویدادها، در صورت نیاز.
- gRPC فقط وقتی نیاز فنی و سود عملیاتی مشخص باشد.
- CLI و فایل‌های قرارداد نسخه‌بندی‌شده برای عملیات محلی.
- Event Bus فقط برای دامنه‌هایی که ارتباط غیرهمزمان ارزش واقعی دارد.

هر سرویس باید مالک داده و دامنه خودش را داشته باشد؛ دسترسی مستقیم به دیتابیس داخلی سرویس دیگر ممنوع است مگر با قرارداد صریح و ثبت‌شده.

## 5. مرزبندی Repositoryها

- Modular Monolith برای اجزای نزدیک با چرخه توسعه مشترک.
- Polyrepo برای سرویس‌ها، محصولات و کتابخانه‌هایی با مالکیت یا چرخه انتشار مستقل.
- Monorepo برای ماژول‌هایی که تغییر هماهنگ و تست یکپارچه آن‌ها ضروری است.
- Submodule یا pin دقیق commit برای اتصال سورس مستقل؛ استفاده از submodule به‌تنهایی مجوز کپی یا توزیع ایجاد نمی‌کند.

## 6. ساختار پایه Repository

```text
repository/
├── .github/workflows/
├── docs/
│   ├── architecture/
│   ├── decisions/
│   └── guides/
├── src/
├── tests/
├── examples/
├── scripts/
├── schemas/
├── config/
├── integrations/
├── manifest.yaml
├── README.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── SECURITY.md
└── LICENSE
```

پوشه‌ها بر حسب نوع پروژه قابل حذف‌اند؛ ساختار اجباری فقط README، manifest، مجوز روشن، تست یا توضیح دلیل نبود تست و CI مناسب است.

## 7. سازگاری با EKTA موجود

پیش از ایجاد Taxonomy، schema یا registry جدید باید موارد موجود بررسی شوند؛ از جمله EKTA Universe، Project Continuity، Workstream Registry، Workspace Manifest، Agent Registry، Plugin Orchestration و schemaهای فعلی. این طرح لایه حاکمیتی اتصال Repositoryهاست و جایگزین آن‌ها نیست.
