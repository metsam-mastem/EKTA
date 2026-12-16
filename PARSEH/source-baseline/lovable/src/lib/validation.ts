import { z } from "zod";
import type { AtlasData } from "./types";

const domainId = z.enum(["language", "philosophy", "mathematics", "computing", "systems", "design", "cognition", "history"]);
const statement = z.object({ text: z.string().min(1), evidence: z.enum(["attested", "interpretation", "hypothesis", "metaphor"]), confidence: z.enum(["high", "medium", "low", "uncertain"]), sourceIds: z.string().array() });
const concept = z.object({
  id: z.string().min(1), label: z.string().min(1), english: z.string(), transliteration: z.string().optional(),
  domain: domainId, domains: domainId.array(), definition: z.string().min(1),
  domainDefinitions: z.object({ domain: z.string(), text: z.string() }).array(),
  history: statement.array(), synonyms: z.string().array(), antonyms: z.string().array(),
  distinctions: z.object({ otherId: z.string(), text: z.string() }).array(), examples: z.string().array(),
  applications: z.string().array(), sourceIds: z.string().array(),
  changes: z.object({ id: z.string(), date: z.string(), status: z.enum(["seeded", "reviewed", "proposed"]), note: z.string() }).array(),
  featured: z.boolean().optional(),
});
export const atlasSchema = z.object({
  version: z.literal(1),
  concepts: concept.array(),
  relations: z.object({ id: z.string(), source: z.string(), target: z.string(), kind: z.enum(["related", "broader", "contrast", "flow", "metaphor"]), label: z.string(), evidence: z.enum(["attested", "interpretation", "hypothesis", "metaphor"]) }).array(),
  sources: z.object({ id: z.string(), title: z.string(), url: z.string(), quality: z.enum(["academic", "dictionary", "general", "community", "project"]), qualityLabel: z.string(), description: z.string() }).array(),
  domains: z.object({ id: domainId, label: z.string(), english: z.string(), description: z.string(), index: z.string() }).array(),
  flashcards: z.object({ id: z.string(), front: z.string(), back: z.string(), conceptId: z.string() }).array(),
});

export function parseAtlas(value: unknown): { ok: true; data: AtlasData } | { ok: false; error: string } {
  const result = atlasSchema.safeParse(value);
  if (!result.success) return { ok: false, error: "ساختار داده با مدل پارسه نخواند؛ همه مفاهیم، منابع و روابط لازم باید موجود باشند." };
  const ids = result.data.concepts.map((item) => item.id);
  if (new Set(ids).size !== ids.length) return { ok: false, error: "شناسه مفاهیم باید یکتا باشد." };
  const known = new Set(ids);
  if (result.data.relations.some((edge) => !known.has(edge.source) || !known.has(edge.target))) return { ok: false, error: "دست‌کم یک رابطه به مفهومی ناشناخته اشاره می‌کند." };
  if (result.data.flashcards.some((card) => !known.has(card.conceptId))) return { ok: false, error: "دست‌کم یک کارت به مفهومی ناشناخته اشاره می‌کند." };
  return { ok: true, data: result.data as AtlasData };
}

export function atlasToMarkdown(atlas: AtlasData): string {
  const lines = ["# پارسه — عکس‌الحال اطلس", "", `نسخه داده: ${atlas.version} · ${atlas.concepts.length} مفهوم`, "", "> حقایق، تفسیرها، فرضیه‌ها و استعاره‌های برند در این اطلس جدا برچسب‌گذاری شده‌اند.", ""];
  for (const item of atlas.concepts) {
    lines.push(`## ${item.label}`, "", `**${item.english}**${item.transliteration ? ` · ${item.transliteration}` : ""}`, "", item.definition, "");
    for (const note of item.history) lines.push(`- **${note.evidence} / ${note.confidence}:** ${note.text}`);
    if (item.sourceIds.length) {
      const refs = item.sourceIds.map((id) => atlas.sources.find((source) => source.id === id)).filter((source) => source !== undefined).map((source) => `[${source.title}](${source.url})`);
      lines.push("", "منابع: " + refs.join(" · "));
    }
    lines.push("");
  }
  return lines.join("\n");
}