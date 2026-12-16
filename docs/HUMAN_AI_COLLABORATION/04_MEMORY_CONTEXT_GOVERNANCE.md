# Memory, Context and Continuity Governance for Human–AI Work

**Document ID:** EKTA-HAIC-MEM-0001 · **Status:** RESEARCHED / PROPOSED

## 1. Memory layers

| Layer | Contents | Authority | Lifetime |
|---|---|---|---|
| Turn context | Current request and active task state | Current interaction | Short |
| Conversation history | Messages and retained attachments | Historical evidence; not necessarily complete project state | Product policy |
| Account personalization memory | Selected durable preferences surfaced across chats | Personalization aid; not canonical project authority | Product controlled |
| Project canonical memory | Approved decisions, requirements, architecture, state, evidence and handoff | Canonical for that project | Versioned |
| Source memory | Standards, papers, docs, repositories and source snapshots | Depends on source/version | Provenance-based |
| Execution memory | Job IDs, tool calls, logs, artifacts and state transitions | Evidence of actual operations | Retention policy |
| Derived memory | Summaries, indexes, embeddings, graph exports and caches | Rebuildable projection | Rebuildable |
| Human tacit knowledge | Expertise, intent, preferences and unrecorded experience | Human input requiring scope and consent | Not automatically captured |

Account personalization memory is not a complete transcript archive. A vector index is not the canonical source of a decision.

## 2. Authority hierarchy

Resolve project conflicts using:
1. explicit current user instruction and authorization within policy;
2. approved project governance and decisions;
3. current canonical repository state, source code, schemas and verified evidence;
4. versioned project handoff and continuity records;
5. verified external primary sources;
6. current task context and relevant conversation history;
7. surfaced account-level memory and prior summaries;
8. unverified model inference or generated suggestions.

A new user instruction may authorize changing an older decision, but the change must be recorded rather than silently rewriting history.

## 3. Memory lifecycle

`CAPTURE → CLASSIFY → SCOPE → VALIDATE → APPROVE → STORE → INDEX → RETRIEVE → RECONCILE → REVIEW → ARCHIVE / EXPIRE`

Capture only durable, useful and appropriate information. Classify as preference, requirement, decision, constraint, assumption, project fact, source, lesson, issue or execution result. Assign the narrowest scope. Validate source, date, confidence, currentness, privacy and conflicts. Store project facts in the canonical project repository; keep secrets out of all memory. Index only as a derived projection. Review stale facts and reconcile conflicts without silently discarding history.

## 4. Memory record fields

Where applicable: stable ID, canonical statement, record type, scope/project ID, source/provenance, observed date, confidence/evidence status, approving actor, sensitivity, valid-from/review-by/expiry, supersession links, affected artifacts and retention/deletion rule. Unknown fields remain UNKNOWN or NOT_RECORDED.

## 5. Context assembly

Build a task context from objective/acceptance, current project state, relevant decisions and constraints, required source files/revisions, dependencies/blockers, tool/model capability and permission declarations, and only those user preferences that materially affect the task.

Omit context that does not affect correctness, safety, quality, preference, cost or execution. Do not copy entire personal profiles into task prompts.

## 6. Memory integrity threats

- stale facts reused as current;
- unrelated projects mixed into a context window;
- malicious instructions embedded in retrieved content;
- generated summaries treated as primary sources;
- incorrect assistant paraphrases becoming false memories;
- preference scope conflicts;
- unnecessary sensitive data retention;
- derived indexes lagging canonical revisions;
- accidental disclosure across projects or connectors;
- tool output treated as instructions.

Controls: scope and source labels, revision-bound context packages, untrusted-data handling, least privilege, consent, conflict detection, retention rules, audit events for memory writes, stale-record review and cold-start recovery.

## 7. Product memory versus EKTA project memory

ChatGPT Memory supports personalization and is controlled through ChatGPT settings. EKTA project memory is versioned repository content governed by Git and project review. Conversation summaries are lossy. A repository commit cannot update or delete account-level product memory. Conversely, changing product memory does not update the EKTA repository.

For EKTA, if a decision matters after the current conversation, commit it to the canonical project record and verify recovery. A chat history or memory summary is not a substitute.

## 8. Privacy and deletion

Do not persist passwords, API keys, tokens, private keys, unnecessary identifiers, sensitive personal information without a clear authorized purpose, or private third-party content without rights. Do not place raw private conversation exports in a public repository.

Deletion must enumerate canonical files, backups, caches and derived indexes. Deleting one copy does not prove every copy is removed. Product-memory changes must use product controls; repository changes must use repository governance.
