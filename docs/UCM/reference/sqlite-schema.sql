-- EKTA UCM reference SQLite schema (proposal; not yet wired into runtime).
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS ucm_sources (
  id TEXT PRIMARY KEY,
  source_type TEXT NOT NULL,
  source_uri TEXT,
  content_hash TEXT,
  media_type TEXT,
  captured_at TEXT,
  rights_json TEXT NOT NULL DEFAULT '{}',
  metadata_json TEXT NOT NULL DEFAULT '{}'
);

CREATE TABLE IF NOT EXISTS ucm_memories (
  id TEXT PRIMARY KEY,
  record_type TEXT NOT NULL,
  memory_class TEXT,
  canonical_name TEXT,
  domain_refs_json TEXT NOT NULL DEFAULT '[]',
  payload_json TEXT NOT NULL,
  schema_version TEXT NOT NULL,
  lifecycle_status TEXT NOT NULL DEFAULT 'active',
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS ucm_claims (
  id TEXT PRIMARY KEY,
  memory_id TEXT NOT NULL REFERENCES ucm_memories(id),
  statement TEXT NOT NULL,
  epistemic_status TEXT NOT NULL,
  confidence_json TEXT,
  source_anchor_json TEXT,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS ucm_relations (
  id TEXT PRIMARY KEY,
  subject_id TEXT NOT NULL,
  predicate TEXT NOT NULL,
  object_id TEXT NOT NULL,
  provenance_json TEXT NOT NULL DEFAULT '{}',
  temporal_json TEXT NOT NULL DEFAULT '{}'
);

CREATE TABLE IF NOT EXISTS ucm_provenance (
  id TEXT PRIMARY KEY,
  output_id TEXT NOT NULL,
  source_id TEXT REFERENCES ucm_sources(id),
  activity TEXT NOT NULL,
  agent TEXT,
  tool_version TEXT,
  parameters_json TEXT NOT NULL DEFAULT '{}',
  occurred_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS ucm_versions (
  id TEXT PRIMARY KEY,
  record_id TEXT NOT NULL,
  version INTEGER NOT NULL,
  snapshot_json TEXT NOT NULL,
  change_reason TEXT,
  created_at TEXT NOT NULL,
  UNIQUE(record_id, version)
);

CREATE TABLE IF NOT EXISTS ucm_jobs (
  id TEXT PRIMARY KEY,
  source_id TEXT REFERENCES ucm_sources(id),
  stage TEXT NOT NULL,
  status TEXT NOT NULL,
  attempts INTEGER NOT NULL DEFAULT 0,
  error_json TEXT,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);

CREATE VIRTUAL TABLE IF NOT EXISTS ucm_memory_fts USING fts5(
  memory_id UNINDEXED,
  canonical_name,
  searchable_text,
  tokenize='unicode61'
);
