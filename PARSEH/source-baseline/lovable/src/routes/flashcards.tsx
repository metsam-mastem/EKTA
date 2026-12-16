import { useEffect, useMemo, useState } from "react";
import { createFileRoute, Link } from "@tanstack/react-router";
import { ArrowLeft, RotateCcw, Shuffle } from "lucide-react";
import { useAtlas } from "@/lib/atlas-context";
import { PageHeader } from "@/components/PageHeader";

export const Route = createFileRoute("/flashcards")({
  head: () => ({ meta: [{ title: "فلش‌کارت‌ها — پارسه" }, { name: "description", content: "مرور مفاهیم اطلس با کارت‌های فارسی، برزدن، ارزیابی و پیشرفت ذخیره‌شده." }, { property: "og:title", content: "فلش‌کارت‌ها — پارسه" }, { property: "og:description", content: "یادگیری فعال مفاهیم اطلس پارسه." }, { property: "og:type", content: "website" }, { name: "twitter:card", content: "summary_large_image" }] }),
  component: FlashcardsPage,
});

function FlashcardsPage() {
  const { atlas, reviews, markReview, clearReviews } = useAtlas();
  const [order, setOrder] = useState(() => atlas.flashcards.map((card) => card.id));
  const [index, setIndex] = useState(0);
  const [flipped, setFlipped] = useState(false);
  const cards = useMemo(() => order.map((id) => atlas.flashcards.find((card) => card.id === id)).filter((card) => card !== undefined), [atlas.flashcards, order]);
  const card = cards[Math.min(index, Math.max(0, cards.length - 1))];
  const known = cards.filter((item) => reviews[item.id] === "known").length;
  const unknown = cards.filter((item) => reviews[item.id] === "unknown").length;

  const review = (status: "known" | "unknown") => {
    if (!card) return;
    markReview(card.id, status);
    setFlipped(false);
    setIndex((value) => (value + 1) % Math.max(cards.length, 1));
  };
  const shuffle = () => {
    const shuffled = [...order];
    for (let i = shuffled.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [shuffled[i], shuffled[j]] = [shuffled[j]!, shuffled[i]!]; }
    setOrder(shuffled); setIndex(0); setFlipped(false);
  };
  const reset = () => { clearReviews(); setIndex(0); setFlipped(false); };

  useEffect(() => {
    const onKey = (event: KeyboardEvent) => {
      if (event.target instanceof HTMLInputElement || event.target instanceof HTMLSelectElement) return;
      if (event.code === "Space") { event.preventDefault(); setFlipped((value) => !value); }
      if (event.key === "ArrowLeft") { event.preventDefault(); setFlipped(false); setIndex((value) => (value + 1) % Math.max(cards.length, 1)); }
    };
    document.addEventListener("keydown", onKey);
    return () => document.removeEventListener("keydown", onKey);
  }, [cards.length]);

  return <div className="page"><PageHeader eyebrow="STUDY / ACTIVE RECALL" title="فلش‌کارت‌ها" english="Flashcards" description="پاسخ را پیش از ورق‌زدن به یاد بیاورید. ارزیابی شما در همین دستگاه نگه‌داری می‌شود و میان نشست‌ها باقی می‌ماند." actions={<button className="button" onClick={shuffle}><Shuffle size={15} />برزدن دسته</button>} />
    <div className="study-layout"><section className="study-stage" aria-label="جلسه مرور"><div className="study-meta"><span>کارت {Math.min(index + 1, cards.length).toLocaleString("fa-IR")} از {cards.length.toLocaleString("fa-IR")}</span><span>{Object.keys(reviews).length.toLocaleString("fa-IR")} پاسخ ثبت‌شده</span></div><div className="progress-track" aria-label="پیشرفت مرور"><div className="progress-fill" style={{ width: `${cards.length ? ((known + unknown) / cards.length) * 100 : 0}%` }} /></div>
      {card ? <><button className="flashcard" onClick={() => setFlipped((value) => !value)} aria-label={flipped ? "نمایش پرسش کارت" : "نمایش پاسخ کارت"} aria-pressed={flipped}><span className="flashcard-top"><span>{flipped ? "پاسخ / ANSWER" : "پرسش / QUESTION"}</span><span>{atlas.concepts.find((item) => item.id === card.conceptId)?.english}</span></span><span className="flashcard-content">{flipped ? <p>{card.back}</p> : <h2>{card.front}</h2>}</span><span className="flashcard-hint"><RotateCcw size={13} />{flipped ? "برای بازگشت به پرسش کلیک کنید" : "برای دیدن پاسخ کلیک کنید"}</span></button><div className="review-actions"><button className="button review-unknown" onClick={() => review("unknown")}>هنوز نمی‌دانم</button><button className="button review-known" onClick={() => review("known")}>می‌دانم <ArrowLeft size={15} /></button></div><Link className="concept-back" to="/concepts/$conceptId" params={{ conceptId: card.conceptId }}>مطالعه مدخل کامل مفهوم <ArrowLeft size={13} /></Link></> : <div className="empty-state">این اطلس هنوز فلش‌کارتی ندارد.</div>}
      <p className="keyboard-note">Space برای ورق‌زدن · ← برای کارت بعدی</p></section>
      <aside className="study-sidebar"><h2>وضعیت این دسته</h2><div className="study-stat"><span>می‌دانم</span><strong>{known.toLocaleString("fa-IR")}</strong></div><div className="study-stat"><span>نیاز به مرور</span><strong>{unknown.toLocaleString("fa-IR")}</strong></div><div className="study-stat"><span>پاسخ‌داده‌نشده</span><strong>{Math.max(0, cards.length - known - unknown).toLocaleString("fa-IR")}</strong></div><div className="study-tools"><button className="button" onClick={shuffle}><Shuffle size={14} />ترتیب تازه</button><button className="button button-ghost" onClick={reset}><RotateCcw size={14} />پاک‌کردن ارزیابی‌ها</button></div><p className="study-note">برزدن ترتیب فعلی را تغییر می‌دهد؛ ارزیابی‌ها حفظ می‌شوند. برای شروع کاملاً تازه، ارزیابی‌ها را پاک کنید.</p></aside>
    </div></div>;
}