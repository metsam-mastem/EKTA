import { Link } from "@tanstack/react-router";
import { ArrowUpLeft, BookOpen, ExternalLink, GitBranch, Layers3 } from "lucide-react";
import { useAtlas } from "@/lib/atlas-context";
import { domainLabel } from "@/lib/domains";
import type { Concept, EvidenceKind, Confidence } from "@/lib/types";

const evidenceLabels: Record<EvidenceKind, string> = { attested: "شواهد مستند", interpretation: "تفسیر", hypothesis: "فرضیه / نامطمئن", metaphor: "استعاره برند" };
const confidenceLabels: Record<Confidence, string> = { high: "اطمینان بالا", medium: "اطمینان متوسط", low: "اطمینان پایین", uncertain: "قطعی نیست" };

export function EvidenceBadge({ kind }: { kind: EvidenceKind }) {
  return <span className={`evidence-badge evidence-${kind}`}>{evidenceLabels[kind]}</span>;
}

export function ConceptDetail({ concept, compact = false }: { concept: Concept; compact?: boolean }) {
  const { atlas } = useAtlas();
  const related = atlas.relations.filter((relation) => relation.source === concept.id || relation.target === concept.id).map((relation) => ({ relation, concept: atlas.concepts.find((item) => item.id === (relation.source === concept.id ? relation.target : relation.source)) })).filter((item) => item.concept !== undefined);
  const conceptSources = concept.sourceIds.map((id) => atlas.sources.find((source) => source.id === id)).filter((source) => source !== undefined);
  const relatedByIds = (ids: string[]) => ids.map((id) => atlas.concepts.find((item) => item.id === id)).filter((item) => item !== undefined);

  return (
    <article className={`concept-detail ${compact ? "concept-compact" : ""}`}>
      <header className="concept-hero">
        <div className="concept-domains">{concept.domains.map((domain) => <span key={domain}>{domainLabel(domain)}</span>)}</div>
        <h1>{concept.label}</h1>
        <div className="concept-equivalent" dir="ltr">{concept.transliteration && <span>{concept.transliteration}</span>}<span>{concept.english}</span></div>
        <p className="concept-definition">{concept.definition}</p>
        {!compact && <div className="concept-actions"><Link className="button button-primary" to="/graph" search={{ selected: concept.id, domain: "all", mode: "graph" }}>دیدن در گراف <GitBranch size={16} /></Link><Link className="button button-ghost" to="/flashcards">مرور در فلش‌کارت <BookOpen size={16} /></Link></div>}
      </header>

      <section className="detail-section"><div className="section-label"><Layers3 size={15} />تعریف‌های رشته‌ای</div><dl className="domain-definitions">{concept.domainDefinitions.map((item) => <div key={item.domain}><dt>{item.domain}</dt><dd>{item.text}</dd></div>)}</dl></section>
      <section className="detail-section"><div className="section-label">تاریخ، ریشه و جایگاه گزاره</div><div className="statement-list">{concept.history.map((statement, index) => <div className="statement" key={index}><div className="statement-badges"><EvidenceBadge kind={statement.evidence} /><span className={`confidence confidence-${statement.confidence}`}>{confidenceLabels[statement.confidence]}</span></div><p>{statement.text}</p>{statement.sourceIds.length > 0 && <div className="inline-refs">{statement.sourceIds.map((id) => { const source = atlas.sources.find((item) => item.id === id); return source ? <a key={id} href={source.url} target={source.url.startsWith("http") ? "_blank" : undefined} rel="noreferrer">[{source.title}]</a> : null; })}</div>}</div>)}</div></section>

      <div className="detail-two-columns">
        <section className="detail-section"><div className="section-label">هم‌معناها</div>{concept.synonyms.length ? <ul className="text-list">{concept.synonyms.map((text) => <li key={text}>{text}</li>)}</ul> : <p className="not-recorded">هنوز هم‌معنای مستندی ثبت نشده است.</p>}</section>
        <section className="detail-section"><div className="section-label">متضادها</div>{concept.antonyms.length ? <ul className="text-list">{concept.antonyms.map((text) => <li key={text}>{text}</li>)}</ul> : <p className="not-recorded">متضاد بدون بافت مشخص ثبت نمی‌شود.</p>}</section>
      </div>
      {concept.distinctions.length > 0 && <section className="detail-section distinction-section"><div className="section-label">تمایز از واژه‌های نزدیک</div>{concept.distinctions.map((item) => { const other = atlas.concepts.find((entry) => entry.id === item.otherId); return <div className="distinction" key={item.otherId}>{other && <Link to="/concepts/$conceptId" params={{ conceptId: other.id }}>{other.label}<ArrowUpLeft size={14} /></Link>}<p>{item.text}</p></div>; })}</section>}
      <section className="detail-section"><div className="section-label">مفاهیم مرتبط</div><div className="related-concepts">{related.map(({ relation, concept: item }) => <Link key={relation.id} to="/concepts/$conceptId" params={{ conceptId: item!.id }}><span>{item!.label}</span><small>{relation.label}</small><ArrowUpLeft size={15} /></Link>)}</div></section>
      <div className="detail-two-columns"><section className="detail-section"><div className="section-label">مثال‌ها</div><ul className="text-list">{concept.examples.map((text) => <li key={text}>{text}</li>)}</ul></section><section className="detail-section"><div className="section-label">کاربردهای عملی</div><ul className="text-list">{concept.applications.map((text) => <li key={text}>{text}</li>)}</ul></section></div>
      <section className="detail-section"><div className="section-label">پیوندهای میان‌رشته‌ای</div><div className="related-concepts">{relatedByIds(concept.domains.flatMap((domain) => atlas.concepts.filter((item) => item.id !== concept.id && item.domain === domain).slice(0, 2).map((item) => item.id))).map((item) => <Link key={item.id} to="/concepts/$conceptId" params={{ conceptId: item.id }}><span>{item.label}</span><small>{domainLabel(item.domain)}</small><ArrowUpLeft size={15} /></Link>)}</div></section>
      <section className="detail-section"><div className="section-label">ارجاع‌ها</div><ol className="source-reference-list">{conceptSources.map((source) => <li key={source.id}><a href={source.url} target={source.url.startsWith("http") ? "_blank" : undefined} rel="noreferrer">{source.title}<ExternalLink size={13} /></a><span className={`source-quality quality-${source.quality}`}>{source.qualityLabel}</span><p>{source.description}</p></li>)}</ol></section>
      <section className="detail-section change-section"><div className="section-label">وضعیت و تاریخچه تغییر</div>{concept.changes.map((change) => <div className="change-row" key={change.id}><time>{change.date}</time><span className="change-status">{change.status === "seeded" ? "مدخل اولیه" : change.status === "reviewed" ? "بازبینی‌شده" : "پیشنهادی"}</span><p>{change.note}</p></div>)}</section>
    </article>
  );
}