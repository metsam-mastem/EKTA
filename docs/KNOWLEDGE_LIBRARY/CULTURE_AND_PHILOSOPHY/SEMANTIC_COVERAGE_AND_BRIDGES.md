# Semantic Coverage and Bridge Discovery

## 1. Problem definition

A knowledge graph may contain two valid concepts and still be semantically incomplete. A direct edge can conceal missing mechanisms, prerequisites, components, contexts, measurements or transformations. This package treats such omissions as **bridge gaps**.

A bridge gap exists when:
- two nodes are linked by an overly broad predicate;
- a process is represented without its inputs, intermediate states or outputs;
- a tool is named without the quantity, target, method or calibration chain it serves;
- a material property is named without conditions, mechanism or measurement method;
- a word is recorded without sense, context or disambiguation;
- a dashboard or report is recorded without the metrics, data lineage or decision it supports.

## 2. Bridge types

| Type | Meaning | Example |
|---|---|---|
| Lexical | Missing linguistic units between form and meaning | واژه → معنا → مفهوم |
| Structural | Missing parts and assembly relations | جزء → اتصال → زیرمجموعه → سازه |
| Causal/mechanistic | Missing mechanism or state transition | نور → جذب → تبدیل انرژی |
| Operational | Missing step between input and output | داده → پالایش → تحلیل → گزارش |
| Metrological | Missing reference and uncertainty chain | کمیت → واحد → مرجع → ابزار → کالیبراسیون |
| Contextual | Missing scope or operating condition | ابزار → کمیت هدف → شرایط محیطی |
| Governance | Missing approval, access or lifecycle state | الزام → کنترل → شواهد → ممیزی |
| Epistemic | Missing source, evidence or confidence | گزاره → منبع → شاهد → ارزیابی |
| Cross-domain | Missing translation between disciplines | بافت نساجی ↔ بافت زیستی ↔ بافت معنایی (با تفکیک sense) |

## 3. Discovery algorithm

1. **Inventory:** enumerate canonical concepts, lexical senses, source records and typed edges.
2. **Normalize:** resolve aliases, spelling variants and language tags without merging distinct senses.
3. **Cluster:** group records by domain, layer, knowledge type, material/process/tool role and semantic family.
4. **Find jumps:** detect broad edges that skip expected component, process, measurement or context nodes.
5. **Generate candidates:** propose intermediate concepts and relation paths; do not auto-promote them.
6. **Check evidence:** attach dictionaries, standards, textbooks, research or reproducible observations.
7. **Disambiguate:** separate homonymy, polysemy, near-synonymy and metaphor.
8. **Review:** domain review, lexical review and graph-integrity validation.
9. **Publish:** assign canonical IDs and update graph projections only after acceptance.
10. **Monitor:** track dangling references, orphan nodes, unsupported edges and coverage gaps.

## 4. Bridge chains to expand

### A. Language, semantics and epistemology
صورت نوشتاری/گفتاری → واژه‌واحد → واژه → اصطلاح → معنای واژگانی → بافت زبانی → بافتار → تفسیر → مفهوم → تعریف → مصداق → رده → هستی‌شناسی → گزاره → شاهد → معرفت/دانش.

Missing supporting concepts include lemma, morpheme, word formation, derivation, compound, collocation, co-text, discourse, denotation, connotation, synonym, near-synonym, antonym, homonym, polysemy, ambiguity, transliteration, translation equivalence, etymology, semantics, pragmatics, semiotics, hermeneutics, ontology, epistemology, logic and methodology.

### B. Construction, geometry and material assembly
ماده → مصالح → ویژگی ماده → قطعه → سطح تماس → اتصال → بست → مفصل → زیرمجموعه → قاب/اسکلت → سازه → پی/فونداسیون → ساختمان → مجتمع → زیرساخت.

Supporting concepts: dimension, axis, origin, datum, coordinate frame, line, plane, angle, perpendicularity, parallelism, plumb, level, flatness, straightness, alignment, tolerance, fit, clearance, interference, load, load path, stiffness, strength, stability, fastener, joint, adhesive bond, weld, rivet, clamp, jig and fixture.

### C. Measurement and instrumentation
پدیده → کمیت → کمیت مورد اندازه‌گیری → واحد → مرجع → روش → ابزار → حسگر → مبدل → شرطی‌سازی سیگنال → نمونه‌برداری → پردازش → نشاندهی/ثبت → نتیجه → عدم‌قطعیت → کالیبراسیون → ردیابی‌پذیری اندازه‌شناختی.

A measuring instrument alone does not establish traceability. The measurement result and its documented calibration chain, including uncertainty, are what matter. See NIST sources in README.

### D. Tools and knowledge resources
مسئله/وظیفه → روش → تکنیک → ابزار → فیکسچر/آچار/وسیله تخصصی → جعبه‌ابزار → کتابخانه → منبع → مرجع → استناد → شاهد.

Distinguish a tool used to act, an instrument used to measure, a fixture used to position/hold, a library that organizes reusable resources, a source that originates information and a reference that points to it.

### E. Data, reporting and operational intelligence
رویداد/داده خام → اعتبارسنجی → پاکسازی → پالایش → تبدیل → تجمیع → تحلیل → آماره → شاخص → گزارش → داشبورد → تصمیم → اقدام → بازخورد.

The dashboard is a presentation and monitoring surface; it is not the data source, analytics method or report itself. A user panel and an admin panel differ by actor, permissions and permitted operations.

### F. Quality, purity and degradation
آلودگی/ناخالصی → شناسایی → جداسازی/فیلتر → پاکسازی → پالایش → کنترل کیفیت → سنجش خلوص → پذیرش/رد.

فرسایش، سایش، خوردگی، خستگی، ترک، شکست و تخریب محیطی are distinct degradation mechanisms and must not be collapsed into one generic “wear” concept.

### G. Electrical and optical material behavior
ساختار ماده → حامل بار → رسانندگی → رسانا/نیمه‌رسانا/عایق → دی‌الکتریک/نشتی/شکست عایقی.

نور → منبع → طیف/طول موج → برخورد با مرز → بازتاب/شکست/جذب/عبور/پراکندگی → رنگ/درخشندگی/بافت ادراکی.

### H. Safety, security and governance
دارایی/سامانه → تهدید یا خطر → تحلیل ریسک → الزام → کنترل → پیاده‌سازی → آزمون → شواهد → ممیزی → اقدام اصلاحی.

Safety addresses unacceptable harm and hazards; security addresses protection against unauthorized or malicious actions. They overlap but are not interchangeable.

## 5. Editorial treatment of ambiguous terms

- **بافت:** textile weave, biological tissue, surface texture or contextual structure; use separate senses.
- **هم‌بافت:** candidate compound; define its intended use before promotion. It may refer to co-text, shared context or co-structured material depending on domain.
- **بند:** multiple lexical senses; create separate sense records for fastener/strap, section/clause, joint, barrier/dam and other evidenced uses.
- **هم‌بند/هم‌بندی:** distinguish physical bonding, graph connectivity and topological connectedness.
- **تراز:** distinguish the measuring tool, the state of being level and a level/rank.
- **instrument:** distinguish measuring instrument, musical instrument and general instrument/tool.
- **fixture:** distinguish manufacturing jig/holding fixture, building fixture and electrical/light fitting.
- **source / reference / library:** origin, pointer and organized collection are three different roles.
- **پاک / تمیز / خالص:** moral/spiritual purity, cleanliness of a surface/environment and chemical purity are separate senses.
- **فرسایش:** distinguish erosion, abrasion/wear and corrosion by mechanism.
- **SHEED / شید:** retain the brand narrative separately from historical etymology.

## 6. Bridge quality tests

A candidate bridge is acceptable only if:
- both endpoints resolve;
- every intermediate node has a stable local or canonical identity;
- each edge uses a controlled predicate;
- direction is correct;
- relation semantics are explicit;
- context and evidence are recorded;
- no synonym is inferred from shared spelling;
- the path is useful for at least one stated query, learning route or engineering task;
- the graph does not create false causal, part-whole or hierarchical implications.

## 7. Coverage metrics

Track separately:
- concept coverage by domain and layer;
- lexical-sense coverage by language;
- source-backed definition coverage;
- relation type coverage;
- orphan concept count;
- dangling edge count;
- unresolved ambiguity count;
- bridge-gap count by type;
- percentage of proposed vs reviewed vs verified edges;
- average path length and number of unexplained jumps for declared query sets.

Do not publish one global “completeness percentage” without defining its denominator and sampling method.
