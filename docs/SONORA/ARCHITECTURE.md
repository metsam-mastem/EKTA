# SONORA System Architecture

## 1. Bounded contexts
- Knowledge: taxonomy, concepts, source evidence, style-period records.
- Creative: briefs, motifs, lyrics, composition sketches and revisions.
- Audio: stems, MIDI, audio assets, analysis and render jobs.
- Performance: performer, instrument, ensemble, stage and rehearsal.
- Character: fictional persona identity, biography, visual identity, voice specification and behavior.
- Agent: role, policy, tools, memory, task and audit records.
- Rights: consent, licenses, ownership, territory, term and usage restrictions.
- Commerce: catalog, release, campaign, analytics and royalty statements.

## 2. Data flow
`Brief → Research → Creative Plan → Draft → Technical Analysis → Human Review → Render → QA → Release Package → Feedback`

Each artifact carries stable ID, version, parent artifact, creator/agent, timestamp, source references, license/consent, model/tool version and review state.

## 3. Runtime boundaries
SONORA should reuse EKTA Runtime and Agent Ecosystem contracts. Domain adapters expose typed capabilities; they do not get unrestricted shell, network, file or publishing permissions. Execution is queued, observable, cancellable and replayable where possible.

## 4. Local-first topology
- Offline core: catalogues, schemas, project files, deterministic analysis and local search.
- Optional local models: text, audio embeddings, transcription, source separation and generation, selected by hardware profile.
- Optional online adapters: licensed APIs and distribution services behind explicit consent and secret management.
- Sync: Git for text/configuration; content-addressed asset store for large media; manifests and hashes for integrity.

## 5. Storage
Use Git for source, text, schemas and small manifests. Use object/content-addressed storage for audio/video and generated images; store references, hashes, provenance and previews in Git. Do not commit large raw media by default.

## 6. Reliability
Every generation job records input manifest, seed where supported, engine version, prompt/template version, output hashes, warnings and human rating. No claim of deterministic audio output unless the engine guarantees it.
