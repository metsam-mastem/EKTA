import { createFileRoute, Link } from "@tanstack/react-router";
import { ArrowUpLeft, GitBranch, ListTree, Route as RouteIcon } from "lucide-react";
import { z } from "zod";
import { useAtlas } from "@/lib/atlas-context";
import { PageHeader } from "@/components/PageHeader";
import { KnowledgeGraph } from "@/components/KnowledgeGraph";
import { findPath } from "@/lib/graph";

const graphSearch = z.object({ selected: z.string().default("knowledge-graph").catch("knowledge-graph"), domain: z.string().default("all").catch("all"), mode: z.string().default("graph").catch("graph") });
export const Route = createFileRoute("/graph")({
  validateSearch: graphSearch,
  head: () => ({ meta: [{ title: "گراف دانش — پارسه" }, { name: "description", content: "نمایش تعاملی مفاهیم، روابط، مسیرها و ساختار درختی اطلس پارسه." }, { property: "og:title", content: "گراف دانش — پارسه" }, { property: "og:description", content: "کاوش روابط مفاهیم با گراف، درخت و مسیر." }, { property: "og:type", content: "website" }, { name: "twitter:card", content: "summary_large_image" }] }),
  component: GraphPage,
});

function GraphPage() {
  const { atlas } = useAtlas();
  const { selected, domain, mode } = Route.useSearch();
  const navigate = Route.useNavigate();
  const [start, end] = ["source", "artifact"];
  const filtered = domain === "all" ? atlas.concepts : atlas.concepts.filter((concept) => concept.domains.some((item) => item === domain));
  const current = atlas.concepts.find((concept) => concept.id === selected);
  const path = mode === "path" ? findPath(start, end, atlas.relations) : [];
  const related = current ? atlas.relations.filter((edge) => edge.source === current.id || edge.target === current.id).map((edge) => ({ edge, concept: atlas.concepts.find((item) => item.id === (edge.source === current.id ? edge.target : edge.source)) })).filter((item) => item.concept !== undefined) : [];
  const setMode = (value: string) => navigate({ search: (prev) => ({ ...prev, mode: value }) });
  return <div className="page graph-page"><PageHeader eyebrow="NETWORK / RELATIONS" title="گراف دانش" english="Knowledge Graph" description="راس‌ها مفاهیم‌اند و یال‌ها نوع پیوند را نشان می‌دهند. برای کاوش، گره را انتخاب کنید، صفحه را بکشید یا بزرگ‌نمایی کنید." />
    <div className="graph-toolbar"><div className="segmented" aria-label="نوع نمایش"><button className={mode === "graph" ? "segment-active" : ""} onClick={() => setMode("graph")}><GitBranch size={13} /> گراف</button><button className={mode === "tree" ? "segment-active" : ""} onClick={() => setMode("tree")}><ListTree size={13} /> درخت</button><button className={mode === "path" ? "segment-active" : ""} onClick={() => setMode("path")}><RouteIcon size={13} /> مسیر</button></div><select className="domain-filter" aria-label="پالایش گراف بر اساس قلمرو" value={domain} onChange={(event) => navigate({ search: (prev) => ({ ...prev, domain: event.target.value }) })}><option value="all">همه قلمروها</option>{atlas.domains.map((item) => <option value={item.id} key={item.id}>{item.label}</option>)}</select><span className="result-count">{filtered.length.toLocaleString("fa-IR")} راس قابل نمایش</span></div>
    {mode === "path" && <section className="path-panel"><div className="path-controls"><label>آغاز مسیر<select aria-label="آغاز مسیر" value={start} disabled><option value="source">سرچشمه</option></select></label><label>پایان مسیر<select aria-label="پایان مسیر" value={end} disabled><option value="artifact">آرتیفکت</option></select></label><span className="result-count">مسیر نمونه در روایت پیشنهادی · نه اثبات رابطه ریشه‌ای</span></div>{path.length ? <div className="path-result">{path.map((id, index) => <span key={id} style={{ display: "contents" }}>{index > 0 && <span>←</span>}<button onClick={() => navigate({ search: (prev) => ({ ...prev, selected: id }) })}>{atlas.concepts.find((concept) => concept.id === id)?.label}</button></span>)}</div> : <p>مسیری بین این دو مفهوم ثبت نشده است.</p>}</section>}
    {mode !== "tree" ? <div className="graph-workspace"><KnowledgeGraph concepts={filtered} relations={atlas.relations} selected={selected} path={path} onSelect={(id) => navigate({ search: (prev) => ({ ...prev, selected: id }) })} /><aside className="graph-aside">{current ? <><span className="eyebrow">گره انتخاب‌شده</span><h2>{current.label}</h2><div className="aside-english">{current.english}</div><p>{current.definition}</p><Link to="/concepts/$conceptId" params={{ conceptId: current.id }} className="text-link">مدخل کامل <ArrowUpLeft size={14} /></Link><div className="aside-list">{related.slice(0, 8).map(({ edge, concept }) => <button key={edge.id} onClick={() => navigate({ search: (prev) => ({ ...prev, selected: concept!.id }) })}><span>{concept!.label}</span><small>{edge.label}</small></button>)}</div></> : <p>یک گره را انتخاب کنید.</p>}</aside></div> : <div className="tree-view">{atlas.domains.map((item) => <section className="tree-domain" key={item.id}><h3>{item.index} / {item.label}</h3><div className="tree-items">{filtered.filter((concept) => concept.domains.includes(item.id)).map((concept) => <button key={concept.id} onClick={() => navigate({ search: (prev) => ({ ...prev, selected: concept.id, mode: "graph" }) })}>{concept.label}</button>)}</div></section>)}</div>}
  </div>;
}