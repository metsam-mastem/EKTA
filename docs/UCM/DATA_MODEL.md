# UCM Canonical Data Model

**Document ID:** EKTA-UCM-DATA-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Entity families

| Family | Purpose |
|---|---|
| MemoryRecord | canonical envelope for a memory |
| SourceRecord | immutable source identity and acquisition metadata |
| EntityRecord | person, object, organization, place or concept reference |
| EventRecord | occurrence with temporal context |
| ClaimRecord | proposition with epistemic status |
| EvidenceRecord | supporting or opposing evidence |
| RelationRecord | typed edge between stable IDs |
| MediaAssetRecord | binary asset and extracted derivatives |
| AnnotationRecord | anchored note or extraction over a source segment |
| ContextRecord | session, project, environment or situation |
| TransformationRecord | processing activity and tool/model/policy metadata |
| VersionRecord | immutable revision/snapshot and change reason |

## 2. Canonical envelope example

See the machine-readable [JSON Schema](../../schemas/ucm/memory-record.schema.json). A conceptual record:

```json
{
  "ucm_version": "0.1.0",
  "id": "urn:ekta:ucm:memory:019b0000-0000-7000-8000-000000000001",
  "record_type": "memory",
  "memory_class": "episodic",
  "domain_refs": [],
  "identity": {
    "canonical_name": "Example engineering decision",
    "aliases": []
  },
  "content": {
    "media_type": "text/markdown",
    "language": ["en"],
    "text": "Decision recorded during a project session."
  },
  "temporal": {
    "occurred_at": null,
    "recorded_at": "2026-12-16T00:00:00Z",
    "valid_from": null,
    "valid_until": null
  },
  "provenance": {
    "source_ids": ["urn:ekta:ucm:source:019b0000-0000-7000-8000-000000000002"],
    "transformation_ids": []
  },
  "relations": [],
  "epistemics": {
    "status": "reported",
    "confidence": null,
    "evidence_ids": []
  },
  "integrity": {
    "algorithm": "sha256",
    "digest": null
  },
  "lifecycle": {
    "status": "active",
    "supersedes": []
  },
  "extensions": {}
}
```

Example timestamps and identifiers are illustrative, not actual user records.

## 3. Memory taxonomy

Initial memory classes: working, episodic, semantic, procedural, prospective, autobiographical, organizational, project, conversational, agent, visual, audio, video, spatial, temporal and sensor. This is an extensible classification proposal, not a closed enum.

A record can have multiple domain references and modality derivatives. Avoid forcing one record into one exclusive category.

## 4. Claims and evidence

Claims are first-class records or embedded claim objects with stable IDs. A claim stores statement, language, epistemic status, source span, evidence references, confidence dimensions, valid time and review state. Evidence may support, qualify or refute a claim. Preserve disagreement.

## 5. Media

Store binary payload outside the relational row. The record carries asset ID, digest, MIME type, size, acquisition metadata, rights, extraction tool/version, timecode/page/region anchors and derivative IDs. Never treat an embedding or transcript as a substitute for the original media.

## 6. Relations

Relations are typed edges with subject ID, predicate, object ID, provenance, confidence/review state and optional temporal validity. Use EKTA's relation registry; propose changes through its governance workflow.

## 7. Versioning

Append immutable version snapshots or change events. A correction creates a new version and audit event. Superseded records remain addressable unless a valid deletion policy requires removal. Deletion must account for source copies, backups and derived indexes.

## 8. Identity resolution

Distinguish exact identity, probable match and unresolved candidate. Alias tables do not prove identity. Entity merges require evidence and a reversible migration.
