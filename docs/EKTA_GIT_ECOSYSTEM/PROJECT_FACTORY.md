# EKTA Project Factory

## هدف

ساخت پروژه‌های جدید از Templateهای نسخه‌بندی‌شده، با Manifest، ساختار، تست، CI و ثبت Registry؛ نه تولید انبوه Repositoryهای بدون مالک و بدون کاربرد.

## انواع Template

- `service`: سرویس HTTP/worker با health endpoint و قرارداد API.
- `library`: کتابخانه و SDK با تست و بسته‌بندی.
- `application`: اپلیکیشن با config و release profile.
- `agent`: Agent profile/task contract و policy boundaries.
- `firmware`: firmware/embedded project با board profile و safety notes.
- `hardware-design`: schematics/PCB/CAD/BOM/verification artifacts.
- `knowledge-base`: اطلس یا corpus دانش با provenance.
- `research`: پژوهش با منابع، روش، داده و reproduction steps.
- `tool`: CLI یا ابزار محلی.

## Workflow پیشنهادی

1. ثبت درخواست پروژه و problem statement.
2. تعیین domain owner و maintainer.
3. انتخاب نوع و template.
4. تعیین license و provenance.
5. تولید `manifest.yaml`.
6. ایجاد repository از template.
7. تولید README، SECURITY، CONTRIBUTING و CHANGELOG.
8. فعال‌سازی CI مناسب.
9. اجرای schema validation و baseline tests.
10. ثبت در Registry و dependency graph.
11. ایجاد milestone و roadmap.
12. تأیید انسانی قبل از انتشار یا استقرار.

## CLI target

```bash
ekta repo init --template service --name ekta-search-service
ekta repo validate ./ekta-search-service
ekta registry add ./ekta-search-service/manifest.yaml
ekta graph check ekta.search
ekta project doctor
```

این دستورات قرارداد هدف‌اند، نه ادعای وجود CLI پیاده‌سازی‌شده.

## Acceptance

- Manifest معتبر.
- نام و ID یکتا.
- مالک و مسئول مشخص.
- مجوز و provenance روشن.
- تست smoke و lint موفق یا استثنای مستند.
- وابستگی‌ها نسخه‌بندی‌شده.
- README شامل اجرا و محدودیت‌ها.
- هیچ Secret در سورس یا artifact عمومی.
- ثبت موفق در Registry.
