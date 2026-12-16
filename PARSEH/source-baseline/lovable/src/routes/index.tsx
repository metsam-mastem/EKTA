import { createFileRoute, Link } from "@tanstack/react-router";
import { ArrowLeft, BookOpen, GitBranch } from "lucide-react";
import { useAtlas } from "@/lib/atlas-context";

export const Route = createFileRoute("/")({
  head: () => ({ meta: [
    { title: "پارسه — اطلس معنایی دانش" },
    { name: "description", content: "واژه‌ها را به مفاهیم ساختاریافته بدل کنید، روابط را ببینید و با فلش‌کارت بیاموزید." },
    { property: "og:title", content: "پارسه — اطلس معنایی دانش" },
    { property: "og:description", content: "اطلس مفاهیم، گراف دانش و میزکار یادگیری فارسی." },
    { property: "og:type", content: "website" }, { name: "twitter:card", content: "summary_large_image" },
  ] }),
  component: Overview,
});

function Overview() {
  const { atlas } = useAtlas();
  const featured = atlas.concepts.filter((concept) => concept.featured);
  const flow = [
    ["01", "سرچشمه", "منشأ و سند"], ["02", "جریان", "حرکت در زمان"], ["03", "پردازش", "دگرگونی ورودی"],
    ["04", "ساختار", "چینش روابط"], ["05", "سامانه", "کلِ کنش‌گر"], ["06", "آرتیفکت", "اثر قابل مشاهده"],
  ];
  return (
    <div className="page overview-page">
      <section className="overview-hero">
        <div className="hero-copy">
          <div className="hero-kicker">اطلس معنایی و میزکار یادگیری</div>
          <h1 className="hero-title">دانش، فهرست نیست.<br /><em>شبکه‌ای از معناست.</em></h1>
          <p>پارسه واژه‌ها را به مدخل‌های ساختاریافته بدل می‌کند؛ میان رشته‌ها پیوند می‌زند، شواهد را از تفسیر جدا می‌سازد و راهی برای دیدن و آموختن این روابط می‌گشاید.</p>
          <div className="hero-buttons"><Link to="/atlas" className="button button-primary">ورود به اطلس <ArrowLeft size={16} /></Link><Link to="/graph" search={{ selected: "knowledge-graph", domain: "all", mode: "graph" }} className="button">کاوش در گراف <GitBranch size={15} /></Link></div>
        </div>
        <div className="hero-diagram" aria-label="روایت شماتیک از چشمه تا سامانه">
          <svg viewBox="0 0 360 330" role="img">
            <title>روابط استعاری میان چشمه، جریان، ساختار و سامانه</title>
            <line x1="70" y1="76" x2="192" y2="57" /><line x1="70" y1="76" x2="128" y2="190" /><line x1="192" y1="57" x2="273" y2="142" /><line x1="128" y1="190" x2="273" y2="142" /><line x1="128" y1="190" x2="222" y2="266" /><line x1="273" y1="142" x2="222" y2="266" /><line x1="70" y1="76" x2="273" y2="142" strokeDasharray="3 5" />
            <circle cx="70" cy="76" r="7" /><circle className="node-muted" cx="192" cy="57" r="5" /><circle cx="273" cy="142" r="9" /><circle className="node-muted" cx="128" cy="190" r="6" /><circle cx="222" cy="266" r="7" />
            <text x="45" y="56">سرچشمه</text><text x="210" y="35">جریان</text><text x="300" y="135">ساختار</text><text x="100" y="217">ریسمان</text><text x="240" y="293">سامانه</text>
            <text className="diagram-caption" x="0" y="325">A PROPOSED CONCEPTUAL NARRATIVE / 01</text>
          </svg>
        </div>
        <div className="hero-stat-line"><span><strong>{atlas.concepts.length.toLocaleString("fa-IR")}</strong> مفهوم</span><span><strong>{atlas.relations.length.toLocaleString("fa-IR")}</strong> پیوند</span><span><strong>{atlas.domains.length.toLocaleString("fa-IR")}</strong> قلمرو</span></div>
      </section>

      <section className="section-block">
        <div className="section-topline"><div><h2>مدخل‌های منتخب</h2><p>آغاز کاوش از تعریف، تمایز و شواهد</p></div><Link to="/atlas" className="text-link">مشاهده همه مفاهیم <ArrowLeft size={14} /></Link></div>
        <div className="featured-grid">{featured.map((concept, index) => <Link key={concept.id} to="/concepts/$conceptId" params={{ conceptId: concept.id }} className="featured-concept"><span className="featured-index">{String(index + 1).padStart(2, "0")} / CONCEPT</span><h3>{concept.label}</h3><span className="featured-english">{concept.english}</span><p>{concept.definition}</p></Link>)}</div>
      </section>

      <section className="section-block">
        <div className="section-topline"><div><h2>از منشأ تا اثر</h2><p>یک روایت پیشنهادی برای خواندن نظام مفاهیم، نه زنجیره‌ای ریشه‌شناختی</p></div></div>
        <div className="flow-strip">{flow.map(([number, title, text]) => <div className="flow-item" key={number}><small>{number}</small><h3>{title}</h3><p>{text}</p></div>)}</div>
      </section>
      <section className="manifesto-teaser"><div><h2>دقت در معنا.<br />دقت در ساخت.</h2><Link to="/manifesto" className="text-link">خواندن مانیفست <ArrowLeft size={14} /></Link></div><blockquote>«صنعت‌گرایی، جایی آغاز می‌شود که <span>دقّتِ روش</span> و زیباییِ صورت، یک تصمیم واحد شوند.»</blockquote></section>
      <section className="section-block" style={{ borderBottom: 0 }}><div className="section-topline"><div><h2>یادگیری فعال</h2><p>{atlas.flashcards.length.toLocaleString("fa-IR")} کارت کوتاه برای مرور و ارزیابی خود</p></div><Link to="/flashcards" className="button button-ghost">شروع مرور <BookOpen size={15} /></Link></div></section>
    </div>
  );
}