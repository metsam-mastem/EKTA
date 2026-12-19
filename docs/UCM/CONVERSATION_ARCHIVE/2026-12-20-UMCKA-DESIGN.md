# Conversation Archive — Memory, Context and Narrative Architecture

Archive ID: EKTA-UCM-CONV-2026-12-20-001  
Date: 2026-12-20  
Coverage: current conversation messages plus explicitly identified prior-context summaries  
Record type: authored conversation synthesis; NOT a complete verbatim account export

## Coverage and provenance boundary
This archive captures the user's request in this conversation and the resulting architecture discussion. Prior conversation context was available only as selected summaries and project facts. Complete historical transcripts, attachments and every prior message were not available to this operation. Therefore this archive MUST NOT be described as a complete export of all ChatGPT conversations.

The user requested:
- a comprehensive atlas of memory, context, knowledge trees, real-time/live-time data and memory across layers;
- rationale, definitions, architecture, use/non-use criteria and memory stacks including technical and financial;
- evaluation of narrative-centric memory and rhythmic/heartbeat capture;
- continuation in EKTA and deposition of conversations, sources, files and implementation assets.

## Architecture conclusions
1. Extend the existing EKTA Universal Canonical Memory (UCM); do not create a competing UMCKA registry or duplicate memory runtime.
2. Separate raw source, canonical structured records and derived projections.
3. Treat narrative as a regenerable explanation over source-linked events, claims, decisions and evidence—not as the sole truth store.
4. Use event-driven capture plus periodic and threshold-triggered consolidation. Heartbeat means checkpointing and processing progress, not repeated indiscriminate writes.
5. Separate memory class from domain stack. Working, episodic, semantic, procedural, prospective, project, temporal and archival are memory classes; technical, financial, business, research, operational, learning and creative are domains.
6. Preserve event time, ingestion time, processing time, valid time and system time. Support historical state and system-as-known queries.
7. Combine knowledge tree, typed graph and temporal timeline as complementary views.
8. Add a Context Firewall to scope, retrieve, rank, reconcile, compress and authorize memories before model injection.
9. Preserve contradictions, provenance and version history. Do not silently overwrite raw or canonical records.
10. Add Memory Replay for historical state reconstruction, decision replay and narrative regeneration.

## Conversation-level design structure
The architecture proposal described eight logical memory layers: active context; working memory; episodic memory; semantic memory; procedural memory; project/experience memory; temporal/historical memory; and archival memory. These are logical responsibilities, not a requirement for eight separate databases. Project and domain stacks are orthogonal classifications.

## Identified risks
- context overload and irrelevant retrieval;
- semantic drift in summaries;
- false causal narratives;
- stale or contradictory facts;
- entity merge errors;
- loss of source anchors;
- cross-project leakage;
- high-cost infrastructure deployed before need;
- overclaiming complete chat export or verified implementation.

## Required follow-up
- import full user-controlled ChatGPT export (JSON/HTML) and attachments through a dedicated adapter;
- generate a source manifest with stable IDs, checksums, timestamps, rights and privacy classification;
- distinguish verbatim messages from synthesized context;
- produce coverage counts: imported, skipped, restricted, duplicate, failed and unavailable;
- add message/thread anchors and conversation-to-project mappings;
- validate against UCM schema and existing EKTA taxonomies.

## Exact current user requests
First request: اطلس جامع حافظه،زمینه و کانتکست،درخت دانش،دیتابیس آنتایم و لایو تایم؛ پیاده‌سازی حافظه دررانواع لایه ها و سطوح؛ دلیل نیاز به حافظه؛ چیستی چرایی و چگونگی؛ در کدام موارد حافظه نیاز نمیشه؟ معماری حافظه؛ حافظه ی روایت مند و روایت مدار؛ ثبت حافظه به صورت ریتمیک و ضربان دار؛ انواع حافظه و پشته، پشته فنی، پشته مالی و ...؛ حافظه مثل داستان تعریف شود؛ یکپارچه‌سازی دشوار است و حافظه قدیمی می‌تواند موجب گیجی مدل و افت کیفیت خروجی شود.

Second request: ادامه در EKTA، واریز همه مکالمات از ابتدا تا انتها و ایجاد/واریز تمام منابع و فایل‌های مرتبط.

## Prior-context references available to this operation
- 2026-12-16 UCM dossier and architecture already exist in docs/UCM/.
- Canonical repository: metsam-mastem/EKTA.
- Existing repository policy: preserve prior work; use additive changes; keep raw/private conversation content out of a public repository unless explicitly authorized and rights/privacy reviewed.
- Existing project direction: local-first, hybrid-capable, Persian RTL, cross-platform, evidence-first; no paid services assumed.
- Existing UCM README identifies chat history/model memory as source material, not canonical project authority.

## Status
This file is a repository artifact on the UCM v0.2 feature branch. It does not prove that historical account-wide chat export, attachments, runtime import, tests or CI have been completed.