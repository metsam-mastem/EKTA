# EKTA SONORA — Autonomous Music Universe

> وضعیت: معماری و بسته مستنداتی بنیادین؛ نه ادعای محصول کامل یا اجرای خودمختار.

## مأموریت
SONORA یک اکوسیستم محلی‌محور، چندموتوره و چندعاملی برای پژوهش، آفرینش، تولید، اجرا، آموزش، مدیریت و اقتصاد موسیقی است. این پروژه زیرسامانه‌ای افزایشی در EKTA است و مالکیت Taxonomy، Agent Ecosystem، Knowledge Intelligence، Media & Motion Foundry، Runtime و Plugin Orchestration موجود را تکثیر نمی‌کند.

## اصول
1. موتورهای تخصصی مستقل و قابل‌تعویض‌اند؛ هیچ مدل یا DAW خاصی هسته اجباری نیست.
2. داده، منشأ، مجوز، نسخه و رضایت در کنار دارایی ذخیره می‌شوند.
3. عامل‌ها دارای ابزار و مجوز محدود، حافظه دامنه‌ای، گزارش اجرا و امکان توقف انسانی‌اند.
4. شبیه‌سازی سبک هنرمند زنده یا بازتولید صدای اشخاص بدون رضایت مجاز نیست. هنرمندان تاریخی و معاصر به‌عنوان سوژه پژوهش مستند می‌شوند؛ نه قالب تقلید قابل‌انتشار.
5. نمونه‌های اولیه و طرح‌ها از قابلیت‌های پیاده‌سازی‌شده جدا هستند.
6. خروجی قابل بازتولید، آزمون‌پذیر و قابل صادرات باشد.

## قلمروها
- Rap, Hip-Hop, MC, Freestyle, Spoken Word
- Vocal, Choir, Speech, Voice Science
- Instruments, Performance, Ensemble, Conducting
- Composition, Arrangement, Harmony, Counterpoint
- Recording, Mixing, Mastering, Audio Engineering
- Sound Design, Foley, SFX, Spatial Audio
- Electronic, Dance, Experimental and Generative Music
- Classical, Jazz, Blues, Folk and World Music
- Film, TV, Theatre, Game and Interactive Audio
- Live, Touring, Stage, Lighting and Event Production
- Musicology, Ethnomusicology, Acoustics, Psychoacoustics and Music Information Retrieval
- Education, Practice, Accessibility and Music Therapy research (non-clinical)
- Distribution, Metadata, Rights, Licensing, Royalties and Artist Operations
- Community, Collaboration, Discovery and Audience Intelligence

## معماری
```text
SONORA CORE
  Identity / Knowledge / Provenance / Policy / Orchestration
       |
  MetaFactory — schemas, templates, evaluators, generators
       |
  Domain Engines — lyrics, rhythm, composition, audio, instrument, stage
       |
  Agent Runtime — bounded agents, tools, memory, approval gates
       |
  Workspaces — writing room, studio, rehearsal, live, education, label
       |
  Products — creator tools, learning tools, accessibility, research, services
```

## پیوندهای اصلی
- [Architecture](ARCHITECTURE.md)
- [MetaFactory](METAFACTORY.md)
- [Engine Atlas](ENGINE_ATLAS.md)
- [Agent System](AGENT_SYSTEM.md)
- [Character Factory](CHARACTER_FACTORY.md)
- [Rights, Safety and Provenance](RIGHTS_AND_PROVENANCE.md)
- [Roadmap and Acceptance](ROADMAP.md)
- [Product Opportunity Atlas](PRODUCT_OPPORTUNITIES.md)
- [Initial agent profiles](../../data/sonora/agent-profiles.json)
- [Character schema](../../schemas/sonora-character.schema.json)

## وضعیت بلوغ
| بخش | وضعیت |
|---|---|
| دامنه و معماری | مستند شده |
| قرارداد مولدها و عامل‌ها | طراحی اولیه |
| نمونه پروفایل عامل‌ها | داده اولیه |
| تولید شخصیت انبوه | طراحی؛ هنوز اجرا نشده |
| موتور صوتی و مدل‌ها | نیازمند انتخاب و اتصال |
| رابط استودیو و جهان سه‌بعدی | نقشه راه |
| آزمون حقوق و کیفیت | سیاست و معیار اولیه |

**تعریف موفقیت:** یک Vertical Slice محلی که از brief تا lyric draft، تحلیل ساختاری، ساخت demo با منابع مجاز، ارزیابی، نسخه‌گذاری و خروجی قابل‌اشتراک را با تأیید انسانی اجرا کند.
