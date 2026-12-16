export type DomainId =
  | "language"
  | "philosophy"
  | "mathematics"
  | "computing"
  | "systems"
  | "design"
  | "cognition"
  | "history";

export type EvidenceKind = "attested" | "interpretation" | "hypothesis" | "metaphor";
export type Confidence = "high" | "medium" | "low" | "uncertain";
export type SourceQuality = "academic" | "dictionary" | "general" | "community" | "project";

export interface Domain {
  id: DomainId;
  label: string;
  english: string;
  description: string;
  index: string;
}

export interface Source {
  id: string;
  title: string;
  url: string;
  quality: SourceQuality;
  qualityLabel: string;
  description: string;
}

export interface Statement {
  text: string;
  evidence: EvidenceKind;
  confidence: Confidence;
  sourceIds: string[];
}

export interface Distinction {
  otherId: string;
  text: string;
}

export interface ChangeLog {
  id: string;
  date: string;
  status: "seeded" | "reviewed" | "proposed";
  note: string;
}

export interface Concept {
  id: string;
  label: string;
  english: string;
  transliteration?: string;
  domain: DomainId;
  domains: DomainId[];
  definition: string;
  domainDefinitions: { domain: string; text: string }[];
  history: Statement[];
  synonyms: string[];
  antonyms: string[];
  distinctions: Distinction[];
  examples: string[];
  applications: string[];
  sourceIds: string[];
  changes: ChangeLog[];
  featured?: boolean;
}

export type RelationKind = "related" | "broader" | "contrast" | "flow" | "metaphor";
export interface Relation {
  id: string;
  source: string;
  target: string;
  kind: RelationKind;
  label: string;
  evidence: EvidenceKind;
}

export interface Flashcard {
  id: string;
  front: string;
  back: string;
  conceptId: string;
}

export interface AtlasData {
  version: 1;
  concepts: Concept[];
  relations: Relation[];
  sources: Source[];
  domains: Domain[];
  flashcards: Flashcard[];
}

export type ReviewStatus = "known" | "unknown";