import { useRef, useState } from "react";
import { createFileRoute } from "@tanstack/react-router";
import { Download, ExternalLink, RotateCcw, Upload } from "lucide-react";
import { useAtlas } from "@/lib/atlas-context";
import { atlasToMarkdown } from "@/lib/validation";
import { downloadBlob } from "@/lib/export";
import { PageHeader } from "@/components/PageHeader";
import { BrandMark } from "@/components/Brand";

export const Route = createFileRoute("/sources")({
  head: () => ({ meta: [{ title: "منابع و روش — پارسه" }, { name: "description", content: "منابع، معیارهای شواهد، انتقال داده و نظام بصری پارسه." }, { property: "og:title", content: "منابع و روش — پارسه" }, { property: "og:description", content: "منابع، معیارهای شواهد و نظام بصری پارسه." }, { property: "og:type", content: "article" }, { name: "twitter:card", content: "summary_large_image" }] }),
  component: SourcesPage,
});

function SourcesPage() {
  const { atlas, importAtlas, resetAtlas, imported } = useAtlas();
  const fileRef = useRef<HTMLInputElement>(null);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");
  const exportJson = () => { downloadBlob(new Blob([JSON.stringify(atlas, null, 2)], { type: "application/json;charset=utf-8" }), "parseh-atlas.json"); setMessage("عکس‌الحال JSON ساخته و دانلود شد."); setError(""); };
  const exportMarkdown = () => { downloadBlob(new Blob([atlasToMarkdown(atlas)], { type: "text/markdown;charset=utf-8" }), "parseh-atlas.md"); setMessage("نسخه خوانای Markdown ساخته و دانلود شد."); setError(""); };
  const onFile = async (file: File | undefined) => {
    if (!file) return;
    const result = importAtlas(await file.text());
    if (result.ok) { setMessage("اطلس وارد شده معتبر است و اکنون در همین دستگاه نگه‌داری می‌شود."); setError(""); }
    else { setError(result.error); setMessage(""); }
    if (fileRef.current) fileRef.current.value = "";
  };
  return <div className="page"><PageHeader eyebrow="PROVENANCE / OPEN DATA" title="منابع و روش" english="Sources & Method" description="کیفیت منبع و اطمینان گزاره دو محور جدا هستند. ارجاع به یک منبع، تایید همه محتوای آن یا درجه علمی‌بودنش نیست." />
    <div className="method-grid"><div className="method-item"><span>01 / EVIDENCE</span><h3>رده‌بندی شواهد</h3><p>پژوهش علمی و دانشنامه پژوهشی از فرهنگ عمومی و منبع جامعه‌محور متمایز است. تفسیرهای پارسه برچسب پروژه دارند.</p></div><div className="method-item"><span>02 / CONFIDENCE</span><h3>درجه اطمینان</h3><p>بالا، متوسط، پایین یا نامطمئن. ریشه نام پارسه صریحاً نامطمئن است؛ هیچ استعاره‌ای سند تاریخی حساب نمی‌شود.</p></div><div className="method-item"><span>03 / REVISION</span><h3>بازبینی و نسخه</h3><p>مدخل‌ها تاریخ تغییر و وضعیت دارند. واردکردن JSON پیش از جایگزینی از نظر ساختار، شناسه یکتا و روابط معتبر بررسی می‌شود.</p></div></div>
    <div className="section-topline"><div><h2>کتابخانه ارجاع</h2><p>{atlas.sources.length.toLocaleString("fa-IR")} منبع ثبت‌شده · پیوند به صفحه اصلی منبع، بدون افزودن فراداده ساختگی</p></div></div>
    <div className="sources-list">{atlas.sources.map((source, index) => <article className="source-row" key={source.id}><span className="source-index">{String(index + 1).padStart(2, "0")}</span><div><a href={source.url} target={source.url.startsWith("http") ? "_blank" : undefined} rel="noreferrer">{source.title}<ExternalLink size={13} /></a><p>{source.description}</p></div><span className={`source-quality quality-${source.quality}`}>{source.qualityLabel}</span></article>)}</div>
    <section className="transfer-panel"><h2>اطلس شما، داده شما</h2><p>داده‌های اولیه همراه برنامه‌اند. اطلس واردشده و ارزیابی فلش‌کارت‌ها در حافظه همین مرورگر می‌مانند. پیش از واردکردن، از نسخه فعلی خروجی بگیرید.</p><div className="transfer-actions"><button className="button button-primary" onClick={exportJson}><Download size={15} />خروجی JSON</button><button className="button" onClick={exportMarkdown}><Download size={15} />عکس‌الحال Markdown</button><button className="button" onClick={() => fileRef.current?.click()}><Upload size={15} />ورود JSON</button>{imported && <button className="button button-ghost" onClick={() => { resetAtlas(); setMessage("داده اولیه پارسه بازیابی شد."); setError(""); }}><RotateCcw size={14} />بازیابی داده اولیه</button>}<input ref={fileRef} className="file-input" type="file" accept="application/json,.json" aria-label="انتخاب فایل اطلس JSON" onChange={(event) => onFile(event.target.files?.[0])} /></div>{message && <p className="form-message form-success" role="status">{message}</p>}{error && <p className="form-message form-error" role="alert">{error}</p>}</section>
    <section className="brand-system"><div className="section-topline"><div><h2>نظام بصری</h2><p>هویت صنعتی–تحریری، نه استعاره‌های تاریخی کهنه</p></div><BrandMark size={45} /></div><div className="brand-tokens"><div className="brand-token"><div className="color-swatch swatch-obsidian" /><strong>اوبسیدین / پس‌زمینه</strong><small>BACKGROUND</small></div><div className="brand-token"><div className="color-swatch swatch-ivory" /><strong>عاج گرم / نوشتار</strong><small>FOREGROUND</small></div><div className="brand-token"><div className="color-swatch swatch-cyan" /><strong>فیروزه‌ای برقی / کنش</strong><small>PRIMARY / CYAN</small></div><div className="brand-token"><div className="color-swatch swatch-brass" /><strong>برنج مات / شواهد</strong><small>BRASS</small></div></div><div className="component-specimen"><span className="button button-primary">کنش اصلی</span><span className="button">کنش ثانویه</span><span className="evidence-badge evidence-attested">شواهد مستند</span><span className="evidence-badge evidence-metaphor">استعاره برند</span></div><p className="motion-note">تایپوگرافی Vazirmatn برای فارسی و IBM Plex Mono برای داده‌های لاتین. شبکه پایه ۸ نقطه‌ای، خطوط مویی و فاصله‌گذاری باز. آیکون‌ها هندسی و خطی‌اند. حرکت کوتاه و فقط برای بازخورد است؛ با ترجیح کاهش حرکت، انتقال‌ها عملاً حذف می‌شوند.</p></section>
  </div>;
}