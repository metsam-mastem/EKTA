import { createContext, useContext, useEffect, useMemo, useState, type ReactNode } from "react";
import { seedAtlas } from "./seed";
import { parseAtlas } from "./validation";
import type { AtlasData, ReviewStatus } from "./types";

interface AtlasContextValue {
  atlas: AtlasData;
  ready: boolean;
  imported: boolean;
  importAtlas: (text: string) => { ok: true } | { ok: false; error: string };
  resetAtlas: () => void;
  reviews: Record<string, ReviewStatus>;
  markReview: (id: string, status: ReviewStatus) => void;
  clearReviews: () => void;
}

const AtlasContext = createContext<AtlasContextValue | null>(null);
const ATLAS_KEY = "parseh.atlas.v1";
const REVIEW_KEY = "parseh.reviews.v1";

export function AtlasProvider({ children }: { children: ReactNode }) {
  const [atlas, setAtlas] = useState<AtlasData>(seedAtlas);
  const [reviews, setReviews] = useState<Record<string, ReviewStatus>>({});
  const [ready, setReady] = useState(false);
  const [imported, setImported] = useState(false);

  useEffect(() => {
    try {
      const storedAtlas = localStorage.getItem(ATLAS_KEY);
      const storedReviews = localStorage.getItem(REVIEW_KEY);
      if (storedAtlas) {
        const result = parseAtlas(JSON.parse(storedAtlas));
        if (result.ok) { setAtlas(result.data); setImported(true); }
      }
      if (storedReviews) setReviews(JSON.parse(storedReviews) as Record<string, ReviewStatus>);
    } catch {
      localStorage.removeItem(ATLAS_KEY);
    } finally {
      setReady(true);
    }
  }, []);

  useEffect(() => {
    if (!ready) return;
    try {
      if (imported) localStorage.setItem(ATLAS_KEY, JSON.stringify(atlas));
      localStorage.setItem(REVIEW_KEY, JSON.stringify(reviews));
    } catch {
      // Storage may be unavailable or full; the session still remains usable.
    }
  }, [atlas, imported, ready, reviews]);

  const value = useMemo<AtlasContextValue>(() => ({
    atlas, ready, imported, reviews,
    importAtlas(text) {
      try {
        const result = parseAtlas(JSON.parse(text));
        if (!result.ok) return { ok: false, error: result.error };
        setAtlas(result.data);
        setImported(true);
        return { ok: true };
      } catch {
        return { ok: false, error: "فایل JSON خوانا نیست. ساختار و نگارش فایل را بررسی کنید." };
      }
    },
    resetAtlas() { setAtlas(seedAtlas); setImported(false); localStorage.removeItem(ATLAS_KEY); },
    markReview(id, status) { setReviews((prev) => ({ ...prev, [id]: status })); },
    clearReviews() { setReviews({}); },
  }), [atlas, imported, ready, reviews]);

  return <AtlasContext.Provider value={value}>{children}</AtlasContext.Provider>;
}

export function useAtlas() {
  const value = useContext(AtlasContext);
  if (!value) throw new Error("useAtlas must be used inside AtlasProvider");
  return value;
}