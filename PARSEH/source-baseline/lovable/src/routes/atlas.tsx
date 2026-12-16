import { createFileRoute, Link } from "@tanstack/react-router";
import { Search, X } from "lucide-react";
import { z } from "zod";
import { useAtlas } from "@/lib/atlas-context";
import { searchConcepts } from "@/lib/search";
import { PageHeader } from "@/components/PageHeader";
import { ConceptDetail } from "@/components/ConceptDetail";

const atlasSearch = z.object({ q: z.string().default("").catch(""), domain: z.string().default("all").catch("all"), selected: z.string().optional() });
export const Route = createFileRoute("/atlas")({
  validateSearch: atlasSearch,
  head: () => ({ meta: [{ title: "اطلس مفاهیم — پارسه" }, { name: "description", content: "جستجو و بررسی مدخل‌های ساختاریافته مفاهیم در اطلس پارسه." }, { property: "og:title", content: "اطلس مفاهیم — پارسه" }, { property: "og:description", content: "جستجو و بررسی مدخل‌های ساختاریافته مفاهیم." }, { property: "og:type", content: "website" }, { name: "twitter:card", content: "summary_large_image" }] }),
  component: AtlasPage,
});

function AtlasPage() {
  const { atlas } = useAtlas();
  const { q, domain, selected } = Route.useSearch();
  const navigate = Route.useNavigate();
  const matchingDomain = atlas.domains.some((item) => item.id === domain) ? domain : "all";
  const filtered = searchConcepts(atlas.concepts, q).filter((concept) => matchingDomain === "all" || concept.domains.some((item) => item === matchingDomain));
  const selectedConcept = atlas.concepts.find((concept) => concept.id === selected);
  const update = (next: { q?: string; domain?: string; selected?: string }) => navigate({ search: (prev) => ({ ...prev, ...next }) });

  return <div className="page">
    <PageHeader eyebrow="COLLECTION / 01" title="اطلس مفاهیم" english="Concept Atlas" description="هر واژه یک مدخل است: تعریف، بافت رشته‌ای، تمایزها، شواهد و روابط. جستجو در عنوان، معادل و متن تعریف انجام می‌شود." />
    <div className="atlas-toolbar"><div className="atlas-search"><Search size={16} /><input value={q} onChange={(event) => update({ q: event.target.value })} aria-label="جستجو در اطلس" placeholder="جستجو: جریان، graph، معنا…" /></div><select className="domain-filter" value={matchingDomain} onChange={(event) => update({ domain: event.target.value })} aria-label="پالایش قلمرو"><option value="all">همه قلمروها</option>{atlas.domains.map((item) => <option value={item.id} key={item.id}>{item.label}</option>)}</select></div>
    <div className="result-count">{filtered.length.toLocaleString("fa-IR")} مفهوم از {atlas.concepts.length.toLocaleString("fa-IR")} · مرتب‌شده بر اساس تطبیق جستجو</div>
    <div className="atlas-layout"><section aria-label="فهرست مفاهیم"><div className="atlas-table"><div className="atlas-table-head"><span>شماره</span><span>مفهوم</span><span>قلمرو اصلی</span></div>{filtered.map((concept, index) => <button key={concept.id} className={`concept-row ${selected === concept.id ? "concept-row-selected" : ""}`} onClick={() => update({ selected: concept.id })} aria-label={`بازکردن مدخل ${concept.label}`}><span className="row-index">{String(index + 1).padStart(2, "0")}</span><span><strong>{concept.label}</strong><small>{concept.english}</small></span><span className="row-domain">{atlas.domains.find((item) => item.id === concept.domain)?.label}</span></button>)}{!filtered.length && <div className="empty-state">نتیجه‌ای پیدا نشد. عبارت یا قلمرو را تغییر دهید.</div>}</div></section>
      {selectedConcept && <aside className="drawer" aria-label={`مدخل ${selectedConcept.label}`}><div className="drawer-header"><span>مدخل مفهوم</span><button className="icon-button" onClick={() => navigate({ search: (prev) => ({ q: prev.q, domain: prev.domain }) })} aria-label="بستن مدخل"><X size={16} /></button></div><ConceptDetail concept={selectedConcept} compact /><div className="drawer-footer"><Link to="/concepts/$conceptId" params={{ conceptId: selectedConcept.id }} className="button button-ghost">بازکردن صفحه کامل مدخل</Link></div></aside>}
    </div>
  </div>;
}