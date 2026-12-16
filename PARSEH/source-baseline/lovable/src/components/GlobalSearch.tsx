import { useEffect, useRef, useState } from "react";
import { Link } from "@tanstack/react-router";
import { ArrowUpLeft, Search, X } from "lucide-react";
import { useAtlas } from "@/lib/atlas-context";
import { domainLabel } from "@/lib/domains";
import { normalizePersian, searchConcepts } from "@/lib/search";

export function GlobalSearch() {
  const { atlas } = useAtlas();
  const [open, setOpen] = useState(false);
  const [query, setQuery] = useState("");
  const inputRef = useRef<HTMLInputElement>(null);
  const results = searchConcepts(atlas.concepts, query).slice(0, 9);

  useEffect(() => {
    const onKey = (event: KeyboardEvent) => {
      if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "k") {
        event.preventDefault(); setOpen((value) => !value);
      }
      if (event.key === "Escape") setOpen(false);
    };
    document.addEventListener("keydown", onKey);
    return () => document.removeEventListener("keydown", onKey);
  }, []);

  useEffect(() => { if (open) inputRef.current?.focus(); }, [open]);

  return (
    <>
      <button className="search-trigger" onClick={() => setOpen(true)} aria-label="جستجو در همه مفاهیم">
        <Search size={16} /><span>جستجو در اطلس…</span><kbd>⌘ K</kbd>
      </button>
      {open && <div className="dialog-backdrop" role="presentation" onMouseDown={(event) => { if (event.currentTarget === event.target) setOpen(false); }}>
        <section className="search-dialog" role="dialog" aria-modal="true" aria-label="جستجوی مفاهیم">
          <div className="search-input-row">
            <Search size={20} />
            <input ref={inputRef} value={query} onChange={(event) => setQuery(event.target.value)} placeholder="واژه، معادل انگلیسی یا تعریف…" aria-label="عبارت جستجو" />
            <button className="icon-button" onClick={() => setOpen(false)} aria-label="بستن جستجو"><X size={18} /></button>
          </div>
          <div className="search-results" aria-live="polite">
            <div className="micro-label">{query ? `${results.length.toLocaleString("fa-IR")} نتیجه` : "برای شروع، واژه‌ای بنویسید"}</div>
            {results.map((concept, index) => (
              <Link key={concept.id} to="/concepts/$conceptId" params={{ conceptId: concept.id }} onClick={() => { setOpen(false); setQuery(""); }} className="search-result">
                <span className="result-index">{String(index + 1).padStart(2, "0")}</span>
                <span><strong>{concept.label}</strong><small>{concept.english} · {domainLabel(concept.domain)}</small></span>
                <ArrowUpLeft size={16} />
              </Link>
            ))}
            {query && !results.length && <div className="empty-state">مفهومی با «{normalizePersian(query)}» پیدا نشد. املای دیگری را آزمایش کنید.</div>}
          </div>
        </section>
      </div>}
    </>
  );
}