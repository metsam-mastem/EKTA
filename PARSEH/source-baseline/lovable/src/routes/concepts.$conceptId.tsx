import { createFileRoute, Link, notFound } from "@tanstack/react-router";
import { ArrowRight } from "lucide-react";
import { ConceptDetail } from "@/components/ConceptDetail";
import { useAtlas } from "@/lib/atlas-context";

export const Route = createFileRoute("/concepts/$conceptId")({
  head: ({ params }) => ({ meta: [{ title: `${params.conceptId} — اطلس پارسه` }, { name: "description", content: "مدخل ساختاریافته مفهوم با شواهد، تمایزها و روابط میان‌رشته‌ای در پارسه." }, { property: "og:title", content: "مدخل مفهوم — پارسه" }, { property: "og:description", content: "تعریف، تمایز، شواهد و روابط مفهوم." }, { property: "og:type", content: "article" }, { name: "twitter:card", content: "summary_large_image" }] }),
  component: ConceptPage,
  notFoundComponent: ConceptNotFound,
});

function ConceptPage() {
  const { conceptId } = Route.useParams();
  const { atlas } = useAtlas();
  const concept = atlas.concepts.find((item) => item.id === conceptId);
  if (!concept) throw notFound();
  return <div className="page concept-page"><Link to="/atlas" className="concept-back"><ArrowRight size={14} />بازگشت به اطلس</Link><ConceptDetail concept={concept} /></div>;
}

function ConceptNotFound() {
  const { conceptId } = Route.useParams();
  return <div className="page"><div className="empty-state">مدخل «{conceptId}» در این اطلس وجود ندارد.<br /><br /><Link className="button" to="/atlas">بازگشت به اطلس</Link></div></div>;
}