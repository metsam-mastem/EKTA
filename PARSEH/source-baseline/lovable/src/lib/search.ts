import type { Concept } from "./types";

export function normalizePersian(value: string) {
  return value.trim().toLocaleLowerCase("fa-IR").replace(/ي/g, "ی").replace(/ك/g, "ک").replace(/[\u064B-\u065F]/g, "").replace(/\s+/g, " ");
}

export function searchConcepts(concepts: Concept[], query: string) {
  const normalized = normalizePersian(query);
  if (!normalized) return concepts;
  return concepts.filter((concept) => normalizePersian([concept.label, concept.english, concept.transliteration ?? "", concept.definition, ...concept.synonyms].join(" ")).includes(normalized)).sort((a, b) => {
    const aLabel = normalizePersian(a.label).startsWith(normalized) ? 0 : 1;
    const bLabel = normalizePersian(b.label).startsWith(normalized) ? 0 : 1;
    return aLabel - bLabel || a.label.localeCompare(b.label, "fa");
  });
}