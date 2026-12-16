import { useState } from "react";
import { createFileRoute, Link } from "@tanstack/react-router";
import { ChevronDown, ChevronUp } from "lucide-react";
import { useAtlas } from "@/lib/atlas-context";
import { PageHeader } from "@/components/PageHeader";

export const Route = createFileRoute("/taxonomy")({
  head: () => ({ meta: [{ title: "رده‌بندی — پارسه" }, { name: "description", content: "هشت قلمرو برای سازمان‌دهی مفاهیم و روابط میان‌رشته‌ای در پارسه." }, { property: "og:title", content: "رده‌بندی — پارسه" }, { property: "og:description", content: "هشت قلمرو برای سازمان‌دهی مفاهیم." }, { property: "og:type", content: "website" }, { name: "twitter:card", content: "summary_large_image" }] }),
  component: TaxonomyPage,
});

function TaxonomyPage() {
  const { atlas } = useAtlas();
  const [open, setOpen] = useState<string[]>(["language"]);
  return <div className="page"><PageHeader eyebrow="STRUCTURE / 08 DOMAINS" title="رده‌بندی" english="Taxonomy" description="قلمروها ابزار ناوبری‌اند، نه دیوار میان دانش‌ها. یک مفهوم می‌تواند به چند قلمرو تعلق داشته باشد؛ روابط عرضی در گراف دیده می‌شوند." />
    <div className="taxonomy-list">{atlas.domains.map((domain) => { const items = atlas.concepts.filter((concept) => concept.domains.includes(domain.id)); const expanded = open.includes(domain.id); return <section className="taxonomy-row" key={domain.id}><button className="taxonomy-trigger" onClick={() => setOpen((prev) => expanded ? prev.filter((id) => id !== domain.id) : [...prev, domain.id])} aria-expanded={expanded}><span className="tax-index">{domain.index}</span><h2>{domain.label}<small>{domain.english}</small></h2><p>{domain.description}</p><span className="taxonomy-count">{items.length.toLocaleString("fa-IR")} {expanded ? <ChevronUp size={15} /> : <ChevronDown size={15} />}</span></button>{expanded && <div className="taxonomy-content">{items.map((concept) => <Link key={concept.id} to="/concepts/$conceptId" params={{ conceptId: concept.id }}><span>{concept.label}</span><span>{concept.english}</span></Link>)}</div>}</section>; })}</div>
  </div>;
}